import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import CivicSense

ScrollView {
    id: root
    signal closeRequested()

    ColumnLayout {
        width: parent.width - 32
        x: 16
        spacing: 12

        RowLayout {
            Button { text: "← Back"; onClicked: root.closeRequested() }
            Text { text: "Emergency Plan"; color: CivicTheme.danger; font.weight: Font.Bold; font.pixelSize: 18 }
        }
        Text {
            Layout.fillWidth: true
            wrapMode: Text.WordWrap
            color: CivicTheme.textSecondary
            text: "User-initiated dial only. CivicSense never claims a call connected or responders were dispatched without verified response."
        }
        Button {
            Layout.fillWidth: true
            Layout.minimumHeight: CivicTheme.primaryTouchHeight
            text: "Call Emergency (tel:112)"
            onClicked: dialDialog.open()
        }
        Button {
            Layout.fillWidth: true
            Layout.minimumHeight: CivicTheme.minTouchHeight
            text: "I am okay (Dismiss)"
            onClicked: root.closeRequested()
        }
        ConfirmActionDialog {
            id: dialDialog
            message: "Open device dialer for tel:112?"
            confirmLabel: "Open Dialer"
            onConfirmed: Qt.openUrlExternally("tel:112")
        }
    }
}
