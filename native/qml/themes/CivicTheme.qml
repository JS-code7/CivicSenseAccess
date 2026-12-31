pragma Singleton
import QtQuick

QtObject {
    property bool darkMode: civicBridge ? civicBridge.darkMode : false
    property string surfaceMode: civicBridge ? civicBridge.surfaceMode : "adaptive_glass"
    property string experienceTheme: civicBridge ? civicBridge.experienceTheme : "everyday_life"
    property double fontScale: civicBridge ? civicBridge.fontScale : 1.0
    property bool reducedMotion: civicBridge ? civicBridge.reducedMotion : false
    property string cinematicMode: "full" // full | balanced | reduced | off

    // Core CivicSense Brand Tokens + Three Experience Themes
    readonly property color navy: "#18345B"
    readonly property color deepBlue: "#234C78"
    readonly property color blue: "#2B8FD7"
    readonly property color teal: experienceTheme === "wonderland" ? "#21574E"
                                : experienceTheme === "kids_play" ? "#026AA2"
                                : "#0D8C80"
    readonly property color sky: "#38BDF8"
    readonly property color yellow: "#FFCF43"
    readonly property color coral: "#FF7C64"
    readonly property color danger: "#D93832"
    readonly property color warning: "#D97706"
    readonly property color success: "#0D8050"

    // Ember Signature Tokens
    readonly property color emberChar: "#2A160B"
    readonly property color emberGlow: "#C95B14"
    readonly property color emberHot: "#FF9F2E"
    readonly property color emberTip: "#FFE38A"

    readonly property color background: surfaceMode === "high_contrast"
        ? (darkMode ? "#000000" : "#FFFFFF")
        : darkMode
            ? (experienceTheme === "wonderland" ? "#0E1716" : experienceTheme === "kids_play" ? "#0A172B" : "#07101C")
            : (experienceTheme === "wonderland" ? "#F6F2E9" : experienceTheme === "kids_play" ? "#EEF8FF" : "#F5F4F0")

    readonly property color surface: surfaceMode === "high_contrast"
        ? (darkMode ? "#0A0A0A" : "#FFFFFF")
        : darkMode
            ? (experienceTheme === "wonderland" ? "#172524" : experienceTheme === "kids_play" ? "#132847" : "#0E1B2F")
            : "#FFFDF9"

    readonly property color glassSurface: surfaceMode === "adaptive_glass"
        ? (darkMode ? Qt.rgba(0.055, 0.106, 0.184, 0.86) : Qt.rgba(1, 0.992, 0.976, 0.90))
        : surface

    readonly property color accentSoft: experienceTheme === "kids_play"
        ? Qt.rgba(1.0, 0.81, 0.26, 0.28)
        : experienceTheme === "wonderland"
            ? Qt.rgba(0.42, 0.34, 0.59, 0.14)
            : Qt.rgba(0.07, 0.66, 0.60, 0.14)

    readonly property color border: surfaceMode === "high_contrast"
        ? (darkMode ? "#FFFFFF" : "#000000")
        : (darkMode ? Qt.rgba(0.58, 0.72, 0.88, 0.24) : Qt.rgba(0.09, 0.20, 0.36, 0.14))

    readonly property color textPrimary: darkMode ? "#F3F7FC" : (experienceTheme === "wonderland" ? "#1C3530" : "#132846")
    readonly property color textSecondary: darkMode ? "#B6C7DC" : (experienceTheme === "wonderland" ? "#4B605C" : "#4A5B73")

    readonly property int radiusCard: experienceTheme === "kids_play" ? 24
                                    : experienceTheme === "wonderland" ? 22
                                    : 16
    readonly property int radiusControl: experienceTheme === "kids_play" ? 16 : 12
    readonly property int minTouchHeight: experienceTheme === "everyday_life" ? 48 : 52
    readonly property int primaryTouchHeight: 56
    readonly property int animMs: (reducedMotion || cinematicMode === "off") ? 0 : (cinematicMode === "reduced" ? 140 : 220)
}
