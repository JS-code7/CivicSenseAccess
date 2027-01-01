import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    id: root
    property var activeJourney: null
    property int wizardStep: 0

    clip: true
    contentWidth: availableWidth

    ColumnLayout {
        width: root.availableWidth - 28
        x: 14
        spacing: CivicTheme.spacingMd

        Item { height: 4 }
        CivicHeader {
            eyebrow: "Need2Path"
            title: "Government Services"
            badgeText: "DEMO PACK"
            badgeTone: CivicTheme.warning
        }

        SourceEvidenceCard {
            Layout.fillWidth: true
            sourceId: "DEMO-GOV-001"
            title: "Income Certificate Preparation (DEMO)"
            excerpt: "Potential-match preparation guide only — never official eligibility, legal advice, or government portal submission."
            freshness: "DEMO_PACK"
        }

        CivicButton {
            Layout.fillWidth: true
            Layout.minimumHeight: CivicTheme.primaryTouchHeight
            variant: "yellow"
            enabled: civicBridge.backendOnline
            text: civicBridge.backendOnline ? "Start Income Certificate Journey  →" : "Connect Backend to Save Journeys"
            onClicked: civicBridge.createJourneyAsync("government", "svc-income-cert", "Income Certificate Preparation (DEMO)")
        }

        CivicSectionHeader {
            eyebrow: "Progress Tracker"
            title: "Saved Journeys"
            countText: String(civicBridge.journeys.length)
        }

        CivicEmptyState {
            visible: civicBridge.journeys.length === 0
            title: "No saved journeys yet"
            message: civicBridge.backendOnline ? "Start a guided preparation checklist above to track all 3 steps." : "Connect to the backend in My Space to persist journeys."
        }

        Repeater {
            model: civicBridge.journeys
            delegate: GlassSurface {
                Layout.fillWidth: true
                implicitHeight: jc.implicitHeight + 28
                ColumnLayout {
                    id: jc
                    anchors.fill: parent
                    anchors.margins: 14
                    spacing: 8
                    RowLayout {
                        Layout.fillWidth: true
                        Text {
                            text: modelData.title || ""
                            color: CivicTheme.textPrimary
                            font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                            font.bold: true
                            wrapMode: Text.WordWrap
                            Layout.fillWidth: true
                        }
                        StatusChip {
                            text: modelData.status === "completed" ? "Done" : ("Step " + Math.min(3, (modelData.current_step || 0) + 1) + "/3")
                            tone: modelData.status === "completed" ? CivicTheme.success : CivicTheme.teal
                        }
                    }
                    CivicProgressIndicator {
                        Layout.fillWidth: true
                        from: 0
                        to: 3
                        value: modelData.status === "completed" ? 3 : Math.min(3, modelData.current_step || 0)
                        fillColor: modelData.status === "completed" ? CivicTheme.success : CivicTheme.teal
                    }
                    CivicButton {
                        Layout.fillWidth: true
                        variant: modelData.status === "completed" ? "secondary" : "primary"
                        enabled: civicBridge.backendOnline && modelData.status !== "completed"
                        text: modelData.status === "completed" ? "Completed ✓" : "Open 3-Step Guided Wizard"
                        onClicked: {
                            root.activeJourney = modelData
                            root.wizardStep = Math.min(2, modelData.current_step || 0)
                            var steps = modelData.steps || []
                            ansField.text = (steps[root.wizardStep] && steps[root.wizardStep].answer_text) ? steps[root.wizardStep].answer_text : ""
                            confirmChk.checked = false
                            wizardDlg.open()
                        }
                    }
                }
            }
        }
        Item { height: 18 }
    }

    Dialog {
        id: wizardDlg
        anchors.centerIn: parent
        width: Math.min(parent.width - 24, 370)
        modal: true
        padding: 18
        background: Rectangle {
            radius: CivicTheme.radiusCard
            color: CivicTheme.surfaceElevated
            border.width: CivicTheme.cardBorderWidth
            border.color: CivicTheme.borderStrong
        }
        contentItem: ColumnLayout {
            spacing: 12
            CivicSectionHeader {
                eyebrow: "Guided Journey Wizard"
                title: "Step " + (root.wizardStep + 1) + " of 3"
                countText: root.wizardStep === 2 ? "Review" : "Draft"
            }

            // 3-Step Visual Pill Strip
            RowLayout {
                Layout.fillWidth: true
                spacing: 6
                Repeater {
                    model: ["1. Facts", "2. Details", "3. Confirm"]
                    delegate: Rectangle {
                        Layout.fillWidth: true
                        height: 30
                        radius: 10
                        color: index === root.wizardStep ? CivicTheme.accentSoft
                             : index < root.wizardStep ? Qt.rgba(CivicTheme.success.r, CivicTheme.success.g, CivicTheme.success.b, 0.14)
                             : CivicTheme.surfaceSecondary
                        border.width: 1
                        border.color: index === root.wizardStep ? CivicTheme.teal
                                    : index < root.wizardStep ? CivicTheme.success
                                    : CivicTheme.border
                        Text {
                            anchors.centerIn: parent
                            text: index < root.wizardStep ? (modelData + " ✓") : modelData
                            color: CivicTheme.textPrimary
                            font.pixelSize: 11
                            font.weight: Font.Bold
                        }
                    }
                }
            }

            Text {
                Layout.fillWidth: true
                wrapMode: Text.WordWrap
                color: CivicTheme.textPrimary
                font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                font.bold: true
                text: {
                    var steps = (root.activeJourney && root.activeJourney.steps) ? root.activeJourney.steps : []
                    if (steps[root.wizardStep] && steps[root.wizardStep].prompt) return steps[root.wizardStep].prompt
                    return root.wizardStep === 0 ? "Review requirements & facts" : root.wizardStep === 1 ? "Confirm applicant details" : "Verify documents & final review"
                }
            }
            TextArea {
                id: ansField
                Layout.fillWidth: true
                Layout.preferredHeight: 90
                color: CivicTheme.textPrimary
                placeholderTextColor: CivicTheme.textMuted
                placeholderText: "Enter step confirmation note (min 3 characters)…"
                background: Rectangle {
                    radius: CivicTheme.radiusControl
                    color: CivicTheme.surface
                    border.width: ansField.activeFocus ? 2 : 1.5
                    border.color: ansField.activeFocus ? CivicTheme.focusRing : CivicTheme.borderStrong
                }
            }
            CheckBox {
                id: confirmChk
                visible: root.wizardStep === 2
                text: "I reviewed all 3 steps & confirm completion"
                contentItem: Text {
                    text: parent.text
                    color: CivicTheme.textPrimary
                    font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                    leftPadding: parent.indicator.width + 6
                    verticalAlignment: Text.AlignVCenter
                    wrapMode: Text.WordWrap
                }
            }
            RowLayout {
                Layout.fillWidth: true
                spacing: 8
                CivicButton {
                    compact: true
                    variant: "secondary"
                    text: "← Back"
                    enabled: root.wizardStep > 0
                    onClicked: {
                        root.wizardStep--
                        var steps = (root.activeJourney && root.activeJourney.steps) ? root.activeJourney.steps : []
                        ansField.text = (steps[root.wizardStep] && steps[root.wizardStep].answer_text) ? steps[root.wizardStep].answer_text : ""
                    }
                }
                Item { Layout.fillWidth: true }
                CivicButton {
                    compact: true
                    variant: "ghost"
                    text: "Cancel"
                    onClicked: wizardDlg.close()
                }
                CivicButton {
                    compact: true
                    variant: root.wizardStep === 2 ? "yellow" : "primary"
                    text: root.wizardStep < 2 ? "Save & Next →" : "Confirm ✓"
                    enabled: ansField.text.trim().length >= 3 && (root.wizardStep < 2 || confirmChk.checked)
                    onClicked: {
                        if (!root.activeJourney) return
                        civicBridge.saveJourneyStepAsync(root.activeJourney.id, root.wizardStep, ansField.text.trim(), "completed")
                        if (root.wizardStep < 2) {
                            root.wizardStep++
                            ansField.text = ""
                        } else {
                            civicBridge.completeJourneyAsync(root.activeJourney.id)
                            wizardDlg.close()
                        }
                    }
                }
            }
        }
    }
}
