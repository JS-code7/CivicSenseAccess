import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    id: root
    property int sectionTab: 0 // 0: Documents | 1: Reminders | 2: Alerts

    clip: true
    contentWidth: availableWidth

    ColumnLayout {
        width: root.availableWidth - 28
        x: 14
        spacing: CivicTheme.spacingMd

        Item { height: 4 }
        CivicHeader {
            eyebrow: "DocSense • CivicPulse"
            title: "Everyday & Documents"
            badgeText: civicBridge.unreadCount > 0 ? (civicBridge.unreadCount + " unread") : "All caught up"
            badgeTone: civicBridge.unreadCount > 0 ? CivicTheme.warning : CivicTheme.success
        }

        // Segmented Section Switcher
        RowLayout {
            Layout.fillWidth: true
            spacing: 6
            CivicButton { Layout.fillWidth: true; compact: true; variant: root.sectionTab === 0 ? "primary" : "secondary"; text: "Docs (" + civicBridge.documents.length + ")"; onClicked: root.sectionTab = 0 }
            CivicButton { Layout.fillWidth: true; compact: true; variant: root.sectionTab === 1 ? "primary" : "secondary"; text: "Reminders (" + civicBridge.reminders.length + ")"; onClicked: root.sectionTab = 1 }
            CivicButton { Layout.fillWidth: true; compact: true; variant: root.sectionTab === 2 ? "primary" : "secondary"; text: "Alerts (" + civicBridge.unreadCount + ")"; onClicked: root.sectionTab = 2 }
        }

        // DOCUMENTS SECTION
        ColumnLayout {
            visible: root.sectionTab === 0
            Layout.fillWidth: true
            spacing: 10

            SourceEvidenceCard {
                Layout.fillWidth: true
                sourceId: "LOCAL-DOCS"
                title: "Document Readiness Metadata"
                excerpt: "Metadata checklists only. Binary file storage and OCR require external configured providers."
                freshness: "LOCAL"
            }

            RowLayout {
                Layout.fillWidth: true
                spacing: 8
                CivicTextField { id: docField; Layout.fillWidth: true; placeholderText: "Add document name…" }
                CivicButton {
                    variant: "accent"
                    text: "Add"
                    enabled: civicBridge.backendOnline && docField.text.trim().length > 0
                    onClicked: { civicBridge.createDocumentAsync(docField.text.trim(), "Required"); docField.text = "" }
                }
            }

            CivicEmptyState {
                visible: civicBridge.documents.length === 0
                title: "No documents tracked yet"
                message: "Add required or optional citizen document metadata above."
            }

            Repeater {
                model: civicBridge.documents
                delegate: GlassSurface {
                    Layout.fillWidth: true
                    implicitHeight: 58
                    RowLayout {
                        anchors.fill: parent
                        anchors.leftMargin: 14
                        anchors.rightMargin: 14
                        spacing: 8
                        Text {
                            text: modelData.title || ""
                            color: CivicTheme.textPrimary
                            font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                            font.weight: Font.DemiBold
                            Layout.fillWidth: true
                            elide: Text.ElideRight
                        }
                        StatusChip {
                            text: modelData.status || "Added"
                            tone: modelData.status === "Missing" ? CivicTheme.danger
                                : modelData.status === "Required" ? CivicTheme.warning
                                : CivicTheme.success
                        }
                    }
                }
            }
        }

        // REMINDERS SECTION
        ColumnLayout {
            visible: root.sectionTab === 1
            Layout.fillWidth: true
            spacing: 10

            RowLayout {
                Layout.fillWidth: true
                spacing: 8
                CivicTextField { id: remField; Layout.fillWidth: true; placeholderText: "New reminder title…" }
                CivicButton {
                    variant: "accent"
                    text: "Save"
                    enabled: civicBridge.backendOnline && remField.text.trim().length > 0
                    onClicked: { civicBridge.createReminderAsync(remField.text.trim(), "2027-01-10T09:00"); remField.text = "" }
                }
            }

            CivicEmptyState {
                visible: civicBridge.reminders.length === 0
                title: "No reminders yet"
                message: "Create an in-app reminder for bills, tasks, or appointments."
            }

            Repeater {
                model: civicBridge.reminders
                delegate: GlassSurface {
                    Layout.fillWidth: true
                    implicitHeight: 64
                    RowLayout {
                        anchors.fill: parent
                        anchors.leftMargin: 14
                        anchors.rightMargin: 12
                        spacing: 8
                        ColumnLayout {
                            Layout.fillWidth: true
                            spacing: 2
                            Text {
                                text: modelData.title || ""
                                color: CivicTheme.textPrimary
                                font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                                font.weight: Font.DemiBold
                                elide: Text.ElideRight
                                Layout.fillWidth: true
                            }
                            Text {
                                text: (modelData.status || "") + (modelData.due_at ? (" • " + modelData.due_at) : "")
                                color: CivicTheme.textSecondary
                                font.pixelSize: Math.round(11 * CivicTheme.fontScale)
                            }
                        }
                        CivicButton {
                            compact: true
                            variant: "primary"
                            visible: modelData.status === "pending"
                            text: "Done ✓"
                            onClicked: civicBridge.completeReminderAsync(modelData.id)
                        }
                        StatusChip {
                            visible: modelData.status !== "pending"
                            text: modelData.status || "Done"
                            tone: CivicTheme.success
                        }
                    }
                }
            }
        }

        // ALERTS / CIVICPULSE SECTION
        ColumnLayout {
            visible: root.sectionTab === 2
            Layout.fillWidth: true
            spacing: 10

            GlassSurface {
                subtle: true
                Layout.fillWidth: true
                implicitHeight: alertNote.implicitHeight + 24
                Text {
                    id: alertNote
                    anchors.fill: parent
                    anchors.margins: 12
                    wrapMode: Text.WordWrap
                    color: CivicTheme.textSecondary
                    font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                    text: "Persistent in-app notifications only. Operating-system push delivery is not claimed without configured push credentials."
                }
            }

            CivicButton {
                Layout.fillWidth: true
                variant: "primary"
                visible: civicBridge.unreadCount > 0
                text: "Mark " + civicBridge.unreadCount + " Notifications Read"
                onClicked: civicBridge.markAllNotificationsReadAsync()
            }

            CivicEmptyState {
                visible: civicBridge.notifications.length === 0
                title: "Inbox is empty"
                message: "Updates from saved journeys and reminders will appear here."
            }

            Repeater {
                model: civicBridge.notifications
                delegate: GlassSurface {
                    Layout.fillWidth: true
                    implicitHeight: nc.implicitHeight + 24
                    ColumnLayout {
                        id: nc
                        anchors.fill: parent
                        anchors.margins: 12
                        spacing: 4
                        RowLayout {
                            Layout.fillWidth: true
                            Text {
                                text: modelData.title || "Notification"
                                color: CivicTheme.textPrimary
                                font.weight: Font.Bold
                                font.pixelSize: Math.round(13 * CivicTheme.fontScale)
                                Layout.fillWidth: true
                                elide: Text.ElideRight
                            }
                            StatusChip {
                                text: modelData.is_read ? "Read" : "Unread"
                                tone: modelData.is_read ? CivicTheme.textMuted : CivicTheme.teal
                            }
                        }
                        Text {
                            visible: (modelData.body || "") !== ""
                            text: modelData.body || ""
                            color: CivicTheme.textSecondary
                            font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                            wrapMode: Text.WordWrap
                            Layout.fillWidth: true
                        }
                    }
                }
            }
        }
        Item { height: 18 }
    }
}
