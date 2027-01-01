import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

/*
  Cinematic native splash screen using unified CivicTheme tokens.
  Parent owns readiness checks and updates progress/statusMessage.
*/
Rectangle {
    id: root
    signal skipRequested()
    property real progress: 0.0
    property string statusMessage: "Preparing your CivicSense experience…"
    property bool canSkip: true

    gradient: Gradient {
        GradientStop { position: 0.0; color: "#27231F" }
        GradientStop { position: 0.54; color: "#4A3224" }
        GradientStop { position: 1.0; color: "#6B432E" }
    }

    Rectangle {
        width: 300; height: 300; radius: 150
        color: Qt.rgba(1.0, 0.81, 0.26, 0.16); x: -130; y: -145
    }
    Rectangle {
        width: 360; height: 360; radius: 180
        color: Qt.rgba(0.07, 0.66, 0.60, 0.18); anchors.right: parent.right; anchors.bottom: parent.bottom
        anchors.rightMargin: -170; anchors.bottomMargin: -190
    }

    ColumnLayout {
        anchors.centerIn: parent
        width: Math.min(parent.width - 44, 680)
        spacing: 20

        RowLayout {
            Layout.alignment: Qt.AlignHCenter
            spacing: 12
            Rectangle {
                width: 52; height: 52; radius: 17; color: CivicTheme.yellow
                Text { anchors.centerIn: parent; text: "✓"; color: CivicTheme.navy; font.pixelSize: 28; font.bold: true }
            }
            ColumnLayout {
                spacing: 0
                Text {
                    text: "CivicSense <font color='#FFCF43'>Access</font>"
                    textFormat: Text.RichText
                    color: "#FFFFFF"; font.pixelSize: 24; font.bold: true
                }
                Text {
                    text: "SIX ENGINES • THREE WORLDS"
                    color: Qt.rgba(0.9, 0.94, 0.98, 0.72)
                    font.pixelSize: 10; font.weight: Font.Bold; font.letterSpacing: 1.1
                }
            }
        }

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: Math.min(root.height * 0.30, 220)
            radius: 22
            clip: true
            color: Qt.rgba(1, 1, 1, 0.06)
            border.width: 1
            border.color: Qt.rgba(1, 1, 1, 0.20)
            Image {
                anchors.fill: parent
                source: "../assets/civic-community-illustration.png"
                fillMode: Image.PreserveAspectCrop
                asynchronous: true
                cache: true
                opacity: status === Image.Ready ? 1.0 : 0.0
                Behavior on opacity { NumberAnimation { duration: CivicTheme.reducedMotion ? 0 : 220 } }
            }
        }

        Text {
            Layout.fillWidth: true
            text: "Technology should adapt to people."
            color: "#FFFFFF"; font.pixelSize: 25; font.bold: true
            horizontalAlignment: Text.AlignHCenter
            wrapMode: Text.WordWrap
        }
        Text {
            Layout.fillWidth: true
            text: root.statusMessage
            color: "#DCEAF7"; font.pixelSize: 13
            horizontalAlignment: Text.AlignHCenter
            wrapMode: Text.WordWrap
        }

        ProgressBar {
            Layout.fillWidth: true
            from: 0; to: 100; value: Math.max(0, Math.min(100, root.progress))
            background: Rectangle { implicitHeight: 8; radius: 4; color: Qt.rgba(1, 1, 1, 0.22) }
            contentItem: Item {
                Rectangle {
                    width: parent.width * Math.max(0, Math.min(100, root.progress)) / 100
                    height: parent.height; radius: 4
                    gradient: Gradient {
                        orientation: Gradient.Horizontal
                        GradientStop { position: 0.0; color: "#FFCF43" }
                        GradientStop { position: 1.0; color: "#FF7C64" }
                    }
                    Behavior on width { NumberAnimation { duration: CivicTheme.reducedMotion ? 0 : 200 } }
                }
            }
        }

        RowLayout {
            Layout.fillWidth: true
            Text { text: Math.round(root.progress) + "%"; color: "#FFE38A"; font.bold: true; font.pixelSize: 13 }
            Item { Layout.fillWidth: true }
            CivicButton {
                compact: true
                variant: "yellow"
                visible: root.canSkip
                text: "Continue"
                onClicked: root.skipRequested()
            }
        }
    }
}
