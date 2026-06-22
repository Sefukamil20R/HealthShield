import fs from "node:fs/promises";
import { createRequire } from "node:module";
import path from "node:path";

const require = createRequire("/Users/tikursew/Documents/Final Year/technical-implementation/frontend/web/package.json");
const { chromium } = require("@playwright/test");

const BASE = "http://127.0.0.1:3000";
const API = "http://127.0.0.1:8000/api/v1";
const evidenceDir = "/Users/tikursew/Documents/Final Year/technical-implementation/qa-evidence/part-3";

await fs.mkdir(evidenceDir, { recursive: true });

const runId = Date.now().toString(36).slice(-8);
const qaUser = {
  fullName: `QA Part 3 User ${runId}`,
  email: `qa-part3-${runId}@nvoms.local`,
  password: "DemoPass123!",
};
const qaRole = {
  code: `QA_PART3_${runId}`.toUpperCase(),
  name: `QA Part 3 Role ${runId}`,
  description: "Created by Part 3 browser QA.",
};
const qaFacility = {
  code: `QA-P3-${runId}`.toUpperCase(),
  name: `QA Part 3 Facility ${runId}`,
};

const knownIds = {
  patient: "0003c2c1-f22f-4195-9441-96ede3ea7ce6",
  immunizationEvent: "0005983b-a3d2-4554-8bc6-3b95bbf5ef65",
  surveillanceReport: "004e29dc-7950-492f-a00a-29ff39212861",
};

const results = [];
const observations = [];
const defects = [];

function addResult(id, description, ok, details = {}) {
  const stableDetails = JSON.parse(JSON.stringify(details));
  const entry = { id, description, ok: Boolean(ok), ...stableDetails };
  results.push(entry);
  if (!entry.ok) {
    defects.push(entry);
  }
  return entry;
}

function addObservation(id, description, details = {}) {
  const entry = { id, description, ...details };
  observations.push(entry);
  return entry;
}

function pathname(page) {
  return new URL(page.url()).pathname;
}

