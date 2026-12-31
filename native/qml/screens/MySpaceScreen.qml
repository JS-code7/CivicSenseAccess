import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    signal openAac()
    signal openEeg()
    signal openThemes()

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
        StatusChip {
            text: civicBridge.authenticated ? ("Signed in: " + civicBridge.userEmail) : "Guest Preview (Demo)"
            tone: civicBridge.authenticated ? CivicTheme.success : CivicTheme.warning
        }
        Button {
            Layout.fillWidth: true
            Layout.minimumHeight: CivicTheme.minTouchHeight
            text: "Choose Experience Theme (" + civicBridge.experienceTheme + ")"
            onClicked: openThemes()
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
            Text { text: "Text Size: " + Math.round(civicBridge.fontScale * 100) + "%"; color: CivicTheme.textPrimary }
            Slider {
                Layout.fillWidth: true
                from: 0.9; to: 1.6; stepSize: 0.05
                value: civicBridge.fontScale
                onMoved: civicBridge.fontScale = value
            }
        }
        RowLayout {
            Layout.fillWidth: true
            Text { text: "Surface:"; color: CivicTheme.textPrimary }
            Button { text: "Glass"; onClicked: civicBridge.surfaceMode = "adaptive_glass" }
            Button { text: "Solid"; onClicked: civicBridge.surfaceMode = "solid" }
            Button { text: "Contrast"; onClicked: civicBridge.surfaceMode = "high_contrast" }
        }
        Text { text: "Backend API Endpoint"; color: CivicTheme.textPrimary; font.bold: true; font.pixelSize: 13 }
        TextField {
            id: apiField
            Layout.fillWidth: true
            text: civicBridge.apiBaseUrl
            placeholderText: "https://your-civicsense-app.vercel.app"
        }
        Button {
            Layout.fillWidth: true
            text: "Save URL & Test Connection"
            onClicked: { civicBridge.apiBaseUrl = apiField.text; civicBridge.checkBackendHealthAsync() }
        }
        Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "AAC Phrase Board"; onClicked: openAac() }
        Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "EEG Research Simulation"; onClicked: openEeg() }
        Item { height: 12 }
    }
}
