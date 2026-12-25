import QtQuick
import QtQuick.Layouts
import CivicSense

Rectangle {
    id: chip
    property string text: ""
    property color tone: CivicTheme.teal
    implicitHeight: 28
    implicitWidth: label.implicitWidth + 20
    radius: 14
    color: Qt.rgba(tone.r, tone.g, tone.b, 0.16)
    border.width: 1
    border.color: Qt.rgba(tone.r, tone.g, tone.b, 0.45)

    Text {
        id: label
        anchors.centerIn: parent
        text: chip.text
        color: CivicTheme.textPrimary
        font.pixelSize: Math.round(12 * CivicTheme.fontScale)
        font.weight: Font.DemiBold
        Accessible.name: chip.text
    }
}
