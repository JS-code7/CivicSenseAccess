# CivicSense Access — MynU Visual Reconstruction QA Report

**Date:** 2027-01-01  
**Branch:** `feature/civicsense-mynu-visual-rebuild` (`main` untouched)  
**Live Vercel Production:** `https://civicsense-access.vercel.app` (`dpl_HyHwJkLPwgZX3m6xdjc23kpFVWqR`, `READY`)

## Real Visual QA Screenshots Inspected
1. **`mynu_landing_1440.png` (`893,307 B`):** Visually caught faint repeating square seams from the initial `180×180` `<feTurbulence>` SVG tile on `body` and `.landing-view`.
2. **Fix Applied:** Replaced repeating turbulence tiles with seamless full-bleed `512×512` radial ceramic glaze SVGs (`ceramic-grain.svg`, `espresso-grain.svg`) at `background-size: cover; background-repeat: no-repeat;`.
3. **`mynu_landing_clean.png` (`563,719 B`):** Zero tiling seams; crisp `#F6F0E8` cream ceramic background, warm `#27231F` Espresso Ink + `#6B432E` Cocoa serif headline, `#D49B54` Honey circular badge & active sidebar pill, dramatic slanted Espresso→Cocoa→Honey backdrop behind the 3-layer live interactive DOM app composite.

## Automated Verification Results
| Check | Result |
|---|---|
| Backend `pytest` (`--confcutdir=tests`) | **25 passed**, 1 warning (`14.13s`) |
| Web JS syntax (`node --check`) | **`ALL JS OK`** (4/4 files) |
| C++20 `ctest --preset core-tests` | **2/2 passed** (`0.99s`) |
| Native Qt 6.12 Android APK build | **`BUILD SUCCESSFUL in 17s`** (0 C++/QML AOT errors across 23 incremental steps) |
| APK artifact | `artifacts/android/CivicSenseAccess-debug-arm64-v8a.apk` — **69.63 MB**, SHA-256 `1b77e3163b070bc0809aebb594cce8fd8ac45b37edf46b7df7398e9f9564b5b9` |
| `apksigner` / `aapt2` | V2 verified (`CN=Android Debug`, cert SHA-256 `a2f281d500db36a69bff9a1e3d442628e9e56a1ebb21d154252e0ddd95bc5aad`); `org.qtproject.example.civicsense_app`, `compileSdkVersion=37`, `targetSdkVersion=37`, `arm64-v8a` |

## Remaining Honest Limitations
- No physical Android device/emulator attached (`adb devices` empty); APK is compiled, signed, and statically verified.
- Vercel `/healthz` returns `503` until `DATABASE_URL` and `AUTH_SIGNING_KEY` are configured in Vercel Environment Variables.
- Windows headless Chrome clips viewports narrower than ~500px; `<414px` phone-browser verification should be checked on a real device.
- External `Fraunces`/`DM Sans` webfonts are intentionally omitted to keep zero external CDNs; crisp Georgia/Iowan Old Style + system sans + Devanagari/Gujarati fallbacks are active.
- Government packs remain `DEMO`, health non-diagnostic, allergy text-match only, notifications in-app only, email/OCR require external providers, and EEG is simulation only.
