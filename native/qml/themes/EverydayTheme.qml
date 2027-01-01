import QtQuick

QtObject {
    readonly property string id: "everyday_life"
    readonly property string title: "Everyday Life"
    readonly property string subtitle: "MynU warm ceramic — cream, cocoa, honey & espresso ink"

    function palette(dark) {
        return dark ? {
            backgroundPrimary: "#1B1714", backgroundSecondary: "#221D19",
            surfacePrimary: "#26211D", surfaceSecondary: "#302924", surfaceElevated: "#38302A",
            surfaceGlass: "#E626211D",
            textPrimary: "#F6F0E8", textSecondary: "#D6CABC", textMuted: "#ABA093",
            primary: "#D49B54", primaryPressed: "#B9823E", primaryFg: "#1B1714",
            accent: "#9FB08E", accentFg: "#1B1714", accentSecondary: "#E6C9B8",
            success: "#9FB08E", warning: "#E5B16C", error: "#E89382", information: "#D9B69A",
            border: "#1CF6F0E8", borderStrong: "#33F6F0E8", focus: "#E5B16C",
            heroTop: "#14110E", heroMid: "#3A271E", heroBottom: "#4F3627"
        } : {
            backgroundPrimary: "#F6F0E8", backgroundSecondary: "#EFE6DA",
            surfacePrimary: "#FFFCF7", surfaceSecondary: "#F0E3D7", surfaceElevated: "#FFFFFF",
            surfaceGlass: "#EBFFFCF7",
            textPrimary: "#27231F", textSecondary: "#594F46", textMuted: "#70655B",
            primary: "#6B432E", primaryPressed: "#523222", primaryFg: "#FFFCF7",
            accent: "#D49B54", accentFg: "#27231F", accentSecondary: "#89967C",
            success: "#474D3F", warning: "#6D4E26", error: "#7A3F34", information: "#6B432E",
            border: "#246B432E", borderStrong: "#3D6B432E", focus: "#D49B54",
            heroTop: "#27231F", heroMid: "#4E3426", heroBottom: "#6B432E"
        }
    }
}
