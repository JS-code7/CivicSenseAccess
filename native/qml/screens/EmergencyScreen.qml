import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

/*
  Safety-critical Emergency Assistance screen.
  Distraction-free, high-clarity, ZERO cinematic burn/delay, explicit tel:112 confirmation.
*/
ScrollView {
    id: root
    signal closeRequested()

    clip: true
    contentWidth: availableWidth

    ColumnLayout {
        width: root.availableWidth - 28
        x: 14
        spacing: CivicTheme.spacingLg

        Item { height: 4 }
        CivicHeader {
            showBack: true
            eyebrow: "Safety First"
            title: "Emergency Plan"
            badgeText: "India 112"
            badgeTone: CivicTheme.danger
            onBackClicked: root.closeRequested()
        }

        Rectangle {
            Layout.fillWidth: true
            implicitHeight: warnCol.implicitHeight + 36
            radius: CivicTheme.radiusCard
            color: Qt.rgba(CivicTheme.danger.r, CivicTheme.danger.g, CivicTheme.danger.b, CivicTheme.darkMode ? 0.22 : 0.10)
            border.width: 2
            border.color: CivicTheme.danger

            ColumnLayout {
                id: warnCol
                anchors.fill: parent
                anchors.margins: 18
                spacing: 8
                Text {
                    text: "USER-INITIATED EMERGENCY CALL"
                    color: CivicTheme.danger
                    font.pixelSize: 11
                    font.weight: Font.Bold
                    font.letterSpacing: 1.0
                }
                Text {
                    Layout.fillWidth: true
                    wrapMode: Text.WordWrap
                    color: CivicTheme.textPrimary
                    font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                    font.weight: Font.Medium
                    lineHeight: 1.35
                    text: "CivicSense opens your device dialer only after you confirm. It never claims a call connected or responders were dispatched."
                }
            }
        }

        CivicButton {
            Layout.fillWidth: true
            Layout.minimumHeight: 68
            variant: "danger"
            text: "Call Emergency (tel:112)"
            onClicked: dialDialog.open()
        }

        CivicButton {
            Layout.fillWidth: true
            Layout.minimumHeight: CivicTheme.primaryTouchHeight
            variant: "secondary"
            text: "I am okay — Return to App"
            onClicked: root.closeRequested()
        }

        ConfirmActionDialog {
            id: dialDialog
            message: "Open the Android phone dialer for India Emergency Helpline (tel:112)?"
            confirmLabel: "Open Dialer (112)"
            confirmVariant: "danger"
            onConfirmed: Qt.openUrlExternally("tel:112")
        }
        Item { height: 18 }
    }
}
