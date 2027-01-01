import QtQuick
import QtQuick.Layouts

/*
  CivicHeader — consistent sub-screen / overlay title header with optional back action.
*/
RowLayout {
    id: hdr
    property string eyebrow: ""
    property string title: ""
    property string badgeText: ""
    property color badgeTone: CivicTheme.teal
    property bool showBack: false
    signal backClicked()

    Layout.fillWidth: true
    spacing: 10

    CivicButton {
        visible: hdr.showBack
        compact: true
        variant: "secondary"
        text: "← Back"
        onClicked: hdr.backClicked()
    }

    ColumnLayout {
        Layout.fillWidth: true
        spacing: 1
        Text {
            visible: hdr.eyebrow !== ""
            text: hdr.eyebrow.toUpperCase()
            color: CivicTheme.accent
            font.pixelSize: Math.round(10 * CivicTheme.fontScale)
            font.weight: Font.Bold
            font.letterSpacing: 0.9
        }
        Text {
            Layout.fillWidth: true
            text: hdr.title
            color: CivicTheme.textPrimary
            font.pixelSize: Math.round(19 * CivicTheme.fontScale)
            font.weight: Font.Bold
            elide: Text.ElideRight
        }
    }

    StatusChip {
        visible: hdr.badgeText !== ""
        text: hdr.badgeText
        tone: hdr.badgeTone
    }
}
