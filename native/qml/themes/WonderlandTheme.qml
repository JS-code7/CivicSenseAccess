import QtQuick

QtObject {
    readonly property string id: "wonderland"
    readonly property string title: "Wonderland Experience"
    readonly property string subtitle: "Calm, dignified, storybook-inspired & easy to navigate"

    function palette(dark) {
        return dark ? {
            backgroundPrimary: "#18222C", backgroundSecondary: "#1E2D36",
            surfacePrimary: "#22313F", surfaceGlass: "#D922313F",
            textPrimary: "#F9F6EE", textSecondary: "#E6E2D6",
            primary: "#7DB3A4", accent: "#D8B4F8", accentSecondary: "#F4C29F",
            success: "#86EFAC", warning: "#FCD34D", error: "#FCA5A5",
            border: "#48E6E2D6"
        } : {
            backgroundPrimary: "#FBF8F1", backgroundSecondary: "#EEF4F1",
            surfacePrimary: "#FFFEF9", surfaceGlass: "#E0FFFEF9",
            textPrimary: "#1A314A", textSecondary: "#334E68",
            primary: "#2E6F65", accent: "#7E6BA6", accentSecondary: "#C88A5B",
            success: "#2F7D57", warning: "#B7791F", error: "#B43C3C",
            border: "#291A314A"
        }
    }
}
