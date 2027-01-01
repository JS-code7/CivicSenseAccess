import QtQuick

/*
  GlassSurface — tactile elevated card matching web .surface rules.
  Kids theme gains a playful thicker bottom rim; high contrast removes blur/shadow.
*/
Rectangle {
    id: root
    property bool interactive: false
    property bool subtle: false
    radius: CivicTheme.radiusCard
    color: subtle ? CivicTheme.surfaceSecondary : CivicTheme.glassSurface
    border.width: CivicTheme.cardBorderWidth
    border.color: CivicTheme.border
    clip: true

    Rectangle {
        visible: CivicTheme.cardBottomWidth > 1 && !root.subtle
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.bottom: parent.bottom
        height: CivicTheme.cardBottomWidth
        color: CivicTheme.borderStrong
        opacity: 0.7
    }

    Behavior on color {
        ColorAnimation { duration: CivicTheme.animMs }
    }
}
