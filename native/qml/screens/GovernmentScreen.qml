import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import CivicSense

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
        StatusChip { text: "SERVICE PACK CONFIGURATION REQUIRED"; tone: CivicTheme.warning }
        SourceEvidenceCard {
            sourceId: "DEMO-GOV-001"
            title: "Income Certificate Preparation (DEMO)"
            excerpt: "Potential-match guide only — never official eligibility, legal advice, or portal submission."
            freshness: "DEMO_PACK"
        }
        Text {
            Layout.fillWidth: true
            wrapMode: Text.WordWrap
            color: CivicTheme.textSecondary
            font.pixelSize: Math.round(13 * CivicTheme.fontScale)
            text: "Required documents checklist: Identity Proof, Address Proof, Income Declaration Draft."
        }
    }
}
