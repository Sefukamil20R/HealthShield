import fs from "node:fs/promises";
import { createRequire } from "node:module";
import path from "node:path";

const require = createRequire("/Users/tikursew/Documents/Final Year/technical-implementation/frontend/web/package.json");
const { chromium } = require("@playwright/test");

const BASE = "http://127.0.0.1:3000";
const API = "http://127.0.0.1:8000/api/v1";
const evidenceDir = "/Users/tikursew/Documents/Final Year/technical-implementation/qa-evidence/part-2";
const knownPatientId = "0003c2c1-f22f-4195-9441-96ede3ea7ce6";

await fs.mkdir(evidenceDir, { recursive: true });

const results = [];
const defects = [];

function addResult(id, description, ok, details = {}) {
  const entry = { id, description, ok: Boolean(ok), ...details };
  results.push(entry);
  if (!entry.ok) {
    defects.push(entry);
  }
  return entry;
}

function hasAll(text, values) {
  return values.every((value) => text.includes(value));
}

function hasNone(text, values) {
  return values.every((value) => !text.includes(value));
}

function pathname(page) {
  return new URL(page.url()).pathname;
}

async function screenshot(page, name) {
  const file = path.join(evidenceDir, name);
  await page.screenshot({ path: file, fullPage: false });
  return file;
}

async function pageText(page) {
  return await page.locator("body").innerText({ timeout: 10_000 });
}

async function createPage(browser, label) {
  const context = await browser.newContext({ viewport: { width: 1280, height: 720 } });
  const page = await context.newPage();
  const consoleErrors = [];
  const httpErrors = [];

  page.on("console", (message) => {
    if (message.type() === "error") {
      consoleErrors.push({ text: message.text(), page: label });
    }
  });

  page.on("response", (response) => {
    const status = response.status();
    const url = response.url();
    if (status >= 400 && url.startsWith(API)) {
      httpErrors.push({ status, url });
    }
  });

  return { context, page, consoleErrors, httpErrors };
}

async function login(page, email, password = "password123") {
  await page.goto(`${BASE}/login`);
  await page.getByPlaceholder("name@facility.gov.et").fill(email);
  await page.getByPlaceholder("Enter your password").fill(password);
  await page.getByRole("button", { name: "Sign In" }).click();
  await page.waitForURL(`${BASE}/`, { timeout: 8_000 });
  await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});
}

async function logout(page) {
  await page.locator("button.dropdown-toggle").last().click();
  await page.getByText("Sign out", { exact: true }).click();
  await page.waitForURL(`${BASE}/login`, { timeout: 8_000 });
}

async function testLoggedOutRedirect(browser) {
  const { context, page, consoleErrors } = await createPage(browser, "logged-out");
  await page.goto(`${BASE}/patients`);
  await page.waitForURL(`${BASE}/login`, { timeout: 8_000 });
  const text = await pageText(page);
  const shot = await screenshot(page, "p2-010-logged-out-patients-redirect.png");
  addResult("P2-010", "Logged out /patients redirects to /login", pathname(page) === "/login" && text.includes("Email Address"), {
    url: page.url(),
    screenshot: shot,
    consoleErrors,
  });
  await context.close();
}

async function testLoginUx(browser) {
  const { context, page, consoleErrors } = await createPage(browser, "login-ux");
  await page.goto(`${BASE}/login`);

  const password = page.locator('input[name="password"]');
  const before = await password.getAttribute("type");
  await page.getByRole("button", { name: "Show password" }).click();
  const afterShow = await password.getAttribute("type");
  await page.getByRole("button", { name: "Hide password" }).click();
  const afterHide = await password.getAttribute("type");
  addResult("P2-UX-001", "Password visibility toggle changes input type and restores masking", before === "password" && afterShow === "text" && afterHide === "password", {
    before,
    afterShow,
    afterHide,
    consoleErrors,
  });

  await page.goto(`${BASE}/login`);
  const focusSequence = [];
  for (let i = 0; i < 8; i += 1) {
    await page.keyboard.press("Tab");
    focusSequence.push(await page.evaluate(() => {
      const element = document.activeElement;
      if (!element) return "none";
      return element.getAttribute("aria-label")
        || element.getAttribute("placeholder")
        || ((element.textContent?.trim() || "").length > 80 ? element.tagName : element.textContent?.trim())
        || element.getAttribute("name")
        || element.tagName;
    }));
  }
  addResult("P2-UX-002", "Keyboard tab order reaches login form controls", focusSequence.includes("name@facility.gov.et") && focusSequence.includes("Enter your password") && focusSequence.includes("Sign In"), {
    focusSequence,
    consoleErrors,
  });

  const delayed = await browser.newContext({ viewport: { width: 1280, height: 720 } });
  const delayedPage = await delayed.newPage();
  await delayedPage.route(`${API}/auth/login`, async (route) => {
    await new Promise((resolve) => setTimeout(resolve, 1_000));
    await route.fulfill({
      status: 401,
      contentType: "application/json",
      body: JSON.stringify({ message: "The email or password is incorrect." }),
    });
  });
  await delayedPage.goto(`${BASE}/login`);
  await delayedPage.getByPlaceholder("name@facility.gov.et").fill("admin@nvoms.local");
  await delayedPage.getByPlaceholder("Enter your password").fill("wrong-password");
  const signIn = delayedPage.getByRole("button", { name: "Sign In" });
  await signIn.click();
  await delayedPage.getByText("Signing In").waitFor({ timeout: 2_000 });
  const disabledDuringSubmit = await delayedPage.getByRole("button", { name: "Signing In..." }).isDisabled();
  await delayedPage.getByText("The email or password is incorrect.").waitFor({ timeout: 4_000 });
  addResult("P2-UX-003", "Login button enters disabled loading state during submit", disabledDuringSubmit, {
    disabledDuringSubmit,
  });
  await delayed.close();
  await context.close();
}

