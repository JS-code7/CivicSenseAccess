import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ScrollView {
    id: root
    signal closeRequested()
    signal themeApplied(string themeId)

    property string previewId: CivicTheme.experienceTheme

    clip: true
    contentWidth: availableWidth

    ColumnLayout {
        width: root.availableWidth - 28
        x: 14
        spacing: CivicTheme.spacingMd

        Item { height: 4 }
        CivicHeader {
            showBack: true
            eyebrow: "Three Worlds"
            title: "Experience Themes"
            onBackClicked: root.closeRequested()
        }

        Text {
            Layout.fillWidth: true
            wrapMode: Text.WordWrap
            color: CivicTheme.textSecondary
            font.pixelSize: Math.round(12 * CivicTheme.fontScale)
            text: "Choose freely anytime — themes are never assigned by age. All data, backend sync, and privacy controls remain unchanged."
        }

        Repeater {
            model: [
                { id: "kids_play", name: "Kids Play & Discover", desc: "Warm honey & apricot studio with tactile cocoa rims (54dp+)", bg: "#FBF3E8", bar: "#6B432E", hero: "#C46B48", dot: "#F2BA63" },
                { id: "everyday_life", name: "Everyday Life", desc: "Authentic MynU ceramic: #F6F0E8 cream, #27231F ink & #D49B54 honey (48dp+)", bg: "#F6F0E8", bar: "#27231F", hero: "#6B432E", dot: "#D49B54" },
                { id: "wonderland", name: "Wonderland Experience", desc: "Sage & linen sanctuary with #FBF8F1 ivory & blush highlights (56dp+)", bg: "#FBF8F1", bar: "#3B4636", hero: "#89967C", dot: "#E6C9B8" }
            ]
            delegate: GlassSurface {
                Layout.fillWidth: true
                implicitHeight: cardCol.implicitHeight + 28
                border.width: root.previewId === modelData.id ? 2.5 : CivicTheme.cardBorderWidth
                border.color: root.previewId === modelData.id ? modelData.hero : CivicTheme.border

                ColumnLayout {
                    id: cardCol
                    anchors.fill: parent
                    anchors.margins: 14
                    spacing: 10

                    // Mini live layout wireframe preview
                    Rectangle {
                        Layout.fillWidth: true
                        height: 82
                        radius: 12
                        color: modelData.bg
                        border.width: 1
                        border.color: Qt.rgba(0, 0, 0, 0.08)
                        RowLayout {
                            anchors.fill: parent
                            anchors.margins: 8
                            spacing: 8
                            Rectangle { width: 24; Layout.fillHeight: true; radius: 6; color: modelData.bar }
                            ColumnLayout {
                                Layout.fillWidth: true; Layout.fillHeight: true; spacing: 6
                                Rectangle { Layout.fillWidth: true; height: 26; radius: 6; color: modelData.hero }
                                RowLayout {
                                    Layout.fillWidth: true; Layout.fillHeight: true; spacing: 6
                                    Rectangle { Layout.fillWidth: true; Layout.fillHeight: true; radius: 6; color: "#FFFFFF"; border.color: Qt.rgba(0,0,0,0.08) }
                                    Rectangle { Layout.fillWidth: true; Layout.fillHeight: true; radius: 6; color: "#FFFFFF"; border.color: Qt.rgba(0,0,0,0.08) }
                                }
                            }
                        }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        Text {
                            text: modelData.name
                            font.weight: Font.Bold
                            font.pixelSize: Math.round(15 * CivicTheme.fontScale)
                            color: CivicTheme.textPrimary
                        }
                        Item { Layout.fillWidth: true }
                        Rectangle { width: 12; height: 12; radius: 6; color: modelData.dot }
                    }
                    Text {
                        Layout.fillWidth: true
                        wrapMode: Text.WordWrap
                        text: modelData.desc
                        color: CivicTheme.textSecondary
                        font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                    }
                    CivicButton {
                        Layout.fillWidth: true
                        variant: CivicTheme.experienceTheme === modelData.id ? "accent" : "primary"
                        text: CivicTheme.experienceTheme === modelData.id ? "Active Theme ✓" : "Apply Theme"
                        onClicked: {
                            root.previewId = modelData.id
                            root.themeApplied(modelData.id)
                        }
                    }
                }
            }
        }

        GlassSurface {
            Layout.fillWidth: true
            implicitHeight: motCol.implicitHeight + 28
            ColumnLayout {
                id: motCol
                anchors.fill: parent
                anchors.margins: 14
                spacing: 8
                CivicSectionHeader {
                    eyebrow: "Motion Control"
                    title: "Cinematic Motion"
                }
                Text {
                    Layout.fillWidth: true
                    wrapMode: Text.WordWrap
                    color: CivicTheme.textSecondary
                    font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                    text: "Controls the diagonal page-burn transition. Emergency (112) always bypasses motion."
                }
                RowLayout {
                    Layout.fillWidth: true
                    spacing: 6
                    Repeater {
                        model: ["full", "balanced", "reduced", "off"]
                        delegate: CivicButton {
                            Layout.fillWidth: true
                            compact: true
                            variant: CivicTheme.cinematicMode === modelData ? "primary" : "secondary"
                            text: modelData
                            onClicked: CivicTheme.cinematicMode = modelData
                        }
                    }
                }
            }
        }
        Item { height: 18 }
    }
}
