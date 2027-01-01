import QtQuick
import QtQuick.Layouts

/*
  CivicEmptyState — clean empty-state card with optional next action.
*/
Rectangle {
    id: root
    property string title: "Nothing here yet"
    property string message: ""
    property string actionLabel: ""
    signal actionClicked()

    Layout.fillWidth: true
    implicitHeight: col.implicitHeight + 36
    radius: CivicTheme.radiusCard
    color: CivicTheme.surfaceSecondary
    border.width: 1
    border.color: CivicTheme.borderStrong

    ColumnLayout {
        id: col
        anchors.centerIn: parent
        width: parent.width - 32
        spacing: 6

        Text {
            Layout.fillWidth: true
            text: root.title
            color: CivicTheme.textPrimary
            font.pixelSize: Math.round(14 * CivicTheme.fontScale)
            font.weight: Font.Bold
            horizontalAlignment: Text.AlignHCenter
            wrapMode: Text.WordWrap
        }
        Text {
            visible: root.message !== ""
            Layout.fillWidth: true
            text: root.message
            color: CivicTheme.textSecondary
            font.pixelSize: Math.round(12 * CivicTheme.fontScale)
            horizontalAlignment: Text.AlignHCenter
            wrapMode: Text.WordWrap
        }
        CivicButton {
            visible: root.actionLabel !== ""
            Layout.alignment: Qt.AlignHCenter
            compact: true
            variant: "primary"
            text: root.actionLabel
            onClicked: root.actionClicked()
        }
    }
}
