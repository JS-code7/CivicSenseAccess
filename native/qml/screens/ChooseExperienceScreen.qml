import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    id: root
    signal closeRequested()
    signal themeApplied(string themeId)

    property string previewId: CivicTheme.experienceTheme

    ColumnLayout {
        width: parent.width - 32
        x: 16
        spacing: 14

        Item { height: 6 }
        RowLayout {
            Button { text: "← Back"; onClicked: root.closeRequested() }
            Text {
                text: "Experience Worlds"
                font.pixelSize: 18
                font.weight: Font.Bold
                color: CivicTheme.textPrimary
            }
        }

        Repeater {
            model: [
                { id: "kids_play", name: "Kids Play & Discover", desc: "Sunshine-bright, tactile controls & friendly warmth", bg: "#E0F2FE", bar: "#026AA2", hero: "#12A99A", dot: "#FFCF43" },
                { id: "everyday_life", name: "Everyday Life", desc: "Refined editorial workspace with navy/teal precision", bg: "#F5F4F0", bar: "#11243E", hero: "#0D8C80", dot: "#2B8FD7" },
                { id: "wonderland", name: "Wonderland Experience", desc: "Calm botanical sanctuary with generous breathing room", bg: "#F6F2E9", bar: "#1F4740", hero: "#6A5796", dot: "#7DB3A4" }
            ]
            delegate: Rectangle {
                Layout.fillWidth: true
                implicitHeight: cardCol.implicitHeight + 28
                radius: CivicTheme.radiusCard
                color: CivicTheme.surface
                border.width: root.previewId === modelData.id ? 3 : 1
                border.color: root.previewId === modelData.id ? modelData.hero : CivicTheme.border

                ColumnLayout {
                    id: cardCol
                    anchors.fill: parent
                    anchors.margins: 14
                    spacing: 10

                    // Mini real layout wireframe preview
                    Rectangle {
                        Layout.fillWidth: true
                        height: 76
                        radius: 12
                        color: modelData.bg
                        RowLayout {
                            anchors.fill: parent
                            anchors.margins: 8
                            spacing: 8
                            Rectangle { width: 22; Layout.fillHeight: true; radius: 6; color: modelData.bar }
                            ColumnLayout {
                                Layout.fillWidth: true; Layout.fillHeight: true; spacing: 6
                                Rectangle { Layout.fillWidth: true; height: 24; radius: 6; color: modelData.hero }
                                RowLayout {
                                    Layout.fillWidth: true; Layout.fillHeight: true; spacing: 6
                                    Rectangle { Layout.fillWidth: true; Layout.fillHeight: true; radius: 6; color: "#FFFFFF" }
                                    Rectangle { Layout.fillWidth: true; Layout.fillHeight: true; radius: 6; color: "#FFFFFF" }
                                }
                            }
                        }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        Text { text: modelData.name; font.weight: Font.Bold; font.pixelSize: 16; color: CivicTheme.textPrimary }
                        Item { Layout.fillWidth: true }
                        Rectangle { width: 12; height: 12; radius: 6; color: modelData.dot }
                    }
                    Text { Layout.fillWidth: true; wrapMode: Text.WordWrap; text: modelData.desc; color: CivicTheme.textSecondary; font.pixelSize: 13 }
                    Button {
                        Layout.fillWidth: true
                        Layout.minimumHeight: 46
                        text: CivicTheme.experienceTheme === modelData.id ? "Active Theme ✓" : "Apply Theme"
                        onClicked: {
                            root.previewId = modelData.id
                            root.themeApplied(modelData.id)
                        }
                    }
                }
            }
        }

        Text { text: "Cinematic Motion"; font.pixelSize: 16; font.weight: Font.Bold; color: CivicTheme.textPrimary }
        RowLayout {
            Layout.fillWidth: true
            Repeater {
                model: ["full", "balanced", "reduced", "off"]
                delegate: Button {
                    Layout.fillWidth: true
                    text: modelData
                    highlighted: CivicTheme.cinematicMode === modelData
                    onClicked: CivicTheme.cinematicMode = modelData
                }
            }
        }
        Item { height: 16 }
    }
}
