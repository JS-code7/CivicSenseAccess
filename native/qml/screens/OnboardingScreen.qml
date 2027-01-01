import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

/*
  Native 3-slide swipeable onboarding carousel introducing CivicSense Access.
*/
Rectangle {
    id: root
    signal finished()
    property string backendStatus: "Checking backend…"
    color: CivicTheme.background

    readonly property var slides: [
        {
            eyebrow: "SIX INTELLIGENT ENGINES",
            title: "Technology that adapts to people.",
            desc: "BhashaBridge, Need2Path, EvidenceLock, DocSense, AccessCore, and CivicPulse unified in one calm citizen app.",
            tone: "#0D8C80"
        },
        {
            eyebrow: "THREE VISUAL WORLDS",
            title: "Switch experiences anytime.",
            desc: "Choose Everyday Life, Kids Play & Discover, or Wonderland — same privacy, same data, instant transition.",
            tone: "#2B8FD7"
        },
        {
            eyebrow: "PRIVATE & HONEST",
            title: "Always grounded. Always in your control.",
            desc: "Argon2id authentication, server-side profile isolation, clear demo labels, and user-initiated Emergency 112.",
            tone: "#B45309"
        }
    ]

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 20
        spacing: 16

        RowLayout {
            Layout.fillWidth: true
            Rectangle {
                width: 34; height: 34; radius: 11; color: CivicTheme.yellow
                Text { anchors.centerIn: parent; text: "✓"; color: CivicTheme.navy; font.bold: true; font.pixelSize: 18 }
            }
            Text {
                text: "CivicSense Access"
                color: CivicTheme.textPrimary
                font.pixelSize: Math.round(16 * CivicTheme.fontScale)
                font.weight: Font.Bold
            }
            Item { Layout.fillWidth: true }
            CivicButton {
                compact: true
                variant: "ghost"
                text: "Skip"
                onClicked: root.finished()
            }
        }

        SwipeView {
            id: pager
            Layout.fillWidth: true
            Layout.fillHeight: true
            clip: true

            Repeater {
                model: root.slides
                delegate: Item {
                    ColumnLayout {
                        anchors.centerIn: parent
                        width: Math.min(parent.width - 8, 420)
                        spacing: 16

                        GlassSurface {
                            Layout.fillWidth: true
                            Layout.preferredHeight: 208
                            Image {
                                anchors.fill: parent
                                source: "../assets/civic-community-illustration.png"
                                fillMode: Image.PreserveAspectCrop
                                asynchronous: true
                                mipmap: true
                            }
                        }

                        StatusChip {
                            Layout.alignment: Qt.AlignHCenter
                            text: modelData.eyebrow
                            tone: modelData.tone
                        }

                        Text {
                            Layout.fillWidth: true
                            text: modelData.title
                            color: CivicTheme.textPrimary
                            font.pixelSize: Math.round(25 * CivicTheme.fontScale)
                            font.weight: Font.Bold
                            horizontalAlignment: Text.AlignHCenter
                            wrapMode: Text.WordWrap
                        }

                        Text {
                            Layout.fillWidth: true
                            text: modelData.desc
                            color: CivicTheme.textSecondary
                            font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                            horizontalAlignment: Text.AlignHCenter
                            wrapMode: Text.WordWrap
                            lineHeight: 1.35
                        }
                    }
                }
            }
        }

        StatusChip {
            Layout.alignment: Qt.AlignHCenter
            text: root.backendStatus
            tone: root.backendStatus.indexOf("Connected") === 0 ? CivicTheme.success : CivicTheme.warning
        }

        PageIndicator {
            Layout.alignment: Qt.AlignHCenter
            count: pager.count
            currentIndex: pager.currentIndex
            delegate: Rectangle {
                implicitWidth: index === pager.currentIndex ? 22 : 8
                implicitHeight: 8
                radius: 4
                color: index === pager.currentIndex ? CivicTheme.primary : CivicTheme.borderStrong
                Behavior on implicitWidth { NumberAnimation { duration: CivicTheme.animMs } }
            }
        }

        CivicButton {
            Layout.fillWidth: true
            Layout.minimumHeight: CivicTheme.primaryTouchHeight
            variant: "yellow"
            text: pager.currentIndex < pager.count - 1 ? "Next  →" : "Get Started  →"
            onClicked: {
                if (pager.currentIndex < pager.count - 1) pager.incrementCurrentIndex()
                else root.finished()
            }
        }
    }
}