function hasAnySecretLeak(text) {
  const suspiciousPatterns = [
    /DHIS2_PASSWORD/i,
    /DHIS2_USERNAME\s*[:=]/i,
    /DHIS2_BASE_URL\s*[:=]/i,
    /password\s*[:=]\s*\\S+/i,
    /secret\s*[:=]\s*\\S+/i,
    /token\s*[:=]\s*\\S+/i,
    /Authorization:\\s*Bearer/i,
    /Basic\\s+[A-Za-z0-9+/=]{12,}/i,
  ];
  return suspiciousPatterns.filter((pattern) => pattern.test(text)).map(String);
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
      consoleErrors.push({ page: label, text: message.text() });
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

async function apiLogin(email, password = "password123") {
  const response = await fetch(`${API}/auth/login`, {
    method: "POST",
    headers: { Accept: "application/json", "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });
  if (!response.ok) {
    throw new Error(`Login failed for ${email}: ${response.status}`);
  }
  const data = await response.json();
  return data.tokens.accessToken;
}

async function apiRequest(pathname, token, options = {}) {
  const response = await fetch(`${API}${pathname}`, {
    ...options,
    headers: {
      Accept: "application/json",
      ...(options.body ? { "Content-Type": "application/json" } : {}),
      Authorization: `Bearer ${token}`,
      ...(options.headers ?? {}),
    },
  });
  const text = await response.text();
  let body = text;
  try {
    body = text ? JSON.parse(text) : null;
  } catch {
    // Keep text body.
  }
  return { response, body };
}

async function loginUi(page, email, password = "password123") {
  await page.goto(`${BASE}/login`);
  await page.getByPlaceholder("name@facility.gov.et").fill(email);
  await page.getByPlaceholder("Enter your password").fill(password);
  await page.getByRole("button", { name: "Sign In" }).click();
  await page.waitForURL(`${BASE}/`, { timeout: 8_000 });
  await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});
}

async function clickAdminTab(page, name) {
  await page.getByRole("button", { name, exact: true }).click();
  await page.waitForTimeout(500);
}

async function selectSearch(page, value) {
  await page.getByLabel("Search users").fill(value);
  await page.waitForTimeout(400);
}

async function countRowsContaining(page, text) {
  return await page.locator("tbody tr").filter({ hasText: text }).count();
}

async function testAdminConsole(browser, adminToken) {
  const { context, page, consoleErrors, httpErrors } = await createPage(browser, "admin-console");

  await loginUi(page, "admin@nvoms.local");
  await page.goto(`${BASE}/admin`);
  await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});

  const adminText = await pageText(page);
  const adminShot = await screenshot(page, "p3-001-admin-console.png");
  const tabsOk = ["Users", "Facilities", "Roles", "Geography", "Audit"].every((label) => adminText.includes(label));
  addResult("P3-001", "Admin console renders users, facilities, roles, geography, and audit sections", pathname(page) === "/admin" && tabsOk && adminText.includes("Admin Console"), {
    url: page.url(),
    screenshot: adminShot,
    consoleErrors,
    httpErrors,
  });

  await selectSearch(page, "admin@nvoms.local");
  const adminSearchText = await pageText(page);
  addResult("P3-002A", "Search users by email returns matching account", adminSearchText.includes("Admin User") && adminSearchText.includes("admin@nvoms.local"), {
    search: "admin@nvoms.local",
  });

  await selectSearch(page, "Health Worker");
  const roleSearchText = await pageText(page);
  addResult("P3-002B", "Search users by role returns matching account", roleSearchText.includes("Health Worker") && roleSearchText.includes("hw@nvoms.local"), {
    search: "Health Worker",
  });

  await selectSearch(page, `no-user-${runId}`);
  const emptySearchText = await pageText(page);
  const emptySearchShot = await screenshot(page, "p3-002-empty-search.png");
  addResult("P3-002C", "Search users with no matches shows clear empty state", emptySearchText.includes("No users found."), {
    search: `no-user-${runId}`,
    screenshot: emptySearchShot,
  });

  await selectSearch(page, "");
  const userCreateResponse = page.waitForResponse((response) => response.url().startsWith(`${API}/users/`) && response.request().method() === "POST");
  await page.getByLabel("Full name").fill(qaUser.fullName);
  await page.getByLabel("Email").fill(qaUser.email);
  await page.getByLabel("Temporary password").fill(qaUser.password);
  await page.getByLabel("Role").selectOption({ label: "Health Worker" });
  await page.getByRole("button", { name: "Create user" }).click();
  const userCreate = await userCreateResponse;
  const createdUser = await userCreate.json().catch(() => null);
  await page.getByText("User created.").waitFor({ timeout: 5_000 });
  await selectSearch(page, qaUser.email);
  const createdVisible = await countRowsContaining(page, qaUser.email);
  const createUserShot = await screenshot(page, "p3-003-create-user.png");
  addResult("P3-003", "Create valid user succeeds and user appears", userCreate.status() === 201 && createdVisible === 1 && createdUser?.id, {
    status: userCreate.status(),
    createdUserId: createdUser?.id,
    email: qaUser.email,
    screenshot: createUserShot,
  });

  await page.reload();
  await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});
  await selectSearch(page, qaUser.email);
  const persistedUserRows = await countRowsContaining(page, qaUser.email);
  addResult("P3-003B", "Created user persists after refresh", persistedUserRows === 1, {
    email: qaUser.email,
  });

  await selectSearch(page, "");
  const duplicateResponsePromise = page.waitForResponse((response) => response.url().startsWith(`${API}/users/`) && response.request().method() === "POST");
  await page.getByLabel("Full name").fill(`${qaUser.fullName} Duplicate`);
  await page.getByLabel("Email").fill(qaUser.email);
  await page.getByLabel("Temporary password").fill(qaUser.password);
  await page.getByRole("button", { name: "Create user" }).click();
  const duplicateResponse = await duplicateResponsePromise;
  const duplicateBodyText = await duplicateResponse.text().catch(() => "");
  await page.waitForTimeout(800);
  await selectSearch(page, qaUser.email);
  const duplicateRows = await countRowsContaining(page, qaUser.email);
  const duplicateShot = await screenshot(page, "p3-004-duplicate-user-error.png");
  addResult("P3-004", "Duplicate user creation is rejected without creating another row", duplicateResponse.status() >= 400 && duplicateResponse.status() < 500 && duplicateRows === 1, {
    status: duplicateResponse.status(),
    responsePreview: duplicateBodyText.slice(0, 300),
    rowsWithEmail: duplicateRows,
    screenshot: duplicateShot,
  });

  const createdRow = page.locator("tbody tr").filter({ hasText: qaUser.email });
  await createdRow.locator("select").selectOption("suspended");
  await page.getByText(`${qaUser.fullName} is now Suspended.`).waitFor({ timeout: 5_000 });
  await page.reload();
  await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});
  await selectSearch(page, qaUser.email);
  const suspendedValue = await page.locator("tbody tr").filter({ hasText: qaUser.email }).locator("select").inputValue();
  const statusShot = await screenshot(page, "p3-005-status-persists.png");
  addResult("P3-005", "Change test user status and verify it persists after refresh", suspendedValue === "suspended", {
    expected: "suspended",
    actual: suspendedValue,
    screenshot: statusShot,
  });

  const roleRows = await apiRequest("/roles/", adminToken);
  const patientRole = roleRows.body.find((role) => role.role_code === "PATIENT");
  const adminRole = roleRows.body.find((role) => role.role_code === "ADMIN");
  const roleAssign = await apiRequest(`/users/${createdUser.id}/roles`, adminToken, {
    method: "PUT",
    body: JSON.stringify({ role_id: patientRole.id }),
  });
  await page.reload();
  await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});
  await selectSearch(page, qaUser.email);
  const reassignedText = await pageText(page);
  const roleAssignShot = await screenshot(page, "p3-006-role-assigned-api-visible.png");
  const rowSelectCount = await page.locator("tbody tr").filter({ hasText: qaUser.email }).locator("select").count();
  addResult("P3-006", "Assign role through backend endpoint and verify Admin Console reflects new role", roleAssign.response.status === 200 && reassignedText.includes("Patient"), {
    status: roleAssign.response.status,
    screenshot: roleAssignShot,
    note: "The current UI table exposes a status select but no direct role assignment control.",
  });
  if (rowSelectCount === 1) {
    addObservation("P3-OBS-001", "Admin Console has backend role assignment support but no visible row-level role-change control.", {
      rowSelectCount,
    });
  }

  await clickAdminTab(page, "Roles");
  const roleCreateResponse = page.waitForResponse((response) => response.url().startsWith(`${API}/roles/`) && response.request().method() === "POST");
  await page.getByLabel("Role code").fill(qaRole.code);
  await page.getByLabel("Role name").fill(qaRole.name);
  await page.getByLabel("Description").fill(qaRole.description);
  await page.getByRole("button", { name: "Add role" }).click();
  const roleCreate = await roleCreateResponse;
  await page.getByText("Role added.").waitFor({ timeout: 5_000 });
  const rolesText = await pageText(page);
  const roleShot = await screenshot(page, "p3-007-create-role.png");
  addResult("P3-007", "Create role through Admin Console and verify it appears", roleCreate.status() === 201 && rolesText.includes(qaRole.code) && rolesText.includes(qaRole.name), {
    status: roleCreate.status(),
    roleCode: qaRole.code,
    screenshot: roleShot,
  });

  const deleteAssignedRole = await apiRequest(`/roles/${adminRole.id}`, adminToken, { method: "DELETE" });
  addResult("P3-008", "Deleting a role assigned to users is blocked", deleteAssignedRole.response.status === 409 && JSON.stringify(deleteAssignedRole.body).includes("cannot be deleted"), {
    status: deleteAssignedRole.response.status,
    body: deleteAssignedRole.body,
    note: "Role deletion is verified through backend API because the current Admin Console does not expose a delete role button.",
  });
  addObservation("P3-OBS-002", "Admin Console role deletion is not exposed in the UI; backend correctly blocks deleting assigned roles.", {
    attemptedRole: adminRole?.role_code,
  });

  await clickAdminTab(page, "Facilities");
  const facilityCreateResponse = page.waitForResponse((response) => response.url().startsWith(`${API}/facilities/`) && response.request().method() === "POST");
  await page.getByLabel("Facility code").fill(qaFacility.code);
  await page.getByLabel("Facility name").fill(qaFacility.name);
  await page.getByRole("button", { name: "Add facility" }).click();
  const facilityCreate = await facilityCreateResponse;
  await page.getByText("Facility added.").waitFor({ timeout: 5_000 });
  await page.reload();
  await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});
  await clickAdminTab(page, "Facilities");
  const facilityText = await pageText(page);
  const facilityShot = await screenshot(page, "p3-009-create-facility.png");
  addResult("P3-009", "Create facility and verify it persists after refresh", facilityCreate.status() === 201 && facilityText.includes(qaFacility.code) && facilityText.includes(qaFacility.name), {
    status: facilityCreate.status(),
    facilityCode: qaFacility.code,
    screenshot: facilityShot,
  });

  await page.getByLabel("Facility code").fill("");
  await page.getByLabel("Facility name").fill("");
  await page.getByRole("button", { name: "Add facility" }).click();
  const facilityCodeValidation = await page.getByLabel("Facility code").evaluate((element) => element.validationMessage);
  const facilityNameValidation = await page.getByLabel("Facility name").evaluate((element) => element.validationMessage);
  const invalidFacilityShot = await screenshot(page, "p3-010-invalid-facility-validation.png");
  addResult("P3-010", "Invalid facility form with missing required fields is blocked", Boolean(facilityCodeValidation || facilityNameValidation), {
    facilityCodeValidation,
    facilityNameValidation,
    screenshot: invalidFacilityShot,
  });

  await clickAdminTab(page, "Geography");
  const geographyText = await pageText(page);
  const geographyShot = await screenshot(page, "p3-001-geography-tab.png");
  addResult("P3-001B", "Geography tab renders imported administrative units", geographyText.includes("Geography is imported") && geographyText.includes("Code") && geographyText.includes("Level"), {
    screenshot: geographyShot,
  });

  await clickAdminTab(page, "Audit");
  const auditText = await pageText(page);
  const auditShot = await screenshot(page, "p3-001-audit-tab.png");
  addResult("P3-001C", "Audit tab renders audit table or empty state", (auditText.includes("Action") && auditText.includes("Actor") && auditText.includes("Entity")) || auditText.includes("No audit logs yet."), {
    screenshot: auditShot,
  });

  await context.close();
}

