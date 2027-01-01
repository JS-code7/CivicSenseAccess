import QtQuick
import QtQuick.Layouts

/*
  CivicSectionHeader — consistent eyebrow + title + optional count chip.
*/
RowLayout {
    id: root
    property string eyebrow: ""
    property string title: ""
    property string countText: ""

    Layout.fillWidth: true
    spacing: 8

    ColumnLayout {
        Layout.fillWidth: true
        spacing: 1
        Text {
            visible: root.eyebrow !== ""
            text: root.eyebrow.toUpperCase()
            color: CivicTheme.accent
            font.pixelSize: Math.round(10 * CivicTheme.fontScale)
            font.weight: Font.Bold
            font.letterSpacing: 0.8
        }
        Text {
            text: root.title
            color: CivicTheme.textPrimary
            font.pixelSize: Math.round(15 * CivicTheme.fontScale)
            font.weight: Font.Bold
            Layout.fillWidth: true
            elide: Text.ElideRight
        }
    }

    StatusChip {
        visible: root.countText !== ""
        text: root.countText
        tone: CivicTheme.primary
    }
}
