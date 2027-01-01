import QtQuick
import QtQuick.Layouts

/*
  CivicBottomNavigation — floating pill native bottom bar with active indicator.
  Extracted from Main.qml for clean reuse and Android 15 safe-area ergonomics.
*/
Rectangle {
    id: nav
    property var items: []
    property int currentIndex: 0
    property bool overlayActive: false
    signal tabSelected(int index)

    height: 76
    color: "transparent"

    Rectangle {
        anchors.fill: parent
        anchors.leftMargin: 10
        anchors.rightMargin: 10
        anchors.topMargin: 4
        anchors.bottomMargin: 8
        radius: 22
        color: CivicTheme.glassSurface
        border.width: CivicTheme.cardBorderWidth
        border.color: CivicTheme.borderStrong

        RowLayout {
            anchors.fill: parent
            anchors.margins: 5
            spacing: 2
            Repeater {
                model: nav.items
                delegate: Rectangle {
                    readonly property bool isActive: nav.currentIndex === index && !nav.overlayActive
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    radius: 16
                    color: isActive ? CivicTheme.accentSoft : "transparent"
                    Accessible.role: Accessible.PageTab
                    Accessible.name: modelData.label

                    ColumnLayout {
                        anchors.centerIn: parent
                        spacing: 2
                        Rectangle {
                            Layout.alignment: Qt.AlignHCenter
                            width: isActive ? 20 : 0
                            height: 3
                            radius: 2
                            color: CivicTheme.teal
                            Behavior on width { NumberAnimation { duration: CivicTheme.animMs } }
                        }
                        Text {
                            Layout.alignment: Qt.AlignHCenter
                            text: modelData.glyph
                            color: isActive ? CivicTheme.primary : CivicTheme.textMuted
                            font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                            font.bold: true
                        }
                        Text {
                            Layout.alignment: Qt.AlignHCenter
                            text: modelData.label
                            color: isActive ? CivicTheme.primary : CivicTheme.textSecondary
                            font.pixelSize: Math.round(10 * CivicTheme.fontScale)
                            font.weight: isActive ? Font.Bold : Font.DemiBold
                        }
                    }

                    MouseArea {
                        anchors.fill: parent
                        onClicked: nav.tabSelected(index)
                    }
                }
            }
        }
    }
}
