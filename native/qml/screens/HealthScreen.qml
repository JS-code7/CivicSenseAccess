import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    id: root
    signal openEmergency()
    signal openEeg()
    property string allergyVerdict: ""
    property string allergyDisclaimer: ""

    clip: true
    contentWidth: availableWidth

    ColumnLayout {
        width: root.availableWidth - 28
        x: 14
        spacing: CivicTheme.spacingMd

        Item { height: 4 }
        CivicHeader {
            eyebrow: "Care Coordination"
            title: "Health & Wellness"
            badgeText: "Non-diagnostic"
            badgeTone: CivicTheme.warning
        }

        GlassSurface {
            subtle: true
            Layout.fillWidth: true
            implicitHeight: discText.implicitHeight + 24
            Text {
                id: discText
                anchors.fill: parent
                anchors.margins: 12
                wrapMode: Text.WordWrap
                color: CivicTheme.textSecondary
                font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                text: "CivicSense supports user-entered reminders and label text checks only. It never diagnoses conditions, alters medication doses, or claims Health Connect / Apple Health integration."
            }
        }

        GlassSurface {
            Layout.fillWidth: true
            implicitHeight: allergyCol.implicitHeight + 32
            ColumnLayout {
                id: allergyCol
                anchors.fill: parent
                anchors.margins: 16
                spacing: 10

                CivicSectionHeader {
                    eyebrow: "Text-Match Preflight"
                    title: "Allergy Ingredient Check"
                }
                CivicTextField {
                    id: ingField
                    Layout.fillWidth: true
                    label: "Package ingredients"
                    placeholderText: "Paste package ingredients list…"
                }
                CivicTextField {
                    id: algField
                    Layout.fillWidth: true
                    label: "Known allergens (comma-separated)"
                    text: "peanut, milk"
                }
                CivicButton {
                    Layout.fillWidth: true
                    variant: "accent"
                    text: "Check Label Text"
                    onClicked: {
                        var res = civicBridge.checkAllergy(ingField.text, algField.text)
                        root.allergyVerdict = res.verdict || ""
                        root.allergyDisclaimer = res.disclaimer || ""
                    }
                }
                GlassSurface {
                    visible: root.allergyVerdict !== ""
                    subtle: true
                    Layout.fillWidth: true
                    implicitHeight: verdictCol.implicitHeight + 24
                    ColumnLayout {
                        id: verdictCol
                        anchors.fill: parent
                        anchors.margins: 12
                        spacing: 5
                        StatusChip {
                            text: root.allergyVerdict
                            tone: root.allergyVerdict.indexOf("found") >= 0 ? CivicTheme.danger
                                : root.allergyVerdict.indexOf("May") >= 0 ? CivicTheme.warning
                                : CivicTheme.info
                        }
                        Text {
                            Layout.fillWidth: true
                            wrapMode: Text.WordWrap
                            color: CivicTheme.textSecondary
                            font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                            text: root.allergyDisclaimer
                        }
                    }
                }
            }
        }

        CivicSectionHeader {
            eyebrow: "Safety & Research"
            title: "Additional tools"
        }

        CivicButton {
            Layout.fillWidth: true
            Layout.minimumHeight: CivicTheme.primaryTouchHeight
            variant: "danger"
            text: "Emergency Plan (tel:112)"
            onClicked: root.openEmergency()
        }
        CivicButton {
            Layout.fillWidth: true
            variant: "secondary"
            text: "EEG Research Demo (Simulation Only)"
            onClicked: root.openEeg()
        }
        Item { height: 18 }
    }
}
