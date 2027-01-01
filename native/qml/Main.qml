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

    readonly property var navItems: [
        { label: "Home", glyph: "⌂" },
        { label: "Health", glyph: "+" },
        { label: "Gov", glyph: "▣" },
        { label: "Daily", glyph: "✓" },
        { label: "Space", glyph: "◉" }
    ]

    function navigateWithBurn(tabIdx, overlayName) {
        if (overlayName === "emergency") {
            // Emergency ALWAYS bypasses cinematic transitions for immediate access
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

    // Frosted Editorial Topbar
    header: Rectangle {
        visible: win.appState === "MAIN_APP" || win.appState === "GUEST_APP"
        height: 64
        color: CivicTheme.glassSurface

        Rectangle {
            anchors.left: parent.left; anchors.right: parent.right; anchors.bottom: parent.bottom
            height: 1; color: CivicTheme.border
        }

        RowLayout {
            anchors.fill: parent
            anchors.leftMargin: 14
            anchors.rightMargin: 12
            spacing: 8

            Rectangle {
                width: 34; height: 34; radius: 11; color: CivicTheme.yellow
                Text { anchors.centerIn: parent; text: "✓"; color: CivicTheme.navy; font.bold: true; font.pixelSize: 17 }
            }
            ColumnLayout {
                Layout.fillWidth: true
                spacing: 1
                Text {
                    text: win.appState === "GUEST_APP" ? "CivicSense (Guest)" : civicBridge.userDisplayName
                    color: CivicTheme.textPrimary
                    font.pixelSize: Math.round(14 * CivicTheme.fontScale)
                    font.weight: Font.Bold
                    elide: Text.ElideRight
                    Layout.fillWidth: true
                }
                RowLayout {
                    spacing: 5
                    Rectangle {
                        width: 6; height: 6; radius: 3
                        color: civicBridge.backendOnline ? CivicTheme.success : CivicTheme.warning
                    }
                    Text {
                        text: civicBridge.backendOnline ? civicBridge.backendStatusText : "Offline Demo Mode"
                        color: CivicTheme.textSecondary
                        font.pixelSize: Math.round(10 * CivicTheme.fontScale)
                        font.weight: Font.DemiBold
                        elide: Text.ElideRight
                        Layout.maximumWidth: 155
                    }
                }
            }
            CivicButton {
                compact: true
                variant: "secondary"
                text: "Quick"
                onClicked: quickSheet.open()
            }
            CivicButton {
                compact: true
                variant: "secondary"
                text: civicBridge.language.toUpperCase()
                onClicked: {
                    if (civicBridge.language === "en") civicBridge.language = "hi"
                    else if (civicBridge.language === "hi") civicBridge.language = "gu"
                    else civicBridge.language = "en"
                }
            }
            CivicButton {
                compact: true
                variant: "ghost"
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
            onOpenThemes: win.navigateWithBurn(win.currentTab, "themes")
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
        width: Math.min(parent.width - 28, 356)
        modal: true
        padding: 18
        background: Rectangle {
            radius: CivicTheme.radiusCard
            color: CivicTheme.surfaceElevated
            border.width: CivicTheme.cardBorderWidth
            border.color: CivicTheme.borderStrong
        }
        contentItem: ColumnLayout {
            spacing: 8
            CivicSectionHeader {
                eyebrow: "Command Palette"
                title: "Quick Jump & Actions"
            }
            CivicButton { Layout.fillWidth: true; variant: "primary"; text: "Ask AI Assistant (BhashaBridge)"; onClicked: { quickSheet.close(); win.navigateWithBurn(win.currentTab, "ask") } }
            CivicButton { Layout.fillWidth: true; variant: "secondary"; text: "Switch Experience World"; onClicked: { quickSheet.close(); win.navigateWithBurn(win.currentTab, "themes") } }
            CivicButton { Layout.fillWidth: true; variant: "secondary"; text: "AAC Phrase Board"; onClicked: { quickSheet.close(); win.navigateWithBurn(win.currentTab, "aac") } }
            CivicButton { Layout.fillWidth: true; variant: "secondary"; text: civicBridge.darkMode ? "Switch to Light Mode" : "Switch to Dark Mode"; onClicked: { civicBridge.darkMode = !civicBridge.darkMode; quickSheet.close() } }
            CivicButton { Layout.fillWidth: true; variant: "danger"; text: "Emergency Plan (tel:112)"; onClicked: { quickSheet.close(); win.navigateWithBurn(win.currentTab, "emergency") } }
            CivicButton { Layout.fillWidth: true; variant: "ghost"; text: "Close"; onClicked: quickSheet.close() }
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

    // Sleek Floating Toast
    Rectangle {
        visible: win.toastMessage !== ""
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.bottom: parent.bottom
        anchors.bottomMargin: 86
        width: Math.min(parent.width - 28, 350)
        implicitHeight: toastRow.implicitHeight + 20
        radius: 14
        color: win.toastError ? CivicTheme.danger : "#11243E"
        border.width: 1
        border.color: Qt.rgba(1, 1, 1, 0.16)
        RowLayout {
            id: toastRow
            anchors.fill: parent
            anchors.margins: 12
            spacing: 8
            Rectangle {
                width: 8; height: 8; radius: 4
                color: win.toastError ? "#FFDAD6" : CivicTheme.yellow
            }
            Text {
                Layout.fillWidth: true
                text: win.toastMessage
                color: "#FFFFFF"
                wrapMode: Text.WordWrap
                font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                font.weight: Font.DemiBold
            }
        }
    }

    // Floating Pill Bottom Navigation with Active Indicator Bar
    footer: CivicBottomNavigation {
        visible: win.appState === "MAIN_APP" || win.appState === "GUEST_APP"
        items: win.navItems
        currentIndex: win.currentTab
        overlayActive: win.activeOverlay !== ""
        onTabSelected: function(idx) { win.navigateWithBurn(idx, "") }
    }
}
