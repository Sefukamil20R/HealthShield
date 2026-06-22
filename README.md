# Final Year Project Workspace

This repository contains the National Vaccination and Outbreak Monitoring System (NVOMS) project.

## Main Folders

- `technical-implementation/`: working application code, demo data, and deployment files.
- `documentation/`: report chapters, diagrams, implementation notes, and generated report drafts.
- `paper/`: original report/source material kept for reference.

## Run The Demo Locally

```bash
cd technical-implementation
./setup_demo_environment.sh
```

Then start the backend and frontend in separate terminals:

```bash
cd technical-implementation/backend
source nvoms_env/bin/activate
python manage.py runserver 127.0.0.1:8000
```

```bash
cd technical-implementation/frontend/web
npm run dev -- --hostname 127.0.0.1 --port 3000
```

Open `http://127.0.0.1:3000/login`.

## Current Validation Commands

```bash
cd technical-implementation/backend
source nvoms_env/bin/activate
python manage.py check
python manage.py test
```

```bash
cd technical-implementation/frontend/web
npm run lint
npm run typecheck
npm run build
```

```bash
cd technical-implementation/backend/api
npm run openapi:lint
```
