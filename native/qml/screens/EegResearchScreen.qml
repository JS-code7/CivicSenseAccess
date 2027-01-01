import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    id: root
    signal closeRequested()
    property string stateText: "No Reliable Phrase Detected (Simulation Idle)"
    property real phase: 0.0

    clip: true
    contentWidth: availableWidth

    Timer {
        interval: 60
        running: root.visible && !CivicTheme.reducedMotion && CivicTheme.cinematicMode !== "off"
        repeat: true
        onTriggered: {
            root.phase += 0.16
            waveCanvas.requestPaint()
        }
    }

    ColumnLayout {
        width: root.availableWidth - 28
        x: 14
        spacing: CivicTheme.spacingMd

        Item { height: 4 }
        CivicHeader {
            showBack: true
            eyebrow: "Research Sandbox"
            title: "EEG Research Demo"
            badgeText: "SIMULATION"
            badgeTone: CivicTheme.warning
            onBackClicked: root.closeRequested()
        }

        GlassSurface {
            subtle: true
            Layout.fillWidth: true
            implicitHeight: scopeNote.implicitHeight + 22
            Text {
                id: scopeNote
                anchors.fill: parent
                anchors.margins: 11
                wrapMode: Text.WordWrap
                color: CivicTheme.textSecondary
                font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                text: "SIMULATION ONLY • NOT CLINICAL. Closed-vocabulary non-invasive research demonstration. No real EEG hardware is connected and no arbitrary thought decoding exists."
            }
        }

        // Scientific Dark Waveform Oscilloscope (Clearly labelled simulated signal)
        Rectangle {
            Layout.fillWidth: true
            height: 156
            radius: CivicTheme.radiusCard
            color: "#06101B"
            border.width: 1
            border.color: Qt.rgba(0.18, 0.83, 0.75, 0.35)
            clip: true

            Canvas {
                id: waveCanvas
                anchors.fill: parent
                anchors.margins: 10
                onPaint: {
                    var ctx = getContext("2d")
                    ctx.clearRect(0, 0, width, height)
                    // Subtle grid
                    ctx.strokeStyle = "rgba(45,212,191,0.12)"
                    ctx.lineWidth = 1
                    for (var gy = height / 4; gy < height; gy += height / 4) {
                        ctx.beginPath(); ctx.moveTo(0, gy); ctx.lineTo(width, gy); ctx.stroke()
                    }
                    // Synthetic wave
                    ctx.strokeStyle = "#2DD4BF"
                    ctx.lineWidth = 2.2
                    ctx.beginPath()
                    for (var x = 0; x <= width; x += 4) {
                        var y = height / 2
                              + Math.sin(x * 0.045 + root.phase) * 22
                              + Math.sin(x * 0.11 - root.phase * 1.4) * 9
                        if (x === 0) ctx.moveTo(x, y)
                        else ctx.lineTo(x, y)
                    }
                    ctx.stroke()
                }
            }

            StatusChip {
                anchors.top: parent.top
                anchors.left: parent.left
                anchors.margins: 10
                solid: true
                text: "SYNTHETIC WAVEFORM"
                tone: "#0D8C80"
            }
        }

        GlassSurface {
            Layout.fillWidth: true
            implicitHeight: stateLbl.implicitHeight + 28
            Text {
                id: stateLbl
                anchors.fill: parent
                anchors.margins: 14
                wrapMode: Text.WordWrap
                color: CivicTheme.textPrimary
                font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                font.weight: Font.DemiBold
                text: root.stateText
            }
        }

        CivicButton {
            Layout.fillWidth: true
            variant: "primary"
            text: "Simulate Low Confidence Signal"
            onClicked: root.stateText = "No Reliable Phrase Detected — speech output suppressed."
        }
        CivicButton {
            Layout.fillWidth: true
            variant: "secondary"
            text: "Reset Simulation"
            onClicked: root.stateText = "No Reliable Phrase Detected (Simulation Idle)"
        }
        Item { height: 18 }
    }
}