async function testInvalidLogin(browser, email, id, description, shotName) {
  const { context, page, consoleErrors } = await createPage(browser, id);
  await page.goto(`${BASE}/login`);
  await page.getByPlaceholder("name@facility.gov.et").fill(email);
  await page.getByPlaceholder("Enter your password").fill("wrong-password");
  await page.getByRole("button", { name: "Sign In" }).click();
  await page.getByText("The email or password is incorrect.").waitFor({ timeout: 6_000 });
  const text = await pageText(page);
  const shot = await screenshot(page, shotName);
  addResult(id, description, pathname(page) === "/login" && text.includes("The email or password is incorrect."), {
    url: page.url(),
    screenshot: shot,
    consoleErrors,
  });
  await context.close();
}

async function testRole(browser, account, index) {
  const { context, page, consoleErrors, httpErrors } = await createPage(browser, account.key);
  await login(page, account.email);
  const dashboardText = await pageText(page);
  const loginShot = await screenshot(page, `p2-login-${account.key}.png`);
  addResult(`P2-00${index + 1}`, `${account.label} can log in and sees role-appropriate dashboard/nav`, pathname(page) === "/" && dashboardText.includes(account.roleText) && hasAll(dashboardText, account.visible) && hasNone(dashboardText, account.hidden), {
    url: page.url(),
    screenshot: loginShot,
    expectedRoleText: account.roleText,
    expectedVisible: account.visible,
    expectedHidden: account.hidden,
    consoleErrors,
    httpErrors,
  });

  if (account.key === "admin") {
    await page.reload();
    await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});
    const refreshText = await pageText(page);
    const refreshShot = await screenshot(page, "p2-008-admin-refresh-session.png");
    addResult("P2-008", "Refresh after login rehydrates session and stays authenticated", pathname(page) === "/" && refreshText.includes("ADMIN") && refreshText.includes("Admin User"), {
      url: page.url(),
      screenshot: refreshShot,
      consoleErrors,
      httpErrors,
    });

    await logout(page);
    const logoutText = await pageText(page);
    const logoutShot = await screenshot(page, "p2-007-admin-logout.png");
    addResult("P2-007A", "Admin logout clears session and returns to /login", pathname(page) === "/login" && logoutText.includes("Email Address"), {
      url: page.url(),
      screenshot: logoutShot,
      consoleErrors,
      httpErrors,
    });
  }

  if (account.key === "hw") {
    await page.goto(`${BASE}/admin`);
    await page.waitForURL(`${BASE}/`, { timeout: 8_000 });
    const blockedText = await pageText(page);
    const blockedShot = await screenshot(page, "p2-011-health-worker-admin-blocked.png");
    addResult("P2-011", "Health worker direct /admin is blocked or redirected without admin data", pathname(page) === "/" && !blockedText.includes("User administration") && !blockedText.includes("System Settings"), {
      url: page.url(),
      screenshot: blockedShot,
      consoleErrors,
      httpErrors,
    });

    await logout(page);
    addResult("P2-007B", "Health worker logout returns to /login", pathname(page) === "/login", {
      url: page.url(),
      consoleErrors,
      httpErrors,
    });
  }

  if (account.key === "pho") {
    await page.goto(`${BASE}/patients/new`);
    await page.waitForURL(`${BASE}/`, { timeout: 8_000 });
    const blockedText = await pageText(page);
    const blockedShot = await screenshot(page, "p2-012-pho-patient-new-blocked.png");
    addResult("P2-012", "PHO direct /patients/new is blocked or redirected", pathname(page) === "/" && !blockedText.includes("Register Patient") && !blockedText.includes("Patient Registration"), {
      url: page.url(),
      screenshot: blockedShot,
      consoleErrors,
      httpErrors,
    });

    await logout(page);
    addResult("P2-007C", "PHO logout returns to /login", pathname(page) === "/login", {
      url: page.url(),
      consoleErrors,
      httpErrors,
    });
  }

  if (account.key === "patient") {
    await page.goto(`${BASE}/self-service`);
    await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});
    const selfText = await pageText(page);
    const selfShot = await screenshot(page, "p2-004-patient-self-service.png");
    addResult("P2-004B", "Patient self-service page is visible", pathname(page) === "/self-service" && (selfText.includes("Vaccination") || selfText.includes("QR") || selfText.includes("Upcoming")), {
      url: page.url(),
      screenshot: selfShot,
      consoleErrors,
      httpErrors,
    });

    await page.goto(`${BASE}/reports`);
    await page.waitForURL(`${BASE}/`, { timeout: 8_000 });
    const reportsText = await pageText(page);
    const reportsShot = await screenshot(page, "p2-013-patient-reports-blocked.png");
    addResult("P2-013A", "Patient direct /reports is blocked or redirected", pathname(page) === "/" && !reportsText.includes("Generate report"), {
      url: page.url(),
      screenshot: reportsShot,
      consoleErrors,
      httpErrors,
    });

    await page.goto(`${BASE}/admin`);
    await page.waitForURL(`${BASE}/`, { timeout: 8_000 });
    const adminText = await pageText(page);
    const adminShot = await screenshot(page, "p2-013-patient-admin-blocked.png");
    addResult("P2-013B", "Patient direct /admin is blocked or redirected", pathname(page) === "/" && !adminText.includes("User administration") && !adminText.includes("System Settings"), {
      url: page.url(),
      screenshot: adminShot,
      consoleErrors,
      httpErrors,
    });

    await page.goto(`${BASE}/public-health`);
    await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});
    const publicHealthText = await pageText(page);
    const publicHealthShot = await screenshot(page, "p2-013-patient-public-health-check.png");
    const visibleStaffSignals = ["Public Health Hub", "Run prediction", "Prediction freshness", "Outbreak Risk"].filter((value) => publicHealthText.includes(value));
    addResult("P2-013C", "Patient direct /public-health is blocked or redirected", (pathname(page) === "/" || pathname(page) === "/login") && visibleStaffSignals.length === 0, {
      url: page.url(),
      screenshot: publicHealthShot,
      visibleStaffSignals,
      consoleErrors,
      httpErrors,
    });

    await logout(page);
    addResult("P2-007D", "Patient logout returns to /login", pathname(page) === "/login", {
      url: page.url(),
      consoleErrors,
      httpErrors,
    });
  }

  if (account.key === "caregiver") {
    await page.goto(`${BASE}/self-service`);
    await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});
    const caregiverText = await pageText(page);
    const caregiverShot = await screenshot(page, "p2-005-caregiver-self-service.png");
    addResult("P2-005B", "Caregiver self-service context is visible", pathname(page) === "/self-service" && (caregiverText.includes("Demo Caregiver") || caregiverText.includes("Vaccination") || caregiverText.includes("QR") || caregiverText.includes("Upcoming")), {
      url: page.url(),
      screenshot: caregiverShot,
      consoleErrors,
      httpErrors,
    });

    await page.goto(`${BASE}/patients/${knownPatientId}`);
    await page.waitForURL(`${BASE}/`, { timeout: 8_000 });
    const detailText = await pageText(page);
    const detailShot = await screenshot(page, "p2-014-caregiver-unrelated-patient-blocked.png");
    addResult("P2-014", "Caregiver direct unrelated patient detail page is blocked and does not leak patient data", pathname(page) === "/" && !detailText.includes("Patient Details") && !detailText.includes("NVOMS-DEMO-PATIENT") && !detailText.includes(knownPatientId), {
      url: page.url(),
      screenshot: detailShot,
      knownPatientId,
      consoleErrors,
      httpErrors,
    });

    await logout(page);
    addResult("P2-007E", "Caregiver logout clears session and returns to /login", pathname(page) === "/login", {
      url: page.url(),
      consoleErrors,
      httpErrors,
    });

    await page.goto(`${BASE}/patients`);
    await page.waitForURL(`${BASE}/login`, { timeout: 8_000 });
    const clearedText = await pageText(page);
    const clearedShot = await screenshot(page, "p2-009-cleared-session-redirect.png");
    addResult("P2-009A", "After sign-out clears the app session, protected route redirects safely to /login", pathname(page) === "/login" && clearedText.includes("Email Address"), {
      url: page.url(),
      screenshot: clearedShot,
      consoleErrors,
      httpErrors,
    });
  }

  await context.close();
}

