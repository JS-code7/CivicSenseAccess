import QtQuick

QtObject {
    readonly property string id: "kids_play"
    readonly property string title: "Kids Play & Discover"
    readonly property string subtitle: "Playful, colourful, educational & guardian-safe"

    function palette(dark) {
        return dark ? {
            backgroundPrimary: "#0F1D36", backgroundSecondary: "#162A4D",
            surfacePrimary: "#1B335C", surfaceGlass: "#CC1B335C",
            textPrimary: "#F8FAFC", textSecondary: "#E0F2FE",
            primary: "#38BDF8", accent: "#FBBF24", accentSecondary: "#FB7185",
            success: "#34D399", warning: "#FBBF24", error: "#FB7185",
            border: "#557DD3FC"
        } : {
            backgroundPrimary: "#EBF8FF", backgroundSecondary: "#FDF4E3",
            surfacePrimary: "#FFFFFF", surfaceGlass: "#D6FFFFFF",
            textPrimary: "#0F2942", textSecondary: "#1E3A5F",
            primary: "#0284C7", accent: "#14B8A6", accentSecondary: "#F97316",
            success: "#10B981", warning: "#F59E0B", error: "#EF4444",
            border: "#380284C7"
        }
    }
}
