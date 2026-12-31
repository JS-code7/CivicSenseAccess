import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

/*
  Reusable native splash/loading screen.
  The parent owns readiness checks and updates progress/statusMessage.
  Do not fake backend connectivity or force an arbitrary loading delay.
*/
Rectangle {
    id: root
    signal skipRequested()
    property real progress: 0.0
    property string statusMessage: "Preparing your CivicSense experience…"
    property bool canSkip: true

    gradient: Gradient {
        GradientStop { position: 0.0; color: "#142C4D" }
        GradientStop { position: 0.58; color: "#1C4773" }
        GradientStop { position: 1.0; color: "#146B75" }
    }

    Rectangle {
        width: 300; height: 300; radius: 150
        color: "#2BFFCF43"; x: -140; y: -155
    }
    Rectangle {
        width: 360; height: 360; radius: 180
        color: "#28ED514B"; anchors.right: parent.right; anchors.bottom: parent.bottom
        anchors.rightMargin: -180; anchors.bottomMargin: -200
    }

    ColumnLayout {
        anchors.centerIn: parent
        width: Math.min(parent.width - 48, 720)
        spacing: 22

        RowLayout {
            Layout.alignment: Qt.AlignHCenter
            spacing: 12
            Rectangle {
                width: 48; height: 48; radius: 17; color: "#FFCF43"
                Text { anchors.centerIn: parent; text: "✓"; color: "#18345B"; font.pixelSize: 28; font.bold: true }
            }
            Text {
                text: "CivicSense <font color='#FFCF43'>Access</font>"
                textFormat: Text.RichText
                color: "white"; font.pixelSize: 25; font.bold: true
            }
        }

        Image {
            Layout.fillWidth: true
            Layout.preferredHeight: Math.min(root.height * 0.34, 230)
            source: "../assets/civic-community-illustration.png"
            fillMode: Image.PreserveAspectCrop
            asynchronous: true
            cache: true
            visible: status === Image.Ready
            opacity: status === Image.Ready ? 1.0 : 0.0
            Behavior on opacity { NumberAnimation { duration: CivicTheme.reducedMotion ? 0 : 220 } }
        }

        Text {
            Layout.fillWidth: true
            text: "A more accessible world,\none thoughtful step at a time."
            color: "white"; font.pixelSize: 27; font.bold: true
            horizontalAlignment: Text.AlignHCenter
            wrapMode: Text.WordWrap
        }
        Text {
            Layout.fillWidth: true
            text: root.statusMessage
            color: "#E5F0F8"; font.pixelSize: 14
            horizontalAlignment: Text.AlignHCenter
            wrapMode: Text.WordWrap
        }
        ProgressBar {
            Layout.fillWidth: true
            from: 0; to: 100; value: Math.max(0, Math.min(100, root.progress))
            background: Rectangle { implicitHeight: 10; radius: 5; color: "#4AFFFFFF" }
            contentItem: Item {
                Rectangle {
                    width: parent.width * root.progress / 100
                    height: parent.height; radius: 5
                    gradient: Gradient {
                        GradientStop { position: 0.0; color: "#FFCF43" }
                        GradientStop { position: 1.0; color: "#ED514B" }
                    }
                    Behavior on width { NumberAnimation { duration: CivicTheme.reducedMotion ? 0 : 180 } }
                }
            }
        }
        RowLayout {
            Layout.fillWidth: true
            Text { text: Math.round(root.progress) + "%"; color: "#FFF0BB"; font.bold: true }
            Item { Layout.fillWidth: true }
            Button {
                visible: root.canSkip
                text: "Skip intro"
                onClicked: root.skipRequested()
                background: Rectangle { radius: 10; color: "#22FFFFFF"; border.color: "#66FFFFFF" }
                contentItem: Text { text: parent.text; color: "white"; font.bold: true; padding: 4; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
            }
        }
    }
}
