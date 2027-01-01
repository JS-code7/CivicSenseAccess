import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    id: root
    signal closeRequested()
    property string selectedPhrase: ""

    clip: true
    contentWidth: availableWidth

    ColumnLayout {
        width: root.availableWidth - 28
        x: 14
        spacing: CivicTheme.spacingMd

        Item { height: 4 }
        CivicHeader {
            showBack: true
            eyebrow: "AccessCore"
            title: "AAC Phrase Board"
            badgeText: civicBridge.language.toUpperCase()
            badgeTone: CivicTheme.teal
            onBackClicked: root.closeRequested()
        }

        GlassSurface {
            subtle: true
            Layout.fillWidth: true
            implicitHeight: aacNote.implicitHeight + 22
            Text {
                id: aacNote
                anchors.fill: parent
                anchors.margins: 11
                wrapMode: Text.WordWrap
                color: CivicTheme.textSecondary
                font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                text: "Tap any large tile to spotlight and confirm speech output. Speech requires device TTS availability."
            }
        }

        Repeater {
            model: civicBridge.aacPhrases()
            delegate: GlassSurface {
                Layout.fillWidth: true
                implicitHeight: Math.max(CivicTheme.primaryTouchHeight + 18, tileCol.implicitHeight + 26)

                ColumnLayout {
                    id: tileCol
                    anchors.fill: parent
                    anchors.margins: 14
                    spacing: 4
                    Text {
                        text: (modelData.category || "QUICK PHRASE").toUpperCase()
                        color: CivicTheme.accent
                        font.pixelSize: 10
                        font.weight: Font.Bold
                        font.letterSpacing: 0.8
                    }
                    Text {
                        id: phraseLbl
                        Layout.fillWidth: true
                        wrapMode: Text.WordWrap
                        text: civicBridge.language === "hi" ? modelData.hi
                            : civicBridge.language === "gu" ? modelData.gu
                            : modelData.en
                        color: CivicTheme.textPrimary
                        font.pixelSize: Math.round(18 * CivicTheme.fontScale)
                        font.weight: Font.Bold
                    }
                }
                MouseArea {
                    anchors.fill: parent
                    onClicked: {
                        root.selectedPhrase = phraseLbl.text
                        confirmSpeak.open()
                    }
                }
            }
        }

        ConfirmActionDialog {
            id: confirmSpeak
            message: "Confirm speaking phrase aloud: \"" + root.selectedPhrase + "\"\n\n(Note: Audio output depends on native Android TTS support.)"
            confirmLabel: "Speak (TTS)"
            confirmVariant: "accent"
        }
        Item { height: 18 }
    }
}
