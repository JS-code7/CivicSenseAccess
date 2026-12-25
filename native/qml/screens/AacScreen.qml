import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import CivicSense

ScrollView {
    id: root
    signal closeRequested()
    property string selectedPhrase: ""

    ColumnLayout {
        width: parent.width - 32
        x: 16
        spacing: 10

        RowLayout {
            Button { text: "← Back"; onClicked: root.closeRequested() }
            Text { text: "AAC Phrase Board"; color: CivicTheme.textPrimary; font.weight: Font.Bold; font.pixelSize: 17 }
        }
        Repeater {
            model: civicBridge.aacPhrases()
            delegate: Button {
                Layout.fillWidth: true
                Layout.minimumHeight: CivicTheme.primaryTouchHeight
                text: civicBridge.language === "hi" ? modelData.hi
                    : civicBridge.language === "gu" ? modelData.gu
                    : modelData.en
                onClicked: {
                    root.selectedPhrase = text
                    confirmSpeak.open()
                }
            }
        }
        ConfirmActionDialog {
            id: confirmSpeak
            message: "Confirm speaking phrase aloud: \"" + root.selectedPhrase + "\""
            confirmLabel: "Speak (TTS)"
        }
    }
}
