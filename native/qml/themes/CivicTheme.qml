pragma Singleton
import QtQuick

QtObject {
    property bool darkMode: civicBridge ? civicBridge.darkMode : false
    property string surfaceMode: civicBridge ? civicBridge.surfaceMode : "adaptive_glass"
    property string experienceTheme: civicBridge ? civicBridge.experienceTheme : "everyday_life"
    property double fontScale: civicBridge ? civicBridge.fontScale : 1.0
    property bool reducedMotion: civicBridge ? civicBridge.reducedMotion : false

    // Core CivicSense Brand Tokens + Three Experience Themes
    readonly property color navy: "#18345B"
    readonly property color blue: "#2B8FD7"
    readonly property color teal: experienceTheme === "wonderland" ? "#275E55"
                                : experienceTheme === "kids_play" ? "#0369A1"
                                : "#12A99A"
    readonly property color sky: "#38BDF8"
    readonly property color yellow: "#FFCF43"
    readonly property color danger: "#D93832"
    readonly property color warning: "#D97706"
    readonly property color success: "#059669"

    readonly property color background: surfaceMode === "high_contrast"
        ? (darkMode ? "#000000" : "#FFFFFF")
        : darkMode
            ? (experienceTheme === "wonderland" ? "#162127" : experienceTheme === "kids_play" ? "#0F1D36" : "#0B1628")
            : (experienceTheme === "wonderland" ? "#FBF8F1" : experienceTheme === "kids_play" ? "#EBF7FE" : "#FFF8EE")

    readonly property color surface: surfaceMode === "high_contrast"
        ? (darkMode ? "#0A0A0A" : "#FFFFFF")
        : darkMode
            ? (experienceTheme === "wonderland" ? "#20313A" : experienceTheme === "kids_play" ? "#1A3359" : "#13233D")
            : "#FFFDF9"

    readonly property color glassSurface: surfaceMode === "adaptive_glass"
        ? (darkMode ? Qt.rgba(0.075, 0.137, 0.239, 0.84) : Qt.rgba(1, 0.992, 0.976, 0.88))
        : surface

    readonly property color border: surfaceMode === "high_contrast"
        ? (darkMode ? "#FFFFFF" : "#000000")
        : (darkMode ? Qt.rgba(0.58, 0.72, 0.88, 0.28) : Qt.rgba(0.09, 0.20, 0.36, 0.15))

    readonly property color textPrimary: darkMode ? "#F8FAFC" : "#18345B"
    readonly property color textSecondary: darkMode ? "#CBD5E1" : "#52637A"

    readonly property int radiusCard: experienceTheme === "kids_play" ? 22
                                    : experienceTheme === "wonderland" ? 20
                                    : 16
    readonly property int radiusControl: experienceTheme === "kids_play" ? 16 : 12
    readonly property int minTouchHeight: experienceTheme === "everyday_life" ? 48 : 52
    readonly property int primaryTouchHeight: 56
    readonly property int animMs: reducedMotion ? 0 : 180
}
