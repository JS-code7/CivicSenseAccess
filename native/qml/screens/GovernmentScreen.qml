import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    id: root
    property var activeJourney: null
    property int wizardStep: 0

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
                implicitHeight: jc.implicitHeight + 24
                radius: CivicTheme.radiusCard
                color: CivicTheme.surface
                border.color: CivicTheme.border
                ColumnLayout {
                    id: jc
                    anchors.fill: parent
                    anchors.margins: 12
                    spacing: 8
                    Text { text: modelData.title || ""; color: CivicTheme.textPrimary; font.bold: true; wrapMode: Text.WordWrap; Layout.fillWidth: true }
                    Text { text: (modelData.sector || "") + " • " + (modelData.status || "") + " • Step " + (modelData.current_step || 0); color: CivicTheme.textSecondary; font.pixelSize: 12 }
                    Button {
                        Layout.fillWidth: true
                        Layout.minimumHeight: 44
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
        Item { height: 12 }
    }

    Dialog {
        id: wizardDlg
        anchors.centerIn: parent
        width: Math.min(parent.width - 28, 350)
        modal: true
        title: "Step " + (root.wizardStep + 1) + " of 3 — Guided Flow"
        ColumnLayout {
            width: parent.width
            spacing: 10
            ProgressBar {
                Layout.fillWidth: true
                from: 0; to: 3; value: root.wizardStep + 1
            }
            Text {
                Layout.fillWidth: true
                wrapMode: Text.WordWrap
                color: CivicTheme.textPrimary
                font.bold: true
                text: {
                    var steps = (root.activeJourney && root.activeJourney.steps) ? root.activeJourney.steps : []
                    if (steps[root.wizardStep] && steps[root.wizardStep].prompt) return steps[root.wizardStep].prompt
                    return root.wizardStep === 0 ? "Review requirements" : root.wizardStep === 1 ? "Confirm details" : "Verify documents & final review"
                }
            }
            TextArea {
                id: ansField
                Layout.fillWidth: true
                Layout.preferredHeight: 84
                placeholderText: "Enter step confirmation note (min 3 chars)…"
            }
            CheckBox {
                id: confirmChk
                visible: root.wizardStep === 2
                text: "I reviewed all 3 steps & confirm completion"
            }
            RowLayout {
                Layout.fillWidth: true
                Button {
                    text: "← Back"
                    enabled: root.wizardStep > 0
                    onClicked: {
                        root.wizardStep--
                        var steps = (root.activeJourney && root.activeJourney.steps) ? root.activeJourney.steps : []
                        ansField.text = (steps[root.wizardStep] && steps[root.wizardStep].answer_text) ? steps[root.wizardStep].answer_text : ""
                    }
                }
                Item { Layout.fillWidth: true }
                Button {
                    text: root.wizardStep < 2 ? "Save & Next →" : "Confirm & Complete"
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
