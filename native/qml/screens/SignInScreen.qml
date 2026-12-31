import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

/*
  Native sign-in & registration screen connected to FastAPI auth endpoints.
  Never treats local validation as proof of identity; parent calls CivicSenseBridge.
*/
ScrollView {
    id: root
    signal signInRequested(string email, string password, bool rememberMe)
    signal registerRequested(string displayName, string email, string password, bool rememberMe)
    signal guestRequested()
    signal forgotPasswordRequested(string email)
    signal apiUrlChangedRequested(string newUrl)

    property string statusMessage: "Sign in to continue to your CivicSense space."
    property string backendStatus: "Checking backend…"
    property string apiBaseUrl: ""
    property bool busy: false
    property bool showPassword: false
    property bool rememberMe: true
    property bool highContrast: false
    property bool registerMode: false
    property bool showServerConfig: false

    clip: true
    contentWidth: availableWidth

    Rectangle {
        width: root.availableWidth
        implicitHeight: contentColumn.implicitHeight + 48
        color: highContrast ? "#FFFFFF" : "#FFF8EE"

        ColumnLayout {
            id: contentColumn
            width: Math.min(parent.width - 32, 520)
            x: (parent.width - width) / 2
            y: 20
            spacing: 14

            RowLayout {
                Layout.alignment: Qt.AlignHCenter
                spacing: 10
                Rectangle {
                    width: 42; height: 42; radius: 14; color: "#FFCF43"
                    Text { anchors.centerIn: parent; text: "✓"; color: "#18345B"; font.pixelSize: 25; font.bold: true }
                }
                Text {
                    text: "CivicSense <font color='#D93832'>Access</font>"
                    textFormat: Text.RichText
                    color: "#18345B"; font.pixelSize: 21; font.bold: true
                }
            }

            Image {
                Layout.fillWidth: true
                Layout.preferredHeight: 162
                source: "../assets/civic-community-illustration.png"
                fillMode: Image.PreserveAspectCrop
                asynchronous: true
                mipmap: true
            }

            Text {
                Layout.fillWidth: true
                text: root.registerMode ? "Create your account" : "Welcome back"
                color: highContrast ? "#000000" : "#18345B"
                font.pixelSize: 27; font.bold: true
            }
            Text {
                Layout.fillWidth: true
                text: root.statusMessage
                color: highContrast ? "#111111" : "#4B5B70"
                font.pixelSize: 13; wrapMode: Text.WordWrap
            }

            StatusChip {
                text: root.backendStatus
                tone: root.backendStatus.indexOf("Connected") === 0 ? CivicTheme.success : CivicTheme.warning
            }

            Text { visible: root.registerMode; text: "Full name"; color: "#344B66"; font.bold: true; font.pixelSize: 13 }
            TextField {
                id: nameField
                visible: root.registerMode
                Layout.fillWidth: true
                Layout.minimumHeight: 50
                placeholderText: "Your full name"
                background: Rectangle { radius: 13; color: "white"; border.width: 1; border.color: nameField.activeFocus ? "#2B8FD7" : "#D8E2EA" }
            }

            Text { text: "Email address"; color: "#344B66"; font.bold: true; font.pixelSize: 13 }
            TextField {
                id: emailField
                Layout.fillWidth: true
                Layout.minimumHeight: 50
                placeholderText: "you@example.com"
                inputMethodHints: Qt.ImhEmailCharactersOnly | Qt.ImhNoAutoUppercase
                validator: RegularExpressionValidator { regularExpression: /^[^\s@]+@[^\s@]+\.[^\s@]+$/ }
                background: Rectangle { radius: 13; color: "white"; border.width: 1; border.color: emailField.activeFocus ? "#2B8FD7" : "#D8E2EA" }
            }

            Text { text: "Password"; color: "#344B66"; font.bold: true; font.pixelSize: 13 }
            TextField {
                id: passwordField
                Layout.fillWidth: true
                Layout.minimumHeight: 50
                placeholderText: "At least 8 characters"
                echoMode: root.showPassword ? TextInput.Normal : TextInput.Password
                inputMethodHints: Qt.ImhNoPredictiveText
                background: Rectangle { radius: 13; color: "white"; border.width: 1; border.color: passwordField.activeFocus ? "#2B8FD7" : "#D8E2EA" }
            }

            RowLayout {
                Layout.fillWidth: true
                CheckBox {
                    text: "Keep me signed in"
                    checked: root.rememberMe
                    onToggled: root.rememberMe = checked
                }
                Item { Layout.fillWidth: true }
                Button {
                    text: root.showPassword ? "Hide" : "Show"
                    flat: true
                    onClicked: root.showPassword = !root.showPassword
                }
            }

            Button {
                Layout.fillWidth: true
                Layout.minimumHeight: 54
                enabled: !root.busy
                text: root.busy ? "Connecting…" : (root.registerMode ? "Create account  →" : "Sign in securely  →")
                onClicked: {
                    if (!emailField.acceptableInput || emailField.text.trim().length === 0) {
                        root.statusMessage = "Please enter a valid email address."
                        emailField.forceActiveFocus()
                        return
                    }
                    if (passwordField.text.length < 8) {
                        root.statusMessage = "Password must be at least 8 characters."
                        passwordField.forceActiveFocus()
                        return
                    }
                    if (root.registerMode) {
                        var nm = nameField.text.trim()
                        if (nm.length === 0) nm = emailField.text.trim().split("@")[0]
                        root.registerRequested(nm, emailField.text.trim(), passwordField.text, root.rememberMe)
                    } else {
                        root.signInRequested(emailField.text.trim(), passwordField.text, root.rememberMe)
                    }
                }
                background: Rectangle {
                    radius: 14
                    gradient: Gradient {
                        GradientStop { position: 0.0; color: "#FFCF43" }
                        GradientStop { position: 1.0; color: "#FFB934" }
                    }
                }
                contentItem: Text { text: parent.text; color: "#18345B"; font.bold: true; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
            }

            Button {
                Layout.fillWidth: true
                Layout.minimumHeight: 48
                text: "Explore as a guest (Demo scope)"
                onClicked: root.guestRequested()
                background: Rectangle { radius: 13; color: "#EAF8F5"; border.color: "#9ADBD2" }
                contentItem: Text { text: parent.text; color: "#0F6E66"; font.bold: true; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
            }

            RowLayout {
                Layout.fillWidth: true
                Button {
                    text: "Forgot password?"
                    flat: true
                    onClicked: root.forgotPasswordRequested(emailField.text.trim())
                }
                Item { Layout.fillWidth: true }
                Button {
                    text: root.registerMode ? "Back to sign in" : "Create account"
                    flat: true
                    onClicked: root.registerMode = !root.registerMode
                }
            }

            Button {
                Layout.alignment: Qt.AlignHCenter
                text: root.showServerConfig ? "Hide backend URL settings" : "Configure backend URL"
                flat: true
                onClicked: root.showServerConfig = !root.showServerConfig
            }

            ColumnLayout {
                visible: root.showServerConfig
                Layout.fillWidth: true
                spacing: 6
                Text { text: "HTTPS FastAPI Backend URL"; font.pixelSize: 12; color: "#344B66"; font.bold: true }
                TextField {
                    id: urlField
                    Layout.fillWidth: true
                    text: root.apiBaseUrl
                    placeholderText: "https://your-civicsense-app.vercel.app"
                    background: Rectangle { radius: 10; color: "white"; border.color: "#CBD5E1" }
                }
                Button {
                    Layout.fillWidth: true
                    text: "Save & Check Connection"
                    onClicked: root.apiUrlChangedRequested(urlField.text)
                }
            }
        }
    }
}
