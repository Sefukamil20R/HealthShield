#!/usr/bin/env bash
set -euo pipefail

cd /app/backend

echo "Applying database migrations..."
python manage.py migrate --noinput

echo "Creating demo accounts..."
python setup_test_accounts.py

echo "Seeding supported vaccines..."
python manage.py seed_supported_vaccines || true

echo "Importing Ethiopia administrative geography..."
python manage.py import_hdx_admin_boundaries \
  --source /app/data/datasets/eth_admin_boundaries.xlsx \
  --geojson-source /app/data/datasets/eth_admin_boundaries.shp.zip

DEMO_JSON="/app/data/demo/demo-data-huge-no-geography.json"
if [[ -f "$DEMO_JSON" ]]; then
  RESET_ARGS=()
  if [[ "${DEMO_RESET:-true}" == "true" ]]; then
    RESET_ARGS+=(--reset)
  fi

  echo "Loading quality demo dataset..."
  python manage.py load_demo_data "$DEMO_JSON" \
    --namespace "${DEMO_NAMESPACE:-quality-demo}" \
    "${RESET_ARGS[@]}" \
    --auto-geography
else
  echo "Full demo JSON not found at $DEMO_JSON; loading bundled sample."
  python manage.py load_demo_data demo_data.example.json \
    --namespace "${DEMO_NAMESPACE:-quality-demo}" \
    --auto-geography
fi

echo "Demo seed complete."

