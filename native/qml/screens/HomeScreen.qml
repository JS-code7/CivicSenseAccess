import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    id: root
    signal openAsk()
    signal navigateTab(int idx)
    signal openAac()
    signal openThemes()
    signal openEmergency()

    clip: true
    contentWidth: availableWidth

    ColumnLayout {
        width: root.availableWidth - 28
        x: 14
        spacing: CivicTheme.spacingMd

        Item { height: 4 }

        // Editorial Gradient Hero Card
        Rectangle {
            Layout.fillWidth: true
            implicitHeight: heroCol.implicitHeight + 36
            radius: CivicTheme.radiusCard + 4
            clip: true
            gradient: Gradient {
                GradientStop { position: 0.0; color: CivicTheme.heroTop }
                GradientStop { position: 0.55; color: CivicTheme.heroMid }
                GradientStop { position: 1.0; color: CivicTheme.heroBottom }
            }
            ColumnLayout {
                id: heroCol
                anchors.fill: parent
                anchors.margins: 18
                spacing: 10
                StatusChip {
                    solid: true
                    text: civicBridge.backendOnline ? "Six engines • Synced" : "Six engines • Offline Demo"
                    tone: civicBridge.backendOnline ? CivicTheme.success : CivicTheme.warning
                }
                Text {
                    Layout.fillWidth: true
                    text: "How can CivicSense help today?"
                    wrapMode: Text.WordWrap
                    color: "#FFFFFF"
                    font.pixelSize: Math.round(22 * CivicTheme.fontScale)
                    font.weight: Font.Bold
                }
                Text {
                    Layout.fillWidth: true
                    text: "Multilingual guidance, service journeys, documents, health notes, and calm everyday reminders."
                    wrapMode: Text.WordWrap
                    color: Qt.rgba(1, 1, 1, 0.85)
                    font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                }
                CivicButton {
                    Layout.fillWidth: true
                    Layout.minimumHeight: CivicTheme.primaryTouchHeight
                    variant: "yellow"
                    text: "Ask CivicSense (BhashaBridge)  →"
                    onClicked: root.openAsk()
                }
            }
        }

        // Honest Server-Backed KPI Grid
        CivicSectionHeader {
            eyebrow: "Live Overview"
            title: "Your workspace summary"
        }

        GridLayout {
            Layout.fillWidth: true
            columns: 2
            rowSpacing: 10
            columnSpacing: 10

            Repeater {
                model: [
                    { val: civicBridge.backendOnline ? String(civicBridge.journeys.length) : "—", lbl: "Saved Journeys", tone: CivicTheme.teal, tab: 2 },
                    { val: civicBridge.backendOnline ? String(civicBridge.documents.length) : "—", lbl: "Documents", tone: CivicTheme.blue, tab: 3 },
                    { val: civicBridge.backendOnline ? String(civicBridge.reminders.length) : "—", lbl: "Reminders", tone: CivicTheme.primary, tab: 3 },
                    { val: civicBridge.backendOnline ? String(civicBridge.unreadCount) : "—", lbl: "Unread Alerts", tone: CivicTheme.warning, tab: 3 }
                ]
                delegate: GlassSurface {
                    Layout.fillWidth: true
                    implicitHeight: 82
                    ColumnLayout {
                        anchors.fill: parent
                        anchors.margins: 12
                        spacing: 2
                        RowLayout {
                            Layout.fillWidth: true
                            Text {
                                text: modelData.val
                                color: modelData.tone
                                font.pixelSize: Math.round(24 * CivicTheme.fontScale)
                                font.weight: Font.Bold
                            }
                            Item { Layout.fillWidth: true }
                            Rectangle { width: 8; height: 8; radius: 4; color: modelData.tone }
                        }
                        Text {
                            text: modelData.lbl
                            color: CivicTheme.textSecondary
                            font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                            font.weight: Font.DemiBold
                        }
                    }
                    MouseArea {
                        anchors.fill: parent
                        onClicked: root.navigateTab(modelData.tab)
                    }
                }
            }
        }

        // Engine Shortcuts
        CivicSectionHeader {
            eyebrow: "Modules"
            title: "Jump right in"
        }

        RowLayout {
            Layout.fillWidth: true
            spacing: 8
            CivicButton { Layout.fillWidth: true; variant: "primary"; text: "Health"; onClicked: root.navigateTab(1) }
            CivicButton { Layout.fillWidth: true; variant: "primary"; text: "Services"; onClicked: root.navigateTab(2) }
            CivicButton { Layout.fillWidth: true; variant: "primary"; text: "Daily"; onClicked: root.navigateTab(3) }
        }

        // Inclusive Tools
        GlassSurface {
            Layout.fillWidth: true
            implicitHeight: quickCol.implicitHeight + 30
            ColumnLayout {
                id: quickCol
                anchors.fill: parent
                anchors.margins: 15
                spacing: 8
                CivicSectionHeader {
                    eyebrow: "AccessCore"
                    title: "Quick inclusive actions"
                }
                CivicButton {
                    Layout.fillWidth: true
                    variant: "secondary"
                    text: civicBridge.backendOnline ? "Refresh Synced Data" : "Offline — Connect in My Space"
                    enabled: civicBridge.backendOnline
                    onClicked: civicBridge.syncAllAsync()
                }
                CivicButton { Layout.fillWidth: true; variant: "secondary"; text: "AAC Phrase Board"; onClicked: root.openAac() }
                CivicButton { Layout.fillWidth: true; variant: "secondary"; text: "Switch Experience Theme"; onClicked: root.openThemes() }
                CivicButton { Layout.fillWidth: true; variant: "danger"; text: "Emergency Plan (tel:112)"; onClicked: root.openEmergency() }
            }
        }
        Item { height: 18 }
    }
}
