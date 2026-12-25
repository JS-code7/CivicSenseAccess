import QtQuick

QtObject {
    readonly property string id: "everyday_life"
    readonly property string title: "Everyday Life"
    readonly property string subtitle: "Clean, modern, practical & efficient"

    function palette(dark) {
        return dark ? {
            backgroundPrimary: "#0B1628", backgroundSecondary: "#0F2038",
            surfacePrimary: "#13233D", surfaceGlass: "#CC13233D",
            textPrimary: "#F8FAFC", textSecondary: "#CBD5E1",
            primary: "#38BDF8", accent: "#2DD4BF", accentSecondary: "#60A5FA",
            success: "#34D399", warning: "#FBBF24", error: "#F87171",
            border: "#4094A3B8"
        } : {
            backgroundPrimary: "#F1F5F9", backgroundSecondary: "#E6F4F3",
            surfacePrimary: "#FFFFFF", surfaceGlass: "#D2FFFFFF",
            textPrimary: "#0F172A", textSecondary: "#334155",
            primary: "#16345B", accent: "#078A83", accentSecondary: "#1E5B93",
            success: "#059669", warning: "#D97706", error: "#DC2626",
            border: "#2416345B"
        }
    }
}
