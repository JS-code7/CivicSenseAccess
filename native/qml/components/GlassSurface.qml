import QtQuick
import CivicSense

Rectangle {
    id: root
    property bool interactive: false
    radius: CivicTheme.radiusCard
    color: CivicTheme.glassSurface
    border.width: CivicTheme.surfaceMode === "high_contrast" ? 2 : 1
    border.color: CivicTheme.border
    clip: true

    // Note: Keep dense text, checklists and warnings on opaque solid rectangles.
    // On capable GPUs, MultiEffect blur may be attached only to floating navigation chrome.
    Behavior on color {
        ColorAnimation { duration: CivicTheme.animMs }
    }
}
