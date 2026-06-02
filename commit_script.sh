#!/bin/bash
set -e

# Continue where we left off
git add backend/app/config.py backend/app/database.py backend/app/__init__.py || true
git commit -m "feat(backend): implement core configuration and database setup" || true

git add backend/app/models/ || true
git commit -m "feat(backend): implement database models" || true

git add backend/app/schemas/ || true
git commit -m "feat(backend): implement pydantic schemas" || true

git add backend/app/repositories/ || true
git commit -m "feat(backend): implement data repositories" || true

git add backend/app/services/ || true
git commit -m "feat(backend): implement business logic services" || true

git add backend/app/routers/ || true
git commit -m "feat(backend): implement api routers" || true

git add backend/app/main.py || true
git commit -m "feat(backend): implement FastAPI application entrypoint" || true

git add backend/app/tests/ || true
git commit -m "test(backend): add backend tests" || true

git add frontend/package.json frontend/package-lock.json frontend/tsconfig.json frontend/postcss.config.js frontend/tailwind.config.ts frontend/next.config.ts frontend/next-env.d.ts frontend/.env.example || true
git commit -m "chore(frontend): add Next.js configuration and dependencies" || true

git add frontend/README.md || true
git commit -m "docs(frontend): add frontend README" || true

git add frontend/lib/ || true
git commit -m "feat(frontend): implement utility libraries" || true

git add frontend/components/ || true
git commit -m "feat(frontend): implement UI components" || true

git add frontend/app/ || true
git commit -m "feat(frontend): implement pages and routing" || true

git add .
git commit -m "chore: finalize remaining files" || true

git push -u origin main
