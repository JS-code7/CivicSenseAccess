import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    id: root
    signal closeRequested()
    property var lastResult: null
    property bool waiting: false

    clip: true
    contentWidth: availableWidth

    Connections {
        target: civicBridge
        function onAiResponseReady(response) {
            root.waiting = false
            root.lastResult = response
        }
    }

    ColumnLayout {
        width: root.availableWidth - 28
        x: 14
        spacing: CivicTheme.spacingMd

        Item { height: 4 }
        CivicHeader {
            showBack: true
            eyebrow: "BhashaBridge"
            title: "Ask CivicSense"
            badgeText: civicBridge.backendOnline ? "API Ready" : "Offline Demo"
            badgeTone: civicBridge.backendOnline ? CivicTheme.teal : CivicTheme.warning
            onBackClicked: root.closeRequested()
        }

        GlassSurface {
            Layout.fillWidth: true
            implicitHeight: inputCol.implicitHeight + 28
            ColumnLayout {
                id: inputCol
                anchors.fill: parent
                anchors.margins: 14
                spacing: 10

                Text {
                    text: "Try a quick prompt (" + civicBridge.language.toUpperCase() + ")"
                    color: CivicTheme.textSecondary
                    font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                    font.weight: Font.Bold
                }

                Flow {
                    Layout.fillWidth: true
                    spacing: 6
                    Repeater {
                        model: [
                            "Income certificate steps",
                            "आवश्यक दस्तावेज सूची",
                            "આવકનો દાખલો માહિતી",
                            "Check peanut allergy"
                        ]
                        delegate: CivicButton {
                            compact: true
                            variant: "secondary"
                            text: modelData
                            onClicked: queryField.text = modelData
                        }
                    }
                }

                CivicTextField {
                    id: queryField
                    Layout.fillWidth: true
                    label: "Your message (editable transcript)"
                    placeholderText: "Type or edit your request in EN / हिन्दी / ગુજરાતી…"
                    onAccepted: {
                        if (queryField.text.trim().length > 0 && !root.waiting) {
                            root.waiting = true
                            civicBridge.askAssistantRemoteAsync(queryField.text)
                        }
                    }
                }

                CivicButton {
                    Layout.fillWidth: true
                    Layout.minimumHeight: CivicTheme.primaryTouchHeight
                    variant: "primary"
                    enabled: !root.waiting && queryField.text.trim().length > 0
                    text: root.waiting ? "Asking CivicSense…" : "Submit to Assistant  →"
                    onClicked: {
                        root.waiting = true
                        civicBridge.askAssistantRemoteAsync(queryField.text)
                    }
                }
            }
        }

        CivicLoadingState {
            visible: root.waiting
            message: "Checking EvidenceLock & preparing grounded response…"
        }

        CivicEmptyState {
            visible: root.lastResult === null && !root.waiting
            title: "Grounded, multilingual answers"
            message: "BhashaBridge detects English, Hindi, or Gujarati automatically and attaches EvidenceLock source cards when available."
        }

        Loader {
            Layout.fillWidth: true
            active: root.lastResult !== null
            sourceComponent: ColumnLayout {
                spacing: 10
                StatusChip {
                    visible: root.lastResult.offlineFallback === true
                    text: "Offline fallback used (Local C++ Orchestrator)"
                    tone: CivicTheme.warning
                }
                GlassSurface {
                    Layout.fillWidth: true
                    implicitHeight: respCol.implicitHeight + 28
                    ColumnLayout {
                        id: respCol
                        anchors.fill: parent
                        anchors.margins: 14
                        spacing: 8
                        StatusChip {
                            text: "CivicSense Assistant"
                            tone: CivicTheme.teal
                        }
                        Text {
                            Layout.fillWidth: true
                            wrapMode: Text.WordWrap
                            color: CivicTheme.textPrimary
                            font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                            lineHeight: 1.35
                            text: root.lastResult.summary || ""
                        }
                        Text {
                            visible: (root.lastResult.safetyNote || "") !== ""
                            Layout.fillWidth: true
                            wrapMode: Text.WordWrap
                            color: CivicTheme.textSecondary
                            font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                            text: "Safety note: " + (root.lastResult.safetyNote || "")
                        }
                    }
                }
                SourceEvidenceCard {
                    visible: (root.lastResult.sourceId || "") !== ""
                    Layout.fillWidth: true
                    sourceId: root.lastResult.sourceId || ""
                    title: root.lastResult.sourceTitle || ""
                    excerpt: root.lastResult.sourceExcerpt || ""
                    freshness: "DEMO_PACK"
                }
            }
        }
        Item { height: 18 }
    }
}
