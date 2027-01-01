import QtQuick

QtObject {
    readonly property string id: "wonderland"
    readonly property string title: "Wonderland Experience"
    readonly property string subtitle: "Sage & linen sanctuary — calm ivory, olive sage & blush"

    function palette(dark) {
        return dark ? {
            backgroundPrimary: "#181C16", backgroundSecondary: "#20261D",
            surfacePrimary: "#262D23", surfaceSecondary: "#313A2D", surfaceElevated: "#3B4636",
            surfaceGlass: "#E6262D23",
            textPrimary: "#F6F0E8", textSecondary: "#CFD6C5", textMuted: "#A5AE9B",
            primary: "#A3B195", primaryPressed: "#89967C", primaryFg: "#181C16",
            accent: "#E6C9B8", accentFg: "#27231F", accentSecondary: "#D49B54",
            success: "#A3B195", warning: "#E5B16C", error: "#E89382", information: "#E6C9B8",
            border: "#24F6F0E8", borderStrong: "#3CF6F0E8", focus: "#E6C9B8",
            heroTop: "#1F261D", heroMid: "#3B4636", heroBottom: "#596650"
        } : {
            backgroundPrimary: "#FBF8F1", backgroundSecondary: "#ECEFE6",
            surfacePrimary: "#FFFCF7", surfaceSecondary: "#ECEFE6", surfaceElevated: "#FFFFFF",
            surfaceGlass: "#EBFFFCF7",
            textPrimary: "#27231F", textSecondary: "#4E5548", textMuted: "#6A7263",
            primary: "#4E5B46", primaryPressed: "#3B4636", primaryFg: "#FFFCF7",
            accent: "#89967C", accentFg: "#27231F", accentSecondary: "#E6C9B8",
            success: "#474D3F", warning: "#6D4E26", error: "#7A3F34", information: "#4E5B46",
            border: "#243B4636", borderStrong: "#3D3B4636", focus: "#89967C",
            heroTop: "#3B4636", heroMid: "#596650", heroBottom: "#7A6B5C"
        }
    }
}
