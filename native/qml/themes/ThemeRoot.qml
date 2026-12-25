pragma Singleton
import QtQuick

QtObject {
    property string activeExperience: "everyday_life" // kids_play | everyday_life | wonderland
    property bool darkMode: false
    property string surfaceMode: "adaptive_glass" // adaptive_glass | solid | high_contrast
    property bool reducedMotion: false
    property double fontScale: 1.0

    readonly property var currentPalette: surfaceMode === "high_contrast"
        ? highContrast.palette(darkMode)
        : activeExperience === "kids_play"
            ? kids.palette(darkMode)
            : activeExperience === "wonderland"
                ? wonderland.palette(darkMode)
                : everyday.palette(darkMode)

    readonly property int animMs: reducedMotion ? 0
        : activeExperience === "kids_play" ? 240
        : activeExperience === "wonderland" ? 260
        : 160

    readonly property int radiusCard: activeExperience === "kids_play" ? 22
        : activeExperience === "wonderland" ? 20
        : 16

    readonly property int minTouchHeight: activeExperience === "wonderland" ? 56
        : activeExperience === "kids_play" ? 54
        : 48

    property KidsTheme kids: KidsTheme {}
    property EverydayTheme everyday: EverydayTheme {}
    property WonderlandTheme wonderland: WonderlandTheme {}
    property HighContrastTheme highContrast: HighContrastTheme {}
}
