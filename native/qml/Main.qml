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

    // App-level entry state machine: STARTING | ONBOARDING | SIGN_IN | MAIN_APP | GUEST_APP
    property string appState: "STARTING"
    property int currentTab: 0
    property string activeOverlay: ""
    property int pendingTab: -1
    property string pendingOverlay: ""
    property real startupProgress: 20
    property string startupMessage: "Checking backend connection and saved session…"
    property string toastMessage: ""
    property bool toastError: false

    function navigateWithBurn(tabIdx, overlayName) {
        if (overlayName === "emergency") {
            // Emergency skips cinematic transitions for immediate clarity
            win.activeOverlay = "emergency"
            return
        }
        if (tabIdx === win.currentTab && overlayName === win.activeOverlay) return
        win.pendingTab = tabIdx
        win.pendingOverlay = overlayName
        pageBurn.trigger()
    }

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
                win.appState = "ONBOARDING"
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

    Timer { id: toastTimer; interval: 3200; repeat: false; onTriggered: win.toastMessage = "" }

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
        onSkipRequested: win.appState = "ONBOARDING"
    }

    OnboardingScreen {
        anchors.fill: parent
        visible: win.appState === "ONBOARDING"
        backendStatus: civicBridge.backendStatusText
        onFinished: win.appState = "SIGN_IN"
    }

    SignInScreen {
        anchors.fill: parent
        visible: win.appState === "SIGN_IN"
        statusMessage: civicBridge.authMessage
        busy: civicBridge.authBusy
        highContrast: CivicTheme.surfaceMode === "high_contrast"
        backendStatus: civicBridge.backendStatusText
        apiBaseUrl: civicBridge.apiBaseUrl
        onSignInRequested: function(email, password, rememberMe) { civicBridge.loginAsync(email, password, rememberMe) }
        onRegisterRequested: function(displayName, email, password, rememberMe) { civicBridge.registerAsync(displayName, email, password, rememberMe) }
        onGuestRequested: {
            civicBridge.enterGuestMode()
            win.appState = "GUEST_APP"
        }
        onForgotPasswordRequested: function(email) { civicBridge.requestPasswordResetAsync(email) }
        onApiUrlChangedRequested: function(newUrl) {
            civicBridge.apiBaseUrl = newUrl
            civicBridge.checkBackendHealthAsync()
        }
    }

    header: Rectangle {
        visible: win.appState === "MAIN_APP" || win.appState === "GUEST_APP"
        height: 62
        color: CivicTheme.glassSurface
        border.width: 1
        border.color: CivicTheme.border
        RowLayout {
            anchors.fill: parent
            anchors.leftMargin: 14
            anchors.rightMargin: 12
            spacing: 8
            Rectangle {
                width: 32; height: 32; radius: 10; color: CivicTheme.yellow
                Text { anchors.centerIn: parent; text: "✓"; color: CivicTheme.navy; font.bold: true; font.pixelSize: 16 }
            }
            ColumnLayout {
                spacing: 0
                Text {
                    text: win.appState === "GUEST_APP" ? "CivicSense (Guest)" : ("CivicSense • " + civicBridge.userDisplayName)
                    color: CivicTheme.textPrimary
                    font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                    font.weight: Font.Bold
                    elide: Text.ElideRight
                    Layout.maximumWidth: 165
                }
                Text {
                    text: civicBridge.backendOnline ? civicBridge.backendStatusText : "Offline Demo Mode"
                    color: civicBridge.backendOnline ? CivicTheme.teal : CivicTheme.warning
                    font.pixelSize: Math.round(10 * CivicTheme.fontScale)
                }
            }
            Item { Layout.fillWidth: true }
            Button {
                Layout.minimumHeight: 38
                text: "Quick"
                onClicked: quickSheet.open()
            }
            Button {
                Layout.minimumHeight: 38
                text: civicBridge.language.toUpperCase()
                onClicked: {
                    if (civicBridge.language === "en") civicBridge.language = "hi"
                    else if (civicBridge.language === "hi") civicBridge.language = "gu"
                    else civicBridge.language = "en"
                }
            }
            Button {
                Layout.minimumHeight: 38
                text: "Out"
                onClicked: {
                    civicBridge.logoutAsync()
                    win.activeOverlay = ""
                    win.appState = "SIGN_IN"
                }
            }
        }
    }

    StackLayout {
        id: stackLayout
        anchors.fill: parent
        visible: win.appState === "MAIN_APP" || win.appState === "GUEST_APP"
        currentIndex: win.activeOverlay !== "" ? 5 : win.currentTab

        HomeScreen {
            onOpenAsk: win.navigateWithBurn(win.currentTab, "ask")
            onNavigateTab: function(idx) { win.navigateWithBurn(idx, "") }
            onOpenAac: win.navigateWithBurn(win.currentTab, "aac")
            onOpenEmergency: win.navigateWithBurn(win.currentTab, "emergency")
        }
        HealthScreen {
            onOpenEmergency: win.navigateWithBurn(win.currentTab, "emergency")
            onOpenEeg: win.navigateWithBurn(win.currentTab, "eeg")
        }
        GovernmentScreen {}
        EverydayScreen {}
        MySpaceScreen {
            onOpenAac: win.navigateWithBurn(win.currentTab, "aac")
            onOpenEeg: win.navigateWithBurn(win.currentTab, "eeg")
            onOpenThemes: win.navigateWithBurn(win.currentTab, "themes")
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
                    item.closeRequested.connect(function() { win.navigateWithBurn(win.currentTab, "") })
                }
                if (item && item.hasOwnProperty("themeApplied")) {
                    item.themeApplied.connect(function(themeId) {
                        civicBridge.experienceTheme = themeId
                    })
                }
            }
        }
    }

    // Command-First Quick-Action Sheet
    Dialog {
        id: quickSheet
        anchors.centerIn: parent
        width: Math.min(parent.width - 32, 340)
        modal: true
        title: "Quick Jump & Actions"
        ColumnLayout {
            width: parent.width
            spacing: 8
            Button { Layout.fillWidth: true; Layout.minimumHeight: 46; text: "Ask AI Assistant"; onClicked: { quickSheet.close(); win.navigateWithBurn(win.currentTab, "ask") } }
            Button { Layout.fillWidth: true; Layout.minimumHeight: 46; text: "Switch Experience Theme"; onClicked: { quickSheet.close(); win.navigateWithBurn(win.currentTab, "themes") } }
            Button { Layout.fillWidth: true; Layout.minimumHeight: 46; text: "AAC Phrase Board"; onClicked: { quickSheet.close(); win.navigateWithBurn(win.currentTab, "aac") } }
            Button { Layout.fillWidth: true; Layout.minimumHeight: 46; text: civicBridge.darkMode ? "Switch to Light Mode" : "Switch to Dark Mode"; onClicked: { civicBridge.darkMode = !civicBridge.darkMode; quickSheet.close() } }
            Button { Layout.fillWidth: true; Layout.minimumHeight: 46; text: "Emergency Plan (112)"; onClicked: { quickSheet.close(); win.navigateWithBurn(win.currentTab, "emergency") } }
            Button { Layout.fillWidth: true; text: "Close"; flat: true; onClicked: quickSheet.close() }
        }
    }

    // Native Signature Page-Burning Transition Layer
    PageBurnOverlay {
        id: pageBurn
        onMidpointReached: {
            if (win.pendingTab >= 0) win.currentTab = win.pendingTab
            win.activeOverlay = win.pendingOverlay
        }
    }

    Rectangle {
        visible: win.toastMessage !== ""
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.bottom: parent.bottom
        anchors.bottomMargin: 82
        width: Math.min(parent.width - 32, 340)
        implicitHeight: toastLbl.implicitHeight + 18
        radius: 14
        color: win.toastError ? "#991B1B" : "#11243E"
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
        height: 68
        color: CivicTheme.glassSurface
        border.width: 1
        border.color: CivicTheme.border
        RowLayout {
            anchors.fill: parent
            anchors.leftMargin: 6
            anchors.rightMargin: 6
            Repeater {
                model: ["Home", "Health", "Gov", "Daily", "Space"]
                delegate: Rectangle {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    Layout.margins: 5
                    radius: 14
                    color: (win.currentTab === index && win.activeOverlay === "") ? CivicTheme.accentSoft : "transparent"
                    Text {
                        anchors.centerIn: parent
                        text: modelData
                        color: (win.currentTab === index && win.activeOverlay === "") ? CivicTheme.teal : CivicTheme.textSecondary
                        font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                        font.weight: (win.currentTab === index && win.activeOverlay === "") ? Font.Bold : Font.Medium
                    }
                    MouseArea {
                        anchors.fill: parent
                        onClicked: win.navigateWithBurn(index, "")
                    }
                }
            }
        }
    }
}
