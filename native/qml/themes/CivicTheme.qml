pragma Singleton
import QtQuick

QtObject {
    property bool darkMode: civicBridge ? civicBridge.darkMode : false
    property string surfaceMode: civicBridge ? civicBridge.surfaceMode : "adaptive_glass"
    property double fontScale: civicBridge ? civicBridge.fontScale : 1.0
    property bool reducedMotion: civicBridge ? civicBridge.reducedMotion : false

    // CivicSense Aurora Glass palette
    readonly property color navy: "#16345B"
    readonly property color blue: "#1E5B93"
    readonly property color teal: "#078A83"
    readonly property color sky: "#38BDF8"
    readonly property color danger: "#DC2626"
    readonly property color warning: "#D97706"
    readonly property color success: "#059669"

    readonly property color background: surfaceMode === "high_contrast"
        ? (darkMode ? "#000000" : "#FFFFFF")
        : (darkMode ? "#0B1628" : "#F1F5F9")

    readonly property color surface: surfaceMode === "high_contrast"
        ? (darkMode ? "#0A0A0A" : "#FFFFFF")
        : (darkMode ? "#13233D" : "#FFFFFF")

    readonly property color glassSurface: surfaceMode === "adaptive_glass"
        ? (darkMode ? Qt.rgba(0.075, 0.137, 0.239, 0.74) : Qt.rgba(1, 1, 1, 0.78))
        : surface

    readonly property color border: surfaceMode === "high_contrast"
        ? (darkMode ? "#FFFFFF" : "#000000")
        : (darkMode ? Qt.rgba(0.58, 0.72, 0.88, 0.25) : Qt.rgba(0.09, 0.20, 0.36, 0.14))

    readonly property color textPrimary: darkMode ? "#F8FAFC" : "#0F172A"
    readonly property color textSecondary: darkMode ? "#CBD5E1" : "#475569"

    readonly property int radiusCard: 18
    readonly property int radiusControl: 12
    readonly property int minTouchHeight: 48
    readonly property int primaryTouchHeight: 56
    readonly property int animMs: reducedMotion ? 0 : 180
}
