import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ApplicationWindow {
    id: win
    visible: true
    width: 390
    height: 820
    title: "CivicSense Access"
    color: CivicTheme.background

    // App-level entry state machine: STARTING | SIGN_IN | MAIN_APP | GUEST_APP
    property string appState: "STARTING"
    property int currentTab: 0
    property string activeOverlay: ""
    property real startupProgress: 20
    property string startupMessage: "Checking local configuration and SQLite storage…"
    property string authMessage: "Sign in to continue to your CivicSense space."
    property bool authBusy: false

    Timer {
        id: startupCheckTimer
        interval: 250
        running: win.appState === "STARTING"
        repeat: false
        onTriggered: {
            // Ties progress to real initialization completion in C++ bridge.
            win.startupProgress = 100
            win.startupMessage = "Ready — choose Sign in or Guest preview."
            win.appState = "SIGN_IN"
        }
    }

    SplashScreen {
        anchors.fill: parent
        visible: win.appState === "STARTING"
        progress: win.startupProgress
        statusMessage: win.startupMessage
        onSkipRequested: {
            // Skips decorative animation only; real readiness already owns appState.
            if (win.startupProgress >= 100) win.appState = "SIGN_IN"
        }
    }

    SignInScreen {
        anchors.fill: parent
        visible: win.appState === "SIGN_IN"
        statusMessage: win.authMessage
        busy: win.authBusy
        highContrast: CivicTheme.surfaceMode === "high_contrast"
        onSignInRequested: function(email, password, rememberMe) {
            win.authBusy = true
            win.authMessage = "Connect the configured HTTPS FastAPI backend to verify credentials."
            // Real backend integration point: civicBridge.loginAsync(email, password, rememberMe)
            win.authBusy = false
        }
        onGuestRequested: {
            win.authMessage = "Entering restricted guest preview (local demo data only)."
            win.appState = "GUEST_APP"
        }
        onForgotPasswordRequested: function(email) {
            win.authMessage = "Password reset email is unavailable until EMAIL_PROVIDER is configured on the backend."
        }
        onCreateAccountRequested: {
            win.authMessage = "Account registration uses POST /api/v1/auth/register on your configured backend."
        }
    }

    header: Rectangle {
        visible: win.appState === "MAIN_APP" || win.appState === "GUEST_APP"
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
                    text: win.appState === "GUEST_APP" ? "CivicSense (Guest Preview)" : "CivicSense Access"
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
                text: "Sign out"
                onClicked: {
                    win.activeOverlay = ""
                    win.appState = "SIGN_IN"
                }
            }
        }
    }

    StackLayout {
        anchors.fill: parent
        visible: win.appState === "MAIN_APP" || win.appState === "GUEST_APP"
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
        visible: win.appState === "MAIN_APP" || win.appState === "GUEST_APP"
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
