# CivicSense Access — Web ↔ Native Android Design Mapping

| Design Aspect | Web Implementation | Native Qt 6.12 / QML Android |
|---|---|---|
| Core Tokens | `backend/app/static/css/tokens.css` | `native/src/theme/ThemeManager.cpp` + `CivicTheme.qml` |
| Texture Layer | Self-hosted `ceramic-grain.svg` / `espresso-grain.svg` | Tonal ceramic layering (`#F6F0E8` / `#FFFCF7` / `#F0E3D7`) for 60 FPS Android performance |
| Primary Nav | `256px ↔ 72px` `#27231F` Ink rail with `#D49B54` Honey active pill | `CivicBottomNavigation.qml` floating pill bar (`48/54/56dp`) |
| Command Search | `Ctrl+K` / `Cmd+K` modal (`openCommandPalette()`) | Header `Quick` button opening `quickSheet` Dialog |
| Journey Flow | `openJourneyWizard()` (3 steps, inline validation, confirm checkbox) | `GovernmentScreen.qml` 3-step `Dialog` wired to `saveJourneyStepAsync` / `completeJourneyAsync` |
| Experience Themes | `everyday_life`, `kids_play`, `wonderland` | Identical IDs, live pure reactive bindings via `ThemeRoot.qml` |
| Page-Burn Transition | `#pageBurnLayer` + `#csBurnTurbulence` + Canvas2D embers | `PageBurnOverlay.qml` diagonal ember sweep (`NumberAnimation`) |
| Emergency Safety | Zero-burn confirmation modal → `tel:112` | Zero-burn `EmergencyScreen.qml` → `ConfirmActionDialog` → `tel:112` |
