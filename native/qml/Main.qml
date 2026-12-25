import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import CivicSense

ApplicationWindow {
    id: win
    visible: true
    width: 390
    height: 820
    title: "CivicSense Access"
    color: CivicTheme.background

    property int currentTab: 0
    property string activeOverlay: ""

    header: Rectangle {
        height: 58
        color: CivicTheme.glassSurface
        border.width: 1
        border.color: CivicTheme.border
        RowLayout {
            anchors.fill: parent
            anchors.leftMargin: 16
            anchors.rightMargin: 16
            ColumnLayout {
                spacing: 0
                Text {
                    text: "CivicSense Access"
                    color: CivicTheme.textPrimary
                    font.pixelSize: Math.round(16 * CivicTheme.fontScale)
                    font.weight: Font.Bold
                }
                Text {
                    text: civicBridge.aiStatus
                    color: CivicTheme.teal
                    font.pixelSize: Math.round(11 * CivicTheme.fontScale)
                }
            }
            Item { Layout.fillWidth: true }
            Button {
                Layout.minimumHeight: 40
                text: civicBridge.language.toUpperCase()
                onClicked: {
                    if (civicBridge.language === "en") civicBridge.language = "hi"
                    else if (civicBridge.language === "hi") civicBridge.language = "gu"
                    else civicBridge.language = "en"
                }
            }
            Button {
                Layout.minimumHeight: 40
                text: "SOS"
                onClicked: win.activeOverlay = "emergency"
            }
        }
    }

    StackLayout {
        anchors.fill: parent
        currentIndex: win.activeOverlay !== "" ? 5 : win.currentTab

        HomeScreen {
            onOpenAsk: win.activeOverlay = "ask"
            onNavigateTab: function(idx) { win.activeOverlay = ""; win.currentTab = idx }
            onOpenAac: win.activeOverlay = "aac"
            onOpenEmergency: win.activeOverlay = "emergency"
        }
        HealthScreen {
            onOpenEmergency: win.activeOverlay = "emergency"
            onOpenEeg: win.activeOverlay = "eeg"
        }
        GovernmentScreen {}
        EverydayScreen {}
        MySpaceScreen {
            onOpenAac: win.activeOverlay = "aac"
            onOpenEeg: win.activeOverlay = "eeg"
        }
        Loader {
            source: win.activeOverlay === "ask" ? "screens/AskScreen.qml"
                  : win.activeOverlay === "aac" ? "screens/AacScreen.qml"
                  : win.activeOverlay === "emergency" ? "screens/EmergencyScreen.qml"
                  : win.activeOverlay === "eeg" ? "screens/EegResearchScreen.qml"
                  : ""
            onLoaded: {
                if (item && item.hasOwnProperty("closeRequested")) {
                    item.closeRequested.connect(function() { win.activeOverlay = "" })
                }
            }
        }
    }

    footer: Rectangle {
        height: 66
        color: CivicTheme.glassSurface
        border.width: 1
        border.color: CivicTheme.border
        RowLayout {
            anchors.fill: parent
            anchors.leftMargin: 6
            anchors.rightMargin: 6
            Repeater {
                model: ["Home", "Health", "Gov", "Everyday", "My Space"]
                delegate: Button {
                    Layout.fillWidth: true
                    Layout.minimumHeight: CivicTheme.minTouchHeight
                    flat: true
                    text: modelData
                    font.weight: win.currentTab === index && win.activeOverlay === "" ? Font.Bold : Font.Normal
                    onClicked: {
                        win.activeOverlay = ""
                        win.currentTab = index
                    }
                }
            }
        }
    }
}
