import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import CivicSense

ScrollView {
    id: root
    signal closeRequested()
    signal themeApplied(string themeId)

    property string previewId: ThemeRoot.activeExperience

    ColumnLayout {
        width: parent.width - 32
        x: 16
        spacing: 14

        RowLayout {
            Button { text: "← Back"; onClicked: root.closeRequested() }
            Text {
                text: "Choose Your CivicSense Experience"
                font.pixelSize: 17
                font.weight: Font.Bold
                color: ThemeRoot.currentPalette.textPrimary
            }
        }

        Repeater {
            model: [
                { id: "kids_play", name: "Kids Play & Discover", desc: "Playful, colourful, educational & guardian-safe", accent: "#0284C7" },
                { id: "everyday_life", name: "Everyday Life", desc: "Clean, modern, practical & efficient daily app", accent: "#16345B" },
                { id: "wonderland", name: "Wonderland Experience", desc: "Peaceful, dignified, storybook-inspired & calm", accent: "#2E6F65" }
            ]
            delegate: Rectangle {
                Layout.fillWidth: true
                implicitHeight: cardCol.implicitHeight + 28
                radius: ThemeRoot.radiusCard
                color: ThemeRoot.currentPalette.surfacePrimary
                border.width: root.previewId === modelData.id ? 3 : 1
                border.color: root.previewId === modelData.id ? modelData.accent : ThemeRoot.currentPalette.border

                ColumnLayout {
                    id: cardCol
                    anchors.fill: parent
                    anchors.margins: 14
                    spacing: 8
                    Text { text: modelData.name; font.weight: Font.Bold; font.pixelSize: 16; color: ThemeRoot.currentPalette.textPrimary }
                    Text { Layout.fillWidth: true; wrapMode: Text.WordWrap; text: modelData.desc; color: ThemeRoot.currentPalette.textSecondary }
                    RowLayout {
                        Button { text: "Preview"; onClicked: root.previewId = modelData.id }
                        Button {
                            text: ThemeRoot.activeExperience === modelData.id ? "Active ✓" : "Apply Theme"
                            onClicked: {
                                ThemeRoot.activeExperience = modelData.id
                                root.themeApplied(modelData.id)
                            }
                        }
                    }
                }
            }
        }

        Button {
            Layout.fillWidth: true
            Layout.minimumHeight: 48
            text: "Restore Default (Everyday Life)"
            onClicked: {
                ThemeRoot.activeExperience = "everyday_life"
                ThemeRoot.surfaceMode = "adaptive_glass"
                ThemeRoot.darkMode = false
                root.previewId = "everyday_life"
                root.themeApplied("everyday_life")
            }
        }
    }
}
