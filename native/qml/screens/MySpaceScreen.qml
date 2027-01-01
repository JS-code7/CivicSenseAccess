import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    id: root
    signal openAac()
    signal openEeg()
    signal openThemes()

    clip: true
    contentWidth: availableWidth

    ColumnLayout {
        width: root.availableWidth - 28
        x: 14
        spacing: CivicTheme.spacingMd

        Item { height: 4 }
        CivicHeader {
            eyebrow: "AccessCore"
            title: "My Space & Settings"
            badgeText: civicBridge.authenticated ? "Signed in" : "Guest Demo"
            badgeTone: civicBridge.authenticated ? CivicTheme.success : CivicTheme.warning
        }

        // Identity Card
        GlassSurface {
            Layout.fillWidth: true
            implicitHeight: idRow.implicitHeight + 28
            RowLayout {
                id: idRow
                anchors.fill: parent
                anchors.margins: 14
                spacing: 12
                Rectangle {
                    width: 44; height: 44; radius: 14; color: CivicTheme.primary
                    Text {
                        anchors.centerIn: parent
                        text: civicBridge.authenticated && civicBridge.userDisplayName.length > 0
                              ? civicBridge.userDisplayName.substring(0, 1).toUpperCase()
                              : "G"
                        color: CivicTheme.primaryFg
                        font.pixelSize: 18; font.bold: true
                    }
                }
                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 2
                    Text {
                        text: civicBridge.authenticated ? civicBridge.userDisplayName : "Guest Preview"
                        color: CivicTheme.textPrimary
                        font.pixelSize: Math.round(15 * CivicTheme.fontScale)
                        font.bold: true
                    }
                    Text {
                        text: civicBridge.authenticated ? civicBridge.userEmail : "Isolated demo workspace"
                        color: CivicTheme.textSecondary
                        font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                        elide: Text.ElideRight
                        Layout.fillWidth: true
                    }
                }
            }
        }

        // Experience & Accessibility Card
        GlassSurface {
            Layout.fillWidth: true
            implicitHeight: prefCol.implicitHeight + 30
            ColumnLayout {
                id: prefCol
                anchors.fill: parent
                anchors.margins: 15
                spacing: 10

                CivicSectionHeader {
                    eyebrow: "Personalization"
                    title: "Experience & Accessibility"
                }

                CivicButton {
                    Layout.fillWidth: true
                    variant: "yellow"
                    text: "Choose Experience World (" + civicBridge.experienceTheme + ")  →"
                    onClicked: root.openThemes()
                }

                Switch {
                    Layout.fillWidth: true
                    text: "Dark Mode"
                    checked: civicBridge.darkMode
                    onToggled: civicBridge.darkMode = checked
                    contentItem: Text {
                        text: parent.text; color: CivicTheme.textPrimary
                        font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                        font.weight: Font.DemiBold
                        verticalAlignment: Text.AlignVCenter
                    }
                }
                Switch {
                    Layout.fillWidth: true
                    text: "Simple View / Easy Steps"
                    checked: civicBridge.simpleView
                    onToggled: civicBridge.simpleView = checked
                    contentItem: Text {
                        text: parent.text; color: CivicTheme.textPrimary
                        font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                        font.weight: Font.DemiBold
                        verticalAlignment: Text.AlignVCenter
                    }
                }
                Switch {
                    Layout.fillWidth: true
                    text: "Reduced Motion"
                    checked: civicBridge.reducedMotion
                    onToggled: civicBridge.reducedMotion = checked
                    contentItem: Text {
                        text: parent.text; color: CivicTheme.textPrimary
                        font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                        font.weight: Font.DemiBold
                        verticalAlignment: Text.AlignVCenter
                    }
                }

                RowLayout {
                    Layout.fillWidth: true
                    Text {
                        text: "Text Size: " + Math.round(civicBridge.fontScale * 100) + "%"
                        color: CivicTheme.textPrimary
                        font.pixelSize: Math.round(13 * CivicTheme.fontScale)
                        font.weight: Font.DemiBold
                    }
                    Slider {
                        Layout.fillWidth: true
                        from: 0.9; to: 1.6; stepSize: 0.05
                        value: civicBridge.fontScale
                        onMoved: civicBridge.fontScale = value
                    }
                }

                Text {
                    text: "Surface Style"
                    color: CivicTheme.textSecondary
                    font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                    font.weight: Font.Bold
                }
                RowLayout {
                    Layout.fillWidth: true
                    spacing: 6
                    CivicButton { Layout.fillWidth: true; compact: true; variant: civicBridge.surfaceMode === "adaptive_glass" ? "primary" : "secondary"; text: "Glass"; onClicked: civicBridge.surfaceMode = "adaptive_glass" }
                    CivicButton { Layout.fillWidth: true; compact: true; variant: civicBridge.surfaceMode === "solid" ? "primary" : "secondary"; text: "Solid"; onClicked: civicBridge.surfaceMode = "solid" }
                    CivicButton { Layout.fillWidth: true; compact: true; variant: civicBridge.surfaceMode === "high_contrast" ? "primary" : "secondary"; text: "Contrast"; onClicked: civicBridge.surfaceMode = "high_contrast" }
                }
            }
        }

        // Backend Connection Card
        GlassSurface {
            Layout.fillWidth: true
            implicitHeight: netCol.implicitHeight + 30
            ColumnLayout {
                id: netCol
                anchors.fill: parent
                anchors.margins: 15
                spacing: 10
                CivicSectionHeader {
                    eyebrow: "Server Connection"
                    title: "HTTPS Backend Endpoint"
                }
                CivicTextField {
                    id: apiField
                    Layout.fillWidth: true
                    text: civicBridge.apiBaseUrl
                    placeholderText: "https://civicsense-access.vercel.app"
                }
                CivicButton {
                    Layout.fillWidth: true
                    variant: "primary"
                    text: "Save URL & Test Connection"
                    onClicked: { civicBridge.apiBaseUrl = apiField.text; civicBridge.checkBackendHealthAsync() }
                }
            }
        }

        // Specialized Modules
        CivicSectionHeader {
            eyebrow: "Tools"
            title: "Inclusive & Research Modules"
        }
        CivicButton { Layout.fillWidth: true; variant: "secondary"; text: "AAC Phrase Board"; onClicked: root.openAac() }
        CivicButton { Layout.fillWidth: true; variant: "secondary"; text: "EEG Research Demo (Simulation Only)"; onClicked: root.openEeg() }
        Item { height: 18 }
    }
}
