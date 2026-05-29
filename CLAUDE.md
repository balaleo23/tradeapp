# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Cross-platform trading alert app with real-time market data from brokerage APIs (e.g. Zerodha Kite Connect). Flutter frontend targets Windows, Android, macOS, and Linux. FastAPI backend handles alert logic, WebSocket streaming, and FCM push notifications.

## Repository Structure

```
trading_alert_online_App/
├── backend/               # Python FastAPI service
│   ├── app/
│   │   ├── main.py        # FastAPI app entry point
│   │   ├── api/           # Route handlers
│   │   ├── core/          # Config, auth, WebSocket manager
│   │   ├── models/        # SQLAlchemy/Pydantic models
│   │   └── services/      # Brokerage API clients, alert engine
│   ├── requirements.txt
│   ├── pyproject.toml     # Ruff + project metadata
│   └── Dockerfile
├── frontend/              # Flutter app
│   ├── lib/
│   │   ├── main.dart
│   │   ├── screens/
│   │   ├── widgets/
│   │   ├── services/      # WebSocket client, API client, FCM
│   │   └── models/
│   ├── android/           # Android signing config lives here
│   └── pubspec.yaml
└── .github/
    └── workflows/
        ├── backend-ci.yml
        └── flutter-release.yml
```

## Backend Commands

```bash
cd backend
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000          # dev server
ruff check . && ruff format .                       # lint + format
pytest                                              # tests
docker build -t trading-alert-backend .            # production image
```

## Flutter Commands

```bash
cd frontend
flutter pub get
flutter run -d windows         # desktop dev
flutter run -d android         # Android dev (device/emulator must be connected)
flutter build apk --release    # Android APK
flutter build appbundle        # Android App Bundle (for Play Store)
flutter analyze                # static analysis
dart format lib/               # format Dart code
```

## Environment Variables

Backend requires these env vars (use `.env` locally, GitHub Secrets in CI):

```
ZERODHA_API_KEY=
ZERODHA_API_SECRET=
ZERODHA_ACCESS_TOKEN=
FCM_SERVER_KEY=               # Firebase Cloud Messaging
DATABASE_URL=                 # e.g. postgresql+asyncpg://user:pass@host/db
SECRET_KEY=                   # JWT signing key
ENVIRONMENT=development|production
```

Never commit `.env` files. Add `.env` to `.gitignore`.

## CI/CD — GitHub Actions

Two workflows:
- **`backend-ci.yml`**: Runs on every push to `main` and PRs. Steps: install deps → ruff lint → pytest → docker build → deploy (platform TBD).
- **`flutter-release.yml`**: Runs on version tags (`v*`). Steps: flutter test → build AAB → sign → upload to Play Store (via `r0adkll/upload-google-play`).

Store secrets in GitHub → Settings → Secrets and variables → Actions:
- `KEYSTORE_FILE` (base64-encoded), `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD` — Android signing
- `GOOGLE_PLAY_JSON_KEY` — Play Store service account JSON
- All backend env vars listed above

## Android Production Build

1. Generate a keystore: `keytool -genkey -v -keystore release.jks -keyalg RSA -keysize 2048 -validity 10000 -alias trading-alert`
2. Reference it in `frontend/android/key.properties` (gitignored).
3. `flutter build appbundle --release` produces `build/app/outputs/bundle/release/app-release.aab`.
4. CI signs and uploads to Play Store automatically on version tags.

## Database

No database chosen yet. When adding one:
- Prefer **PostgreSQL** for production — supports async via `asyncpg`, handles concurrent alert rule writes, and will scale when trade execution is added.
- Use **SQLite** (`aiosqlite`) for local dev and CI to avoid needing a running DB instance.
- Use Alembic for migrations. Never run raw `ALTER TABLE` in production — always generate a migration: `alembic revision --autogenerate -m "description"`.

## Brokerage API Conventions

- Zerodha Kite Connect WebSocket (`KiteTicker`) provides real-time tick data. Run it in a dedicated async task, not the main event loop.
- Access tokens expire daily — build a token refresh job (cron or background task on startup).
- Rate limits: Kite Connect enforces per-second and per-day limits. Cache tick data in memory; don't re-fetch from API for every alert evaluation.
- When adding a new brokerage adapter, implement the abstract `BrokerageClient` interface in `backend/app/services/` so alert logic stays broker-agnostic.

## Alert Engine

- Alert rules are evaluated against incoming tick data in-memory for low latency.
- Triggered alerts are persisted to DB, then fanned out via: WebSocket (in-app) → FCM (push notification).
- WebSocket connections are managed per-user in `core/websocket_manager.py`.

## Code Style

- Python: Ruff enforced (line length 88, isort, flake8-compatible rules). Type-annotate all function signatures.
- Dart: `dart format` enforced, follow Flutter's official style guide. Use `const` constructors wherever possible.
- No `print()` in production code — use Python `logging` and Flutter's `debugPrint` (stripped in release builds).

## Branch & PR Conventions

- `main` — production-ready, protected. CI must pass before merge.
- `dev` — integration branch; merge feature branches here first.
- Feature branches: `feat/<short-description>`, bug fixes: `fix/<short-description>`.
- Tag releases as `v<major>.<minor>.<patch>` to trigger the Flutter release workflow.

## Key Gotchas

- Flutter WebSocket on Android requires `INTERNET` permission in `AndroidManifest.xml`.
- Zerodha Kite Connect requires a redirect-based OAuth login flow — the Flutter app must handle the OAuth callback via a deep link or in-app browser.
- `flutter build appbundle` requires the Android SDK and a configured keystore; make sure CI runners have the SDK cached.
- SQLite does not support `asyncpg` — use `aiosqlite` for local dev if you keep SQLite there.
