# iOS Build Instructions (macOS / Xcode Required)

iOS builds require **macOS**, **Xcode**, and **Qt for iOS**.
1. On macOS, open `CMakeLists.txt` with Qt Creator or configure via CMake using the Qt for iOS kit (`-G Xcode`).
2. Configure Apple Developer signing team locally in Xcode.
3. Archive and test on iOS Simulator or physical device.
4. This Linux environment cannot compile or sign iOS binaries.
