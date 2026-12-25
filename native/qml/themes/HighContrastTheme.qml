import QtQuick

QtObject {
    function palette(dark) {
        return dark ? {
            backgroundPrimary: "#000000", backgroundSecondary: "#0A0A0A",
            surfacePrimary: "#000000", surfaceGlass: "#FF000000",
            textPrimary: "#FFFFFF", textSecondary: "#FFFFFF",
            primary: "#00E5FF", accent: "#FFD600", accentSecondary: "#69F0AE",
            success: "#69F0AE", warning: "#FFD600", error: "#FF5252",
            border: "#FFFFFFFF"
        } : {
            backgroundPrimary: "#FFFFFF", backgroundSecondary: "#F8FAFC",
            surfacePrimary: "#FFFFFF", surfaceGlass: "#FFFFFFFF",
            textPrimary: "#000000", textSecondary: "#000000",
            primary: "#003366", accent: "#00665C", accentSecondary: "#5B21B6",
            success: "#065F46", warning: "#92400E", error: "#991B1B",
            border: "#FF000000"
        }
    }
}
