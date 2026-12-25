# Android Build Instructions (Qt 6 / CMake)

1. Install **Qt 6.12 LTS** (or compatible Qt 6.x) with the **Qt for Android** component (`arm64-v8a`).
2. Install **Android SDK**, **Android NDK**, and **JDK 17+** via Qt Creator or `sdkmanager`.
3. Configure and build:
   ```bash
   cmake --preset android-arm64 -DCMAKE_PREFIX_PATH=/path/to/qt6/android_arm64 -DCMAKE_TOOLCHAIN_FILE=/path/to/ndk/build/cmake/android.toolchain.cmake
   cmake --build --preset android-arm64
   ```
4. For release builds, configure signing locally outside Git (never commit `.keystore` or `.jks` files).
5. This remote Linux build environment does **not** have Qt for Android installed, so no APK was compiled here.
