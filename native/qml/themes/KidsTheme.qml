import QtQuick

QtObject {
    readonly property string id: "kids_play"
    readonly property string title: "Kids Play & Discover"
    readonly property string subtitle: "Honey & apricot studio with tactile cocoa rims"

    function palette(dark) {
        return dark ? {
            backgroundPrimary: "#221813", backgroundSecondary: "#2C1F19",
            surfacePrimary: "#33251E", surfaceSecondary: "#3E2E25", surfaceElevated: "#4A372C",
            surfaceGlass: "#EB33251E",
            textPrimary: "#FBF3E8", textSecondary: "#E6C9B8", textMuted: "#C9AA98",
            primary: "#F2BA63", primaryPressed: "#D49B54", primaryFg: "#27231F",
            accent: "#D77C6A", accentFg: "#27231F", accentSecondary: "#89967C",
            success: "#9FB08E", warning: "#F2BA63", error: "#E89382", information: "#E6C9B8",
            border: "#28FBF3E8", borderStrong: "#44FBF3E8", focus: "#F2BA63",
            heroTop: "#42271B", heroMid: "#6B432E", heroBottom: "#9E5C3E"
        } : {
            backgroundPrimary: "#FBF3E8", backgroundSecondary: "#F8E5D4",
            surfacePrimary: "#FFFCF7", surfaceSecondary: "#F8E5D4", surfaceElevated: "#FFFFFF",
            surfaceGlass: "#F0FFFCF7",
            textPrimary: "#27231F", textSecondary: "#594A3E", textMuted: "#736255",
            primary: "#C46B48", primaryPressed: "#A95738", primaryFg: "#FFFCF7",
            accent: "#7A8B6B", accentFg: "#FFFCF7", accentSecondary: "#D49B54",
            success: "#474D3F", warning: "#6D4E26", error: "#7A3F34", information: "#6B432E",
            border: "#2A6B432E", borderStrong: "#456B432E", focus: "#D49B54",
            heroTop: "#6B432E", heroMid: "#B86847", heroBottom: "#D49B54"
        }
    }
}