async function testSettingsAndInteroperability(browser, adminToken, phoToken) {
  const { context, page, consoleErrors, httpErrors } = await createPage(browser, "settings-interoperability");
  await loginUi(page, "admin@nvoms.local");

  await page.goto(`${BASE}/settings`);
  await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});
  const settingsText = await pageText(page);
  const settingsShot = await screenshot(page, "p3-011-settings.png");
  const settingsLeaks = hasAnySecretLeak(settingsText);
  addResult("P3-011", "System settings render admin readiness and API status cards", pathname(page) === "/settings" && settingsText.includes("System Settings") && settingsText.includes("API base") && settingsText.includes("Setup checklist"), {
    screenshot: settingsShot,
    consoleErrors,
    httpErrors,
  });
  addResult("P3-016A", "System settings do not expose raw secrets or credentials", settingsLeaks.length === 0, {
    leaks: settingsLeaks,
    screenshot: settingsShot,
  });

  await page.goto(`${BASE}/settings/interoperability`);
  await page.waitForLoadState("networkidle", { timeout: 8_000 }).catch(() => {});
  const interoperabilityText = await pageText(page);
  const interoperabilityShot = await screenshot(page, "p3-012-interoperability.png");
  const interoperabilityLeaks = hasAnySecretLeak(interoperabilityText);
  addResult("P3-012", "Interoperability page renders DHIS2 and FHIR sections", pathname(page) === "/settings/interoperability" && interoperabilityText.includes("DHIS2 and FHIR exchange") && interoperabilityText.includes("DHIS2 sync") && interoperabilityText.includes("FHIR patient export"), {
    screenshot: interoperabilityShot,
    consoleErrors,
    httpErrors,
  });
  addResult("P3-016B", "Interoperability page does not expose raw secrets or credentials", interoperabilityLeaks.length === 0, {
    leaks: interoperabilityLeaks,
    screenshot: interoperabilityShot,
  });

  const dhis2ResponsePromise = page.waitForResponse((response) => response.url().startsWith(`${API}/dhis2/sync/`) && response.request().method() === "POST");
  await page.getByRole("button", { name: "Run DHIS2 sync" }).click();
  const dhis2Response = await dhis2ResponsePromise;
  await page.waitForTimeout(1_000);
  const dhis2Text = await pageText(page);
  const dhis2Shot = await screenshot(page, "p3-013-dhis2-sync.png");
  addResult("P3-013", "DHIS2 sync action is accepted or shows clear result state", dhis2Response.status() === 202 && (dhis2Text.includes("Latest result") || dhis2Text.includes("DHIS2 sync accepted")), {
    status: dhis2Response.status(),
    screenshot: dhis2Shot,
  });

  const fhirPatient = await apiRequest(`/fhir/Patient/${knownIds.patient}`, phoToken);
  const fhirImmunization = await apiRequest(`/fhir/Immunization/${knownIds.immunizationEvent}`, phoToken);
  const fhirObservation = await apiRequest(`/fhir/Observation/${knownIds.surveillanceReport}`, phoToken);
  addResult("P3-014", "FHIR read resources return valid resource types for PHO token", fhirPatient.response.status === 200 && fhirPatient.body.resourceType === "Patient" && fhirImmunization.response.status === 200 && fhirImmunization.body.resourceType === "Immunization" && fhirObservation.response.status === 200 && fhirObservation.body.resourceType === "Observation", {
    patient: { status: fhirPatient.response.status, resourceType: fhirPatient.body.resourceType },
    immunization: { status: fhirImmunization.response.status, resourceType: fhirImmunization.body.resourceType },
    observation: { status: fhirObservation.response.status, resourceType: fhirObservation.body.resourceType },
  });

  await context.close();
}