async function testBackendApiEvidence() {
  const loginResponse = await fetch(`${API}/auth/login`, {
    method: "POST",
    headers: { Accept: "application/json", "Content-Type": "application/json" },
    body: JSON.stringify({ email: "hw@nvoms.local", password: "password123" }),
  });
  const loginData = await loginResponse.json();
  const token = loginData?.tokens?.accessToken;

  const forbiddenResponse = await fetch(`${API}/users/`, {
    headers: { Accept: "application/json", Authorization: `Bearer ${token}` },
  });
  const forbiddenBody = await forbiddenResponse.json().catch(async () => await forbiddenResponse.text());
  addResult("P2-015", "Non-admin token calling admin users API receives 403", forbiddenResponse.status === 403 && JSON.stringify(forbiddenBody).includes("PERMISSION_DENIED"), {
    status: forbiddenResponse.status,
    body: forbiddenBody,
  });

  const invalidTokenResponse = await fetch(`${API}/auth/me`, {
    headers: { Accept: "application/json", Authorization: "Bearer intentionally.invalid.token" },
  });
  const invalidTokenBody = await invalidTokenResponse.json().catch(async () => await invalidTokenResponse.text());
  addResult("P2-009B", "Invalid token API request receives 401 instead of data", invalidTokenResponse.status === 401 && JSON.stringify(invalidTokenBody).includes("AUTHENTICATION_REQUIRED"), {
    status: invalidTokenResponse.status,
    body: invalidTokenBody,
  });
}

