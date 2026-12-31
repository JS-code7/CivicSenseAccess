import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    ColumnLayout {
        width: parent.width - 32
        x: 16
        spacing: 12

        Text {
            text: "Government & Citizen Services"
            color: CivicTheme.textPrimary
            font.pixelSize: Math.round(18 * CivicTheme.fontScale)
            font.weight: Font.Bold
        }
        StatusChip { text: "SERVICE PACK CONFIGURATION REQUIRED (DEMO)"; tone: CivicTheme.warning }
        SourceEvidenceCard {
            sourceId: "DEMO-GOV-001"
            title: "Income Certificate Preparation (DEMO)"
            excerpt: "Potential-match guide only — never official eligibility, legal advice, or portal submission."
            freshness: "DEMO_PACK"
        }
        Button {
            Layout.fillWidth: true
            Layout.minimumHeight: CivicTheme.minTouchHeight
            enabled: civicBridge.backendOnline
            text: civicBridge.backendOnline ? "Start Income Certificate Journey" : "Connect Backend to Save Journeys"
            onClicked: civicBridge.createJourneyAsync("government", "svc-income-cert", "Income Certificate Preparation (DEMO)")
        }
        Text {
            text: "Saved Journeys (" + civicBridge.journeys.length + ")"
            color: CivicTheme.textPrimary
            font.weight: Font.Bold
            font.pixelSize: 15
        }
        Repeater {
            model: civicBridge.journeys
            delegate: Rectangle {
                Layout.fillWidth: true
                implicitHeight: jc.implicitHeight + 20
                radius: CivicTheme.radiusCard
                color: CivicTheme.surface
                border.color: CivicTheme.border
                ColumnLayout {
                    id: jc
                    anchors.fill: parent
                    anchors.margins: 12
                    Text { text: modelData.title || ""; color: CivicTheme.textPrimary; font.bold: true; wrapMode: Text.WordWrap; Layout.fillWidth: true }
                    Text { text: (modelData.sector || "") + " • " + (modelData.status || ""); color: CivicTheme.textSecondary; font.pixelSize: 12 }
                }
            }
        }
        Item { height: 12 }
    }
}
