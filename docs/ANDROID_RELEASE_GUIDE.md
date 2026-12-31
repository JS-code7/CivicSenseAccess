# Android Release Guide — CivicSense Access

CivicSense Access is a **genuine native C++20 / Qt 6.12 / QML Android application** (`arm64-v8a`) — not a WebView wrapper.

## Verified Windows Build Toolchain

- **Qt 6 Android kit:** `C:\Qt\6.12.1\android_arm64_v8a`
- **Qt 6 Host kit:** `C:\Qt\6.12.1\mingw_64`
- **Android SDK:** `C:\Users\Jeet soni\AppData\Local\Android\Sdk`
- **Android NDK:** `C:\Users\Jeet soni\AppData\Local\Android\Sdk\ndk\30.0.16248370`
- **JDK:** `C:\Program Files\Android\Android Studio\jbr`
- **Android Platform / Build-Tools:** `android-37.0` / `37.0.0`

## Build Debug APK (with HTTPS Backend URL)

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts\build_android.ps1 `
  -QtAndroidDir "C:\Qt\6.12.1\android_arm64_v8a" `
  -QtHostPath "C:\Qt\6.12.1\mingw_64" `
  -AndroidSdkDir "C:\Users\Jeet soni\AppData\Local\Android\Sdk" `
  -AndroidNdkDir "C:\Users\Jeet soni\AppData\Local\Android\Sdk\ndk\30.0.16248370" `
  -JdkDir "C:\Program Files\Android\Android Studio\jbr" `
  -BuildType Debug `
  -DefaultApiUrl "https://civicsense-access.vercel.app"
```

Outputs:

- `artifacts/android/CivicSenseAccess-debug-arm64-v8a.apk`
- `artifacts/android/SHA256SUMS.txt`

## Signed Release Build (when keystore is available)

A debug APK is for **testing only** and is NOT a signed production release. To build a signed release APK:

1. Generate or locate your private release keystore **outside** the repository.
2. Never commit `*.keystore`, `*.jks`, or keystore passwords.
3. Configure Qt Android signing environment variables (`QT_ANDROID_KEYSTORE_PATH`, `QT_ANDROID_KEYSTORE_ALIAS`, `QT_ANDROID_KEYSTORE_STORE_PASS`, `QT_ANDROID_KEYSTORE_KEY_PASS`).
4. Run `build_android.ps1 -BuildType Release -DefaultApiUrl "https://civicsense-access.vercel.app"`.
5. Verify signature with `apksigner verify --verbose artifacts\android\CivicSenseAccess-release-arm64-v8a.apk`.

## Distributing via GitHub Releases

Prefer uploading APK binaries as **GitHub Release assets** rather than repeatedly committing large binaries to Git history:

1. Create a release tag (e.g., `v2.0.0-android-debug`).
2. Upload `CivicSenseAccess-debug-arm64-v8a.apk` and `SHA256SUMS.txt`.
3. Copy the asset download URL into Vercel env var `APK_DOWNLOAD_URL` (plus `APK_SHA256` and `APK_SIZE_LABEL`) so the web app's **My Space → Android App** download button points directly to the verified release asset.

## Installation Instructions (Android Device)

1. Download `CivicSenseAccess-debug-arm64-v8a.apk` onto an `arm64-v8a` Android phone.
2. Open the APK from your browser or file manager.
3. If prompted, allow installs from that source.
4. Confirm installation and launch **CivicSense Access**.
5. Sign in once the Vercel backend's PostgreSQL `DATABASE_URL` is configured, or choose **Explore as a guest (Demo scope)** / **Configure backend URL**.
