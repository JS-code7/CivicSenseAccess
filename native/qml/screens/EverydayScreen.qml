import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    ColumnLayout {
        width: parent.width - 32
        x: 16
        spacing: 12

        Text {
            text: "Everyday Life, Docs & Reminders"
            color: CivicTheme.textPrimary
            font.pixelSize: Math.round(18 * CivicTheme.fontScale)
            font.weight: Font.Bold
        }
        SourceEvidenceCard {
            sourceId: "DEMO-EVD-001"
            title: "Bills, Planner, Documents & Reminders"
            excerpt: "In-app reminders only. No payment processing or OS push delivery without authorised integration."
            freshness: "LOCAL"
        }
        RowLayout {
            Layout.fillWidth: true
            TextField { id: docField; Layout.fillWidth: true; placeholderText: "Add document name…" }
            Button {
                text: "Add"
                enabled: civicBridge.backendOnline && docField.text.trim().length > 0
                onClicked: { civicBridge.createDocumentAsync(docField.text.trim(), "Required"); docField.text = "" }
            }
        }
        Text { text: "Documents (" + civicBridge.documents.length + ")"; color: CivicTheme.textPrimary; font.bold: true }
        Repeater {
            model: civicBridge.documents
            delegate: Rectangle {
                Layout.fillWidth: true
                implicitHeight: 46
                radius: 10
                color: CivicTheme.surface
                border.color: CivicTheme.border
                RowLayout {
                    anchors.fill: parent
                    anchors.leftMargin: 12
                    anchors.rightMargin: 12
                    Text { text: modelData.title || ""; color: CivicTheme.textPrimary; Layout.fillWidth: true; elide: Text.ElideRight }
                    Text { text: modelData.status || ""; color: CivicTheme.teal; font.pixelSize: 12; font.bold: true }
                }
            }
        }
        RowLayout {
            Layout.fillWidth: true
            TextField { id: remField; Layout.fillWidth: true; placeholderText: "New reminder title…" }
            Button {
                text: "Save"
                enabled: civicBridge.backendOnline && remField.text.trim().length > 0
                onClicked: { civicBridge.createReminderAsync(remField.text.trim(), "2027-01-10T09:00"); remField.text = "" }
            }
        }
        Text { text: "Reminders (" + civicBridge.reminders.length + ")"; color: CivicTheme.textPrimary; font.bold: true }
        Repeater {
            model: civicBridge.reminders
            delegate: Rectangle {
                Layout.fillWidth: true
                implicitHeight: 52
                radius: 10
                color: CivicTheme.surface
                border.color: CivicTheme.border
                RowLayout {
                    anchors.fill: parent
                    anchors.leftMargin: 12
                    anchors.rightMargin: 12
                    ColumnLayout {
                        Layout.fillWidth: true
                        spacing: 0
                        Text { text: modelData.title || ""; color: CivicTheme.textPrimary; elide: Text.ElideRight; Layout.fillWidth: true }
                        Text { text: modelData.status || ""; color: CivicTheme.textSecondary; font.pixelSize: 11 }
                    }
                    Button {
                        visible: modelData.status === "pending"
                        text: "Done"
                        onClicked: civicBridge.completeReminderAsync(modelData.id)
                    }
                }
            }
        }
        Button {
            Layout.fillWidth: true
            visible: civicBridge.unreadCount > 0
            text: "Mark " + civicBridge.unreadCount + " Notifications Read"
            onClicked: civicBridge.markAllNotificationsReadAsync()
        }
        Item { height: 12 }
    }
}
