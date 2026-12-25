import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import CivicSense

Dialog {
    id: dlg
    property string message: "Please confirm before proceeding."
    property string confirmLabel: "Confirm"
    signal confirmed()
    modal: true
    anchors.centerIn: parent
    width: Math.min(parent ? parent.width - 32 : 340, 380)

    background: Rectangle {
        radius: CivicTheme.radiusCard
        color: CivicTheme.surface
        border.width: 1
        border.color: CivicTheme.border
    }

    contentItem: ColumnLayout {
        spacing: 14
        Text {
            Layout.fillWidth: true
            text: dlg.message
            wrapMode: Text.WordWrap
            color: CivicTheme.textPrimary
            font.pixelSize: Math.round(14 * CivicTheme.fontScale)
        }
        RowLayout {
            Layout.fillWidth: true
            spacing: 10
            Button {
                Layout.fillWidth: true
                Layout.minimumHeight: CivicTheme.minTouchHeight
                text: "Cancel"
                onClicked: dlg.reject()
            }
            Button {
                Layout.fillWidth: true
                Layout.minimumHeight: CivicTheme.minTouchHeight
                text: dlg.confirmLabel
                onClicked: {
                    dlg.confirmed()
                    dlg.accept()
                }
            }
        }
    }
}
