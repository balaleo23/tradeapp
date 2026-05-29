---
name: run-flutter
description: Launch the Flutter app for a specific platform. Use when the user wants to run the frontend on windows, android, linux, or macos.
---

Accept $ARGUMENTS as the target platform. Valid values: `android`, `windows`, `linux`, `macos`.

1. `cd frontend && flutter pub get` to ensure dependencies are up to date.

2. Run `flutter devices` to list connected devices. If the target is `android` and no device is listed, prompt the user to connect a device or start an emulator.

3. Launch the app:
   - Android: `flutter run -d android`
   - Windows: `flutter run -d windows`
   - Linux: `flutter run -d linux`
   - macOS: `flutter run -d macos`

4. If no platform argument was given, ask the user which platform to target before running.

5. Watch for common errors:
   - `SDK not found`: guide the user to set ANDROID_HOME or install the SDK.
   - `No connected devices`: remind them to start an emulator or plug in a device.
   - `Gradle build failed`: suggest `cd frontend/android && ./gradlew clean` then retry.