async function testNonAdminBlocks(browser) {
  const { context, page, consoleErrors, httpErrors } = await createPage(browser, "non-admin-blocks");
  await loginUi(page, "hw@nvoms.local");

  const checks = [
    { id: "P3-015A", route: "/admin", forbiddenSignals: ["Users, facilities, roles, and geography", "Admin Console"] },
    { id: "P3-015B", route: "/settings", forbiddenSignals: ["System Settings", "Environment, data readiness"] },
    { id: "P3-015C", route: "/settings/interoperability", forbiddenSignals: ["Interoperability", "DHIS2 and FHIR exchange"] },
  ];

  for (const check of checks) {
    await page.goto(`${BASE}${check.route}`);
    await page.waitForURL(`${BASE}/`, { timeout: 8_000 });
    const text = await pageText(page);
    const shot = await screenshot(page, `${check.id.toLowerCase()}-blocked.png`);
    addResult(check.id, `Health worker direct ${check.route} is blocked or redirected`, pathname(page) === "/" && check.forbiddenSignals.every((signal) => !text.includes(signal)), {
      url: page.url(),
      screenshot: shot,
      consoleErrors,
      httpErrors,
    });
  }

  await context.close();
}

const browser = await chromium.launch({ headless: true });

try {
  const adminToken = await apiLogin("admin@nvoms.local");
  const phoToken = await apiLogin("pho@nvoms.local");
  await testAdminConsole(browser, adminToken);
  await testSettingsAndInteroperability(browser, adminToken, phoToken);
  await testNonAdminBlocks(browser);
} finally {
  await browser.close();
}

const allConsoleErrors = results.flatMap((result) => (result.consoleErrors || []).map((entry) => ({ id: result.id, ...entry })));
const allHttpErrors = results.flatMap((result) => (result.httpErrors || []).map((entry) => ({ id: result.id, ...entry })));

const summary = {
  status: defects.length === 0 ? "accepted" : "failed",
  runId,
  qaData: { user: qaUser, role: qaRole, facility: qaFacility },
  passed: results.filter((result) => result.ok).length,
  failed: results.filter((result) => !result.ok).length,
  defectIds: defects.map((defect) => defect.id),
  observations,
  consoleErrorCount: allConsoleErrors.length,
  httpErrorCount: allHttpErrors.length,
  httpErrors: allHttpErrors,
  results,
};

await fs.writeFile(path.join(evidenceDir, "part-3-browser-admin-settings.json"), JSON.stringify(summary, null, 2));
console.log(JSON.stringify(summary, null, 2));
