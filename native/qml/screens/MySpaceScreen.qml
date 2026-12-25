import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import CivicSense

ScrollView {
    signal openAac()
    signal openEeg()

    ColumnLayout {
        width: parent.width - 32
        x: 16
        spacing: 12

        Text {
            text: "My Space & Accessibility"
            color: CivicTheme.textPrimary
            font.pixelSize: Math.round(18 * CivicTheme.fontScale)
            font.weight: Font.Bold
        }
        Switch {
            text: "Dark Mode"
            checked: civicBridge.darkMode
            onToggled: civicBridge.darkMode = checked
        }
        Switch {
            text: "Simple View / Easy Steps"
            checked: civicBridge.simpleView
            onToggled: civicBridge.simpleView = checked
        }
        Switch {
            text: "Reduced Motion"
            checked: civicBridge.reducedMotion
            onToggled: civicBridge.reducedMotion = checked
        }
        RowLayout {
            Layout.fillWidth: true
            Text { text: "Surface:"; color: CivicTheme.textPrimary }
            Button { text: "Glass"; onClicked: civicBridge.surfaceMode = "adaptive_glass" }
            Button { text: "Solid"; onClicked: civicBridge.surfaceMode = "solid" }
            Button { text: "High Contrast"; onClicked: civicBridge.surfaceMode = "high_contrast" }
        }
        Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "AAC Phrase Board"; onClicked: openAac() }
        Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "EEG Research Simulation"; onClicked: openEeg() }
    }
}
