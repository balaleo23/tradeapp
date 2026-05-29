---
name: build-release
description: Build a production release of the app. Use when the user wants to create a signed APK, App Bundle for Play Store, or a desktop release build.
disable-model-invocation: true
---

Accept $ARGUMENTS as the target: `apk`, `appbundle`, `windows`, `linux`, `macos`.

## Android APK (sideload / direct install)

```bash
cd frontend
flutter build apk --release
```
Output: `build/app/outputs/flutter-apk/app-release.apk`

## Android App Bundle (Play Store)

```bash
cd frontend
flutter build appbundle --release
```
Output: `build/app/outputs/bundle/release/app-release.aab`

Before building, verify `frontend/android/key.properties` exists with:
```
storePassword=<KEYSTORE_PASSWORD>
keyPassword=<KEY_PASSWORD>
keyAlias=<KEY_ALIAS>
storeFile=<path-to-release.jks>
```
If missing, warn the user — the build will be unsigned and cannot be uploaded to Play Store.

## Desktop builds

```bash
cd frontend
flutter build windows --release   # Windows
flutter build linux --release     # Linux
flutter build macos --release     # macOS (requires macOS machine)
```

## After building

- For Play Store: upload the `.aab` via Google Play Console or let the GitHub Actions `flutter-release.yml` workflow handle it automatically when you push a `v*` tag.
- Run `flutter analyze` before any release build to catch issues early.
