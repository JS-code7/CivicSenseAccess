# Android APK Build Guide — CivicSense Access

This repository targets a **native Qt 6 / C++20 / QML Android application**. It is not a website packaged as an APK.

## Current project status

- The repository includes an `android-arm64` CMake preset and the native QML application source.
- The `android/` source directory is currently empty; Qt generates the Android packaging/deployment output during a configured Android build.
- A prebuilt APK is **not** included in the source ZIP.
- The native sign-in component is currently a UI integration point. `native/qml/Main.qml` still displays a backend-connection message in its sign-in callback. Complete native authentication/API integration before treating native sign-in as production-ready.
- An APK can only be claimed after a real Android build has completed and the generated APK has been checked.

## 1. Install the toolchain on Windows

Install the following:

1. **Qt 6 for Android**, including the `arm64-v8a` kit and the Qt modules used by this project: Core, Gui, Qml, Quick, QuickControls2, QuickEffects, Sql and Network. Use one Qt version consistently for the kit and tooling.
2. **Android Studio**, including Android SDK Platform-Tools, at least one Android SDK Platform, Android SDK Build-Tools, and the Android NDK version compatible with the selected Qt kit.
3. **JDK** compatible with that Qt release (use the version recommended by Qt Creator / the Qt Android kit).
4. **CMake** and **Ninja**, available on `PATH`.

Do not guess the NDK version. Use the version recommended by the installed Qt Android kit. In Android Studio, find the SDK path under **Settings → Languages & Frameworks → Android SDK** and the installed NDK version under the **SDK Tools** tab.

## 2. Find your installed paths

Common examples (your versions/paths will differ):

- Qt Android kit: `C:\Qt\6.12.0\android_arm64_v8a`
- Android SDK: `C:\Users\YOUR_USER\AppData\Local\Android\Sdk`
- Android NDK: `C:\Users\YOUR_USER\AppData\Local\Android\Sdk\ndk\<installed-version>`
- JDK: the JDK path selected by Qt Creator / Android Studio

The Qt Android kit directory passed to the build script must contain `lib\cmake\Qt6\Qt6Config.cmake`.
The NDK directory must contain `build\cmake\android.toolchain.cmake`.

## 3. Build the debug APK

Extract the repository ZIP, open PowerShell in the extracted `CivicSenseAccess` folder, and run (replace every example path):

```powershell
.\scripts\build_android.ps1 `
  -QtAndroidDir "C:\Qt\6.12.0\android_arm64_v8a" `
  -AndroidSdkDir "$env:LOCALAPPDATA\Android\Sdk" `
  -AndroidNdkDir "$env:LOCALAPPDATA\Android\Sdk\ndk\<YOUR_NDK_VERSION>" `
  -JdkDir "C:\Path\To\Your\JDK" `
  -BuildType Debug
```

The helper validates the toolchain, configures the existing `android-arm64` CMake preset, builds the native target, searches for a generated APK, and copies it to:

```text
artifacts\android\CivicSenseAccess-debug-arm64-v8a.apk
```

If the script reports that no APK was created, the build is **not** complete. Read the CMake/Qt deployment error and resolve the missing component; do not rename an AAB, `.so`, or other file to `.apk`.

## 4. Install over USB (optional)

On the Android phone:

1. Enable Developer options.
2. Enable USB debugging.
3. Connect the phone to the PC and accept the RSA authorization prompt.

Then run the same build command with `-Install` added. The helper uses `adb install -r` after verifying that an authorized device is connected.

Alternatively, copy `artifacts\android\CivicSenseAccess-debug-arm64-v8a.apk` to the phone, open it, and follow Android's install confirmation. You may need to allow your file manager to install unknown apps.

## 5. Release APK signing

A debug APK is suitable for local installation/testing. A distributable release APK must be signed with a private release keystore. Create and protect the keystore outside the repository; keep the `.jks`/`.keystore` file and passwords out of Git, source ZIPs, screenshots and logs. Follow the Qt Android deployment/signing process for your installed Qt version. Do not claim a release APK is signed until signature verification succeeds.

## 6. Validate on a real phone

After installation, test at minimum:

- App starts and displays the splash/loading screen.
- Sign-in and restricted guest flow behave as documented.
- Theme selection works for Kids Play & Discover, Everyday Life and Wonderland.
- Navigation, back behavior, accessibility settings, text scaling and reduced motion work.
- Portrait layout, keyboard appearance, scrolling and touch target sizes work on the device.
- Network-offline behavior is explicit; no failed backend request is shown as successful.
- The app can be closed/reopened without crashing.

Record the Android model, Android version, APK version, build type and test results in `docs/ANDROID_DEVICE_TEST_REPORT.md` before claiming device validation.

## Important limitation

The FastAPI backend is a separate service in this architecture. A native APK does not automatically contain or host the FastAPI server. For phone features that require server APIs, deploy the backend over HTTPS and configure the native client with that service URL, or implement an explicitly scoped offline mode. Do not ship `127.0.0.1` as a phone's backend URL and do not expose an unauthenticated development server to the public internet.