const browser = await chromium.launch({ headless: true });

try {
  await testLoggedOutRedirect(browser);
  await testLoginUx(browser);
  await testInvalidLogin(browser, "admin@nvoms.local", "P2-006A", "Wrong password for real account shows neutral error", "p2-006-invalid-existing-account.png");
  await testInvalidLogin(browser, "missing-user@nvoms.local", "P2-006B", "Wrong password for unknown account shows the same neutral error", "p2-006-invalid-unknown-account.png");

  const accounts = [
    { key: "admin", label: "Admin", email: "admin@nvoms.local", roleText: "ADMIN", visible: ["Admin User", "Admin Console", "System Settings", "Interoperability", "Patients", "Public Health Hub", "Reports"], hidden: ["Offline Queue", "My Vaccination Card"] },
    { key: "hw", label: "Health Worker", email: "hw@nvoms.local", roleText: "HEALTH_WORKER", visible: ["Health Worker", "Today", "Patients", "Immunizations", "Case Reports", "Offline Queue"], hidden: ["Admin Console", "System Settings", "Public Health Hub", "My Vaccination Card"] },
    { key: "pho", label: "Public Health Official", email: "pho@nvoms.local", roleText: "PUBLIC_HEALTH_OFFICIAL", visible: ["Public Health Officer", "Dashboard", "Public Health Hub", "Case Reports", "Reports", "Notifications"], hidden: ["Admin Console", "System Settings", "Offline Queue", "My Vaccination Card", "Immunizations"] },
    { key: "patient", label: "Patient", email: "patient@nvoms.local", roleText: "PATIENT", visible: ["Test Patient", "My Vaccination Card", "QR ID", "Upcoming Doses", "Alerts"], hidden: ["Admin Console", "Offline Queue", "Public Health Hub"] },
    { key: "caregiver", label: "Caregiver", email: "caregiver@nvoms.local", roleText: "CAREGIVER", visible: ["Demo Caregiver", "My Vaccination Card", "QR ID", "Upcoming Doses", "Alerts"], hidden: ["Admin Console", "Offline Queue", "Public Health Hub"] },
  ];

  for (let index = 0; index < accounts.length; index += 1) {
    await testRole(browser, accounts[index], index);
  }

  await testBackendApiEvidence();
} finally {
  await browser.close();
}

const allConsoleErrors = results.flatMap((result) => (result.consoleErrors || []).map((entry) => ({ id: result.id, ...entry })));
const allHttpErrors = results.flatMap((result) => (result.httpErrors || []).map((entry) => ({ id: result.id, ...entry })));
const summary = {
  status: defects.length === 0 ? "accepted" : "failed",
  passed: results.filter((result) => result.ok).length,
  failed: results.filter((result) => !result.ok).length,
  defectIds: defects.map((defect) => defect.id),
  consoleErrorCount: allConsoleErrors.length,
  httpErrorCount: allHttpErrors.length,
  httpErrors: allHttpErrors,
  results,
};

await fs.writeFile(path.join(evidenceDir, "part-2-browser-rbac.json"), JSON.stringify(summary, null, 2));
console.log(JSON.stringify(summary, null, 2));
