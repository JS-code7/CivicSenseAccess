import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    signal openAsk()
    signal navigateTab(int idx)
    signal openAac()
    signal openEmergency()

    ColumnLayout {
        width: parent.width - 32
        x: 16
        spacing: 14

        Item { height: 6 }
        GlassSurface {
            Layout.fillWidth: true
            implicitHeight: heroCol.implicitHeight + 32
            ColumnLayout {
                id: heroCol
                anchors.fill: parent
                anchors.margins: 16
                spacing: 10
                StatusChip {
                    text: civicBridge.backendOnline ? "Six engines • Synced" : "Six engines • Offline Demo"
                    tone: CivicTheme.teal
                }
                Text {
                    Layout.fillWidth: true
                    text: "How can CivicSense help today?"
                    wrapMode: Text.WordWrap
                    color: CivicTheme.textPrimary
                    font.pixelSize: Math.round(20 * CivicTheme.fontScale)
                    font.weight: Font.Bold
                }
                Button {
                    Layout.fillWidth: true
                    Layout.minimumHeight: CivicTheme.primaryTouchHeight
                    text: "Ask CivicSense (Text / Grounded)"
                    onClicked: openAsk()
                }
            }
        }

        // Live server-backed KPIs (shown honestly when synced)
        GridLayout {
            Layout.fillWidth: true
            columns: 2
            rowSpacing: 10
            columnSpacing: 10

            Rectangle {
                Layout.fillWidth: true
                implicitHeight: 74
                radius: CivicTheme.radiusCard
                color: CivicTheme.surface
                border.color: CivicTheme.border
                ColumnLayout {
                    anchors.centerIn: parent
                    Text {
                        Layout.alignment: Qt.AlignHCenter
                        text: civicBridge.backendOnline ? String(civicBridge.journeys.length) : "—"
                        color: CivicTheme.teal; font.pixelSize: 22; font.bold: true
                    }
                    Text { text: "Journeys"; color: CivicTheme.textSecondary; font.pixelSize: 12 }
                }
            }
            Rectangle {
                Layout.fillWidth: true
                implicitHeight: 74
                radius: CivicTheme.radiusCard
                color: CivicTheme.surface
                border.color: CivicTheme.border
                ColumnLayout {
                    anchors.centerIn: parent
                    Text {
                        Layout.alignment: Qt.AlignHCenter
                        text: civicBridge.backendOnline ? String(civicBridge.documents.length) : "—"
                        color: CivicTheme.blue; font.pixelSize: 22; font.bold: true
                    }
                    Text { text: "Documents"; color: CivicTheme.textSecondary; font.pixelSize: 12 }
                }
            }
            Rectangle {
                Layout.fillWidth: true
                implicitHeight: 74
                radius: CivicTheme.radiusCard
                color: CivicTheme.surface
                border.color: CivicTheme.border
                ColumnLayout {
                    anchors.centerIn: parent
                    Text {
                        Layout.alignment: Qt.AlignHCenter
                        text: civicBridge.backendOnline ? String(civicBridge.reminders.length) : "—"
                        color: CivicTheme.navy; font.pixelSize: 22; font.bold: true
                    }
                    Text { text: "Reminders"; color: CivicTheme.textSecondary; font.pixelSize: 12 }
                }
            }
            Rectangle {
                Layout.fillWidth: true
                implicitHeight: 74
                radius: CivicTheme.radiusCard
                color: CivicTheme.surface
                border.color: CivicTheme.border
                ColumnLayout {
                    anchors.centerIn: parent
                    Text {
                        Layout.alignment: Qt.AlignHCenter
                        text: civicBridge.backendOnline ? String(civicBridge.unreadCount) : "—"
                        color: CivicTheme.warning; font.pixelSize: 22; font.bold: true
                    }
                    Text { text: "Unread Alerts"; color: CivicTheme.textSecondary; font.pixelSize: 12 }
                }
            }
        }

        RowLayout {
            Layout.fillWidth: true
            spacing: 10
            Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "Health"; onClicked: navigateTab(1) }
            Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "Government"; onClicked: navigateTab(2) }
            Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "Everyday"; onClicked: navigateTab(3) }
        }

        GlassSurface {
            Layout.fillWidth: true
            implicitHeight: quickCol.implicitHeight + 28
            ColumnLayout {
                id: quickCol
                anchors.fill: parent
                anchors.margins: 14
                spacing: 8
                Text {
                    text: "Quick Inclusive Actions"
                    color: CivicTheme.textPrimary
                    font.pixelSize: Math.round(15 * CivicTheme.fontScale)
                    font.weight: Font.DemiBold
                }
                Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "Refresh Synced Data"; enabled: civicBridge.backendOnline; onClicked: civicBridge.syncAllAsync() }
                Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "AAC Phrase Board"; onClicked: openAac() }
                Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "Emergency Plan (tel:112)"; onClicked: openEmergency() }
            }
        }
        Item { height: 12 }
    }
}
