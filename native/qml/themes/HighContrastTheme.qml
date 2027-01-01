import QtQuick

QtObject {
    function palette(dark) {
        return dark ? {
            backgroundPrimary: "#000000", backgroundSecondary: "#0A0A0A",
            surfacePrimary: "#000000", surfaceSecondary: "#141414", surfaceElevated: "#1F1F1F",
            surfaceGlass: "#FF000000",
            textPrimary: "#FFFFFF", textSecondary: "#F0F0F0", textMuted: "#E0E0E0",
            primary: "#00E5FF", primaryPressed: "#00B8D4", primaryFg: "#000000",
            accent: "#FFD600", accentFg: "#000000", accentSecondary: "#69F0AE",
            success: "#69F0AE", warning: "#FFD600", error: "#FF5252", information: "#40C4FF",
            border: "#FFFFFFFF", borderStrong: "#FFFFFFFF", focus: "#FFD600",
            heroTop: "#000000", heroMid: "#0A0A0A", heroBottom: "#141414"
        } : {
            backgroundPrimary: "#FFFFFF", backgroundSecondary: "#F3F3F3",
            surfacePrimary: "#FFFFFF", surfaceSecondary: "#F3F3F3", surfaceElevated: "#FFFFFF",
            surfaceGlass: "#FFFFFFFF",
            textPrimary: "#000000", textSecondary: "#1A1A1A", textMuted: "#2B2B2B",
            primary: "#002F6C", primaryPressed: "#001F3F", primaryFg: "#FFFFFF",
            accent: "#00574B", accentFg: "#FFFFFF", accentSecondary: "#5B21B6",
            success: "#065F46", warning: "#92400E", error: "#991B1B", information: "#075985",
            border: "#FF000000", borderStrong: "#FF000000", focus: "#D93832",
            heroTop: "#002F6C", heroMid: "#002F6C", heroBottom: "#001F3F"
        }
    }
}
