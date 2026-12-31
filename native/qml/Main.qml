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
    property string startupMessage: "Checking backend connection and saved session…"
    property string toastMessage: ""
    property bool toastError: false

    Component.onCompleted: {
        startupProgress = 45
        civicBridge.checkBackendHealthAsync()
    }

    Connections {
        target: civicBridge
        function onStartupCheckCompleted(online) {
            win.startupProgress = 100
            win.startupMessage = online ? "Connected to CivicSense backend." : "Offline mode ready (local demo orchestrator)."
            if (win.appState === "STARTING" && !civicBridge.authenticated) {
                win.appState = "SIGN_IN"
            }
        }
        function onAuthSucceeded() {
            win.activeOverlay = ""
            win.appState = "MAIN_APP"
        }
        function onActionFeedback(message, isError) {
            win.toastMessage = message
            win.toastError = isError
            toastTimer.restart()
        }
    }

    Timer {
        id: toastTimer
        interval: 3200
        repeat: false
        onTriggered: win.toastMessage = ""
    }

    onClosing: function(close) {
        if (win.activeOverlay !== "") {
            win.activeOverlay = ""
            close.accepted = false
        }
    }

    SplashScreen {
        anchors.fill: parent
        visible: win.appState === "STARTING"
        progress: win.startupProgress
        statusMessage: win.startupMessage
        onSkipRequested: win.appState = "SIGN_IN"
    }

    SignInScreen {
        anchors.fill: parent
        visible: win.appState === "SIGN_IN"
        statusMessage: civicBridge.authMessage
        busy: civicBridge.authBusy
        highContrast: CivicTheme.surfaceMode === "high_contrast"
        backendStatus: civicBridge.backendStatusText
        apiBaseUrl: civicBridge.apiBaseUrl
        onSignInRequested: function(email, password, rememberMe) {
            civicBridge.loginAsync(email, password, rememberMe)
        }
        onRegisterRequested: function(displayName, email, password, rememberMe) {
            civicBridge.registerAsync(displayName, email, password, rememberMe)
        }
        onGuestRequested: {
            civicBridge.enterGuestMode()
            win.appState = "GUEST_APP"
        }
        onForgotPasswordRequested: function(email) {
            civicBridge.requestPasswordResetAsync(email)
        }
        onApiUrlChangedRequested: function(newUrl) {
            civicBridge.apiBaseUrl = newUrl
            civicBridge.checkBackendHealthAsync()
        }
    }

    header: Rectangle {
        visible: win.appState === "MAIN_APP" || win.appState === "GUEST_APP"
        height: 60
        color: CivicTheme.glassSurface
        border.width: 1
        border.color: CivicTheme.border
        RowLayout {
            anchors.fill: parent
            anchors.leftMargin: 12
            anchors.rightMargin: 12
            ColumnLayout {
                spacing: 0
                Text {
                    text: win.appState === "GUEST_APP" ? "CivicSense (Guest)" : ("CivicSense • " + civicBridge.userDisplayName)
                    color: CivicTheme.textPrimary
                    font.pixelSize: Math.round(15 * CivicTheme.fontScale)
                    font.weight: Font.Bold
                    elide: Text.ElideRight
                    Layout.maximumWidth: 190
                }
                Text {
                    text: civicBridge.backendOnline ? civicBridge.backendStatusText : "Offline Demo Mode"
                    color: civicBridge.backendOnline ? CivicTheme.teal : CivicTheme.warning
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
                    civicBridge.logoutAsync()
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
            onOpenThemes: win.activeOverlay = "themes"
        }
        Loader {
            source: win.activeOverlay === "ask" ? "screens/AskScreen.qml"
                  : win.activeOverlay === "aac" ? "screens/AacScreen.qml"
                  : win.activeOverlay === "emergency" ? "screens/EmergencyScreen.qml"
                  : win.activeOverlay === "eeg" ? "screens/EegResearchScreen.qml"
                  : win.activeOverlay === "themes" ? "screens/ChooseExperienceScreen.qml"
                  : ""
            onLoaded: {
                if (item && item.hasOwnProperty("closeRequested")) {
                    item.closeRequested.connect(function() { win.activeOverlay = "" })
                }
                if (item && item.hasOwnProperty("themeApplied")) {
                    item.themeApplied.connect(function(themeId) {
                        civicBridge.experienceTheme = themeId
                    })
                }
            }
        }
    }

    Rectangle {
        visible: win.toastMessage !== ""
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.bottom: parent.bottom
        anchors.bottomMargin: 76
        width: Math.min(parent.width - 32, 340)
        implicitHeight: toastLbl.implicitHeight + 18
        radius: 12
        color: win.toastError ? "#991B1B" : "#18345B"
        Text {
            id: toastLbl
            anchors.centerIn: parent
            width: parent.width - 24
            text: win.toastMessage
            color: "#FFFFFF"
            wrapMode: Text.WordWrap
            horizontalAlignment: Text.AlignHCenter
            font.pixelSize: 13
            font.weight: Font.DemiBold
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
