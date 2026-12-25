import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import CivicSense

ScrollView {
    id: root
    signal closeRequested()
    property string stateText: "No Reliable Phrase Detected (Simulation Idle)"

    ColumnLayout {
        width: parent.width - 32
        x: 16
        spacing: 12

        RowLayout {
            Button { text: "← Back"; onClicked: root.closeRequested() }
            Text { text: "EEG Research Demo"; color: CivicTheme.textPrimary; font.weight: Font.Bold; font.pixelSize: 17 }
        }
        StatusChip { text: "SIMULATION ONLY • NOT CLINICAL"; tone: CivicTheme.warning }
        Text {
            Layout.fillWidth: true
            wrapMode: Text.WordWrap
            color: CivicTheme.textSecondary
            text: "Closed-vocabulary non-invasive research demonstration only. No arbitrary thought decoding."
        }
        Text {
            Layout.fillWidth: true
            wrapMode: Text.WordWrap
            color: CivicTheme.textPrimary
            text: root.stateText
        }
        Button {
            Layout.fillWidth: true
            Layout.minimumHeight: CivicTheme.minTouchHeight
            text: "Simulate Low Confidence Signal"
            onClicked: root.stateText = "No Reliable Phrase Detected — speech suppressed."
        }
    }
}
