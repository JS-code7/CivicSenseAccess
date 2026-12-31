import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

/*
  Native 3-slide swipeable onboarding carousel introducing CivicSense Access.
  Matches the editorial web landing story without using a WebView.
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
            accent: "#0D8C80"
        },
        {
            eyebrow: "THREE VISUAL WORLDS",
            title: "Switch experiences anytime.",
            desc: "Choose Everyday Life, Kids Play & Discover, or Wonderland — same privacy, same data, instant transition.",
            accent: "#2B8FD7"
        },
        {
            eyebrow: "PRIVATE & HONEST",
            title: "Always grounded. Always under your control.",
            desc: "Argon2id authentication, server-side profile isolation, clear demo labels, and user-initiated Emergency 112.",
            accent: "#FFCF43"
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
                font.pixelSize: 16
                font.weight: Font.Bold
            }
            Item { Layout.fillWidth: true }
            Button {
                text: "Skip"
                flat: true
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
                        width: Math.min(parent.width - 12, 420)
                        spacing: 18

                        Image {
                            Layout.fillWidth: true
                            Layout.preferredHeight: 200
                            source: "../assets/civic-community-illustration.png"
                            fillMode: Image.PreserveAspectCrop
                            asynchronous: true
                            mipmap: true
                        }

                        Rectangle {
                            Layout.alignment: Qt.AlignHCenter
                            implicitWidth: eyLbl.implicitWidth + 22
                            implicitHeight: 28
                            radius: 14
                            color: CivicTheme.accentSoft
                            Text {
                                id: eyLbl
                                anchors.centerIn: parent
                                text: modelData.eyebrow
                                color: CivicTheme.teal
                                font.pixelSize: 11
                                font.weight: Font.Bold
                            }
                        }

                        Text {
                            Layout.fillWidth: true
                            text: modelData.title
                            color: CivicTheme.textPrimary
                            font.pixelSize: 27
                            font.weight: Font.Bold
                            horizontalAlignment: Text.AlignHCenter
                            wrapMode: Text.WordWrap
                        }

                        Text {
                            Layout.fillWidth: true
                            text: modelData.desc
                            color: CivicTheme.textSecondary
                            font.pixelSize: 14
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
        }

        Button {
            Layout.fillWidth: true
            Layout.minimumHeight: 54
            text: pager.currentIndex < pager.count - 1 ? "Next  →" : "Get Started  →"
            onClicked: {
                if (pager.currentIndex < pager.count - 1) pager.incrementCurrentIndex()
                else root.finished()
            }
            background: Rectangle {
                radius: 14
                color: CivicTheme.yellow
            }
            contentItem: Text {
                text: parent.text
                color: CivicTheme.navy
                font.bold: true
                font.pixelSize: 15
                horizontalAlignment: Text.AlignHCenter
                verticalAlignment: Text.AlignVCenter
            }
        }
    }
}
