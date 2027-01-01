import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Dialog {
    id: dlg
    property string message: "Please confirm before proceeding."
    property string confirmLabel: "Confirm"
    property string confirmVariant: "primary"
    signal confirmed()
    modal: true
    anchors.centerIn: parent
    width: Math.min(parent ? parent.width - 32 : 340, 380)
    padding: 20

    background: Rectangle {
        radius: CivicTheme.radiusCard
        color: CivicTheme.surfaceElevated
        border.width: CivicTheme.cardBorderWidth
        border.color: CivicTheme.borderStrong
    }

    contentItem: ColumnLayout {
        spacing: 16
        Text {
            Layout.fillWidth: true
            text: dlg.message
            wrapMode: Text.WordWrap
            color: CivicTheme.textPrimary
            font.pixelSize: Math.round(14 * CivicTheme.fontScale)
            font.weight: Font.Medium
            lineHeight: 1.3
        }
        RowLayout {
            Layout.fillWidth: true
            spacing: 10
            CivicButton {
                Layout.fillWidth: true
                variant: "secondary"
                text: "Cancel"
                onClicked: dlg.reject()
            }
            CivicButton {
                Layout.fillWidth: true
                variant: dlg.confirmVariant
                text: dlg.confirmLabel
                onClicked: {
                    dlg.confirmed()
                    dlg.accept()
                }
            }
        }
    }
}
