pragma Singleton
import QtQuick

/*
  Unified CivicSense Access QML Design Token Singleton.
  Delegates palette resolution to ThemeRoot so EverydayTheme, KidsTheme,
  WonderlandTheme, and HighContrastTheme stay strictly synchronized with
  native/src/theme/ThemeManager.cpp and backend/app/static/css/tokens.css.
*/
QtObject {
    property bool darkMode: civicBridge ? civicBridge.darkMode : false
    property string surfaceMode: civicBridge ? civicBridge.surfaceMode : "adaptive_glass"
    property string experienceTheme: civicBridge ? civicBridge.experienceTheme : "everyday_life"
    property double fontScale: civicBridge ? civicBridge.fontScale : 1.0
    property bool reducedMotion: civicBridge ? civicBridge.reducedMotion : false
    property string cinematicMode: "full" // full | balanced | reduced | off

    readonly property var _pal: surfaceMode === "high_contrast"
        ? ThemeRoot.highContrast.palette(darkMode)
        : experienceTheme === "kids_play"
            ? ThemeRoot.kids.palette(darkMode)
            : experienceTheme === "wonderland"
                ? ThemeRoot.wonderland.palette(darkMode)
                : ThemeRoot.everyday.palette(darkMode)

    // MynU Ceramic Brand Anchors
    readonly property color navy: "#27231F"      // Espresso Ink (replaces cold navy)
    readonly property color deepBlue: "#6B432E"  // Roasted Cocoa
    readonly property color blue: "#6B432E"      // Cocoa interactive
    readonly property color sky: "#E6C9B8"       // Warm Blush
    readonly property color yellow: "#D49B54"    // Golden Honey
    readonly property color coral: "#D77C6A"     // Terracotta
    readonly property color danger: _pal.error
    readonly property color warning: _pal.warning
    readonly property color success: _pal.success
    readonly property color info: _pal.information

    // Ember / Page-Burn Signature Tokens (harmonized with Cocoa & Honey)
    readonly property color emberChar: "#27231F"
    readonly property color emberGlow: "#B4632A"
    readonly property color emberHot: "#D49B54"
    readonly property color emberTip: "#F6DFB0"

    // Resolved Semantic Surface & Content Tokens
    readonly property color background: _pal.backgroundPrimary
    readonly property color backgroundSecondary: _pal.backgroundSecondary
    readonly property color surface: _pal.surfacePrimary
    readonly property color surfaceSecondary: _pal.surfaceSecondary
    readonly property color surfaceElevated: _pal.surfaceElevated
    readonly property color glassSurface: surfaceMode === "adaptive_glass" ? _pal.surfaceGlass : _pal.surfacePrimary
    readonly property color primary: _pal.primary
    readonly property color primaryPressed: _pal.primaryPressed
    readonly property color primaryFg: _pal.primaryFg
    readonly property color teal: _pal.accent
    readonly property color accent: _pal.accent
    readonly property color accentFg: _pal.accentFg
    readonly property color accentSecondary: _pal.accentSecondary
    readonly property color focusRing: _pal.focus

    readonly property color heroTop: _pal.heroTop
    readonly property color heroMid: _pal.heroMid
    readonly property color heroBottom: _pal.heroBottom

    readonly property color accentSoft: surfaceMode === "high_contrast"
        ? (darkMode ? "#262626" : "#EAEAEA")
        : experienceTheme === "kids_play"
            ? Qt.rgba(0.95, 0.73, 0.39, 0.28)
            : experienceTheme === "wonderland"
                ? Qt.rgba(0.54, 0.59, 0.49, 0.20)
                : Qt.rgba(0.83, 0.61, 0.33, 0.18)

    readonly property color border: _pal.border
    readonly property color borderStrong: _pal.borderStrong
    readonly property color textPrimary: _pal.textPrimary
    readonly property color textSecondary: _pal.textSecondary
    readonly property color textMuted: _pal.textMuted

    // Shape, Spacing & Touch Geometry
    readonly property int radiusCard: experienceTheme === "kids_play" ? 22
                                    : experienceTheme === "wonderland" ? 20
                                    : 16
    readonly property int radiusControl: experienceTheme === "kids_play" ? 16 : 12
    readonly property int radiusPill: 999
    readonly property int cardBorderWidth: surfaceMode === "high_contrast" ? 2 : 1
    readonly property int cardBottomWidth: surfaceMode === "high_contrast" ? 2 : (experienceTheme === "kids_play" ? 3 : 1)
    readonly property int spacingSm: 8
    readonly property int spacingMd: experienceTheme === "wonderland" ? 16 : 12
    readonly property int spacingLg: experienceTheme === "wonderland" ? 20 : 16
    readonly property int minTouchHeight: experienceTheme === "wonderland" ? 56
                                        : experienceTheme === "kids_play" ? 54
                                        : 48
    readonly property int primaryTouchHeight: Math.max(54, minTouchHeight)
    readonly property int animMs: (reducedMotion || cinematicMode === "off") ? 0
                                : cinematicMode === "reduced" ? 140
                                : experienceTheme === "kids_play" ? 240
                                : experienceTheme === "wonderland" ? 260
                                : 160
}
