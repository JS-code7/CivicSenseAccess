import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import CivicSense

ScrollView {
    id: root
    signal closeRequested()
    property var lastResult: null

    ColumnLayout {
        width: parent.width - 32
        x: 16
        spacing: 12

        RowLayout {
            Layout.fillWidth: true
            Button { text: "← Back"; Layout.minimumHeight: 44; onClicked: root.closeRequested() }
            Text {
                text: "Ask CivicSense"
                color: CivicTheme.textPrimary
                font.pixelSize: Math.round(17 * CivicTheme.fontScale)
                font.weight: Font.Bold
            }
            Item { Layout.fillWidth: true }
            StatusChip { text: "Demo Mode"; tone: CivicTheme.warning }
        }

        TextField {
            id: queryField
            Layout.fillWidth: true
            Layout.minimumHeight: CivicTheme.minTouchHeight
            placeholderText: "Type or edit your request (EN / हिन्दी / ગુજરાતી)..."
        }

        Button {
            Layout.fillWidth: true
            Layout.minimumHeight: CivicTheme.primaryTouchHeight
            text: "Submit to Orchestrator"
            onClicked: {
                if (queryField.text.trim().length > 0) {
                    root.lastResult = civicBridge.askAssistant(queryField.text)
                }
            }
        }

        Loader {
            Layout.fillWidth: true
            active: root.lastResult !== null
            sourceComponent: ColumnLayout {
                spacing: 10
                Text {
                    Layout.fillWidth: true
                    wrapMode: Text.WordWrap
                    color: CivicTheme.textPrimary
                    font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                    text: root.lastResult.summary
                }
                SourceEvidenceCard {
                    visible: root.lastResult.sourceId !== ""
                    sourceId: root.lastResult.sourceId
                    title: root.lastResult.sourceTitle
                    excerpt: root.lastResult.sourceExcerpt
                    freshness: "DEMO_PACK"
                }
                Text {
                    Layout.fillWidth: true
                    wrapMode: Text.WordWrap
                    color: CivicTheme.textSecondary
                    font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                    text: "Safety note: " + root.lastResult.safetyNote
                }
            }
        }
    }
}
