import QtQuick
import QtQuick.Layouts

Rectangle {
    id: chip
    property string text: ""
    property color tone: CivicTheme.teal
    property bool solid: false
    implicitHeight: 26
    implicitWidth: Math.min(280, row.implicitWidth + 18)
    radius: CivicTheme.radiusPill
    color: solid ? tone : Qt.rgba(tone.r, tone.g, tone.b, CivicTheme.darkMode ? 0.22 : 0.14)
    border.width: CivicTheme.surfaceMode === "high_contrast" ? 1.5 : 1
    border.color: solid ? "transparent" : Qt.rgba(tone.r, tone.g, tone.b, CivicTheme.darkMode ? 0.55 : 0.36)

    RowLayout {
        id: row
        anchors.centerIn: parent
        spacing: 5
        Rectangle {
            width: 6
            height: 6
            radius: 3
            color: chip.solid ? "#FFFFFF" : chip.tone
        }
        Text {
            text: chip.text
            color: chip.solid ? "#FFFFFF" : CivicTheme.textPrimary
            font.pixelSize: Math.round(11 * CivicTheme.fontScale)
            font.weight: Font.Bold
            elide: Text.ElideRight
            Layout.maximumWidth: 240
            Accessible.name: chip.text
        }
    }
}
