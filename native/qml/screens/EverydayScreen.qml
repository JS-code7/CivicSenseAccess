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
            text: "Everyday Life & Household"
            color: CivicTheme.textPrimary
            font.pixelSize: Math.round(18 * CivicTheme.fontScale)
            font.weight: Font.Bold
        }
        SourceEvidenceCard {
            sourceId: "DEMO-EVD-001"
            title: "Bills, Planner, Tasks & Find My Object"
            excerpt: "Offline tracking only. No payment processing without authorised integration; untagged objects use manual last-seen notes."
            freshness: "LOCAL"
        }
    }
}
