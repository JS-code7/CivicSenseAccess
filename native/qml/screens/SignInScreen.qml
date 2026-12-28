import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

/*
  Native sign-in presentation component.
  This component validates basic form shape only and emits a request.
  The parent must call the real FastAPI auth endpoint and set statusMessage.
  Never treat the local form as proof of identity.
*/
ScrollView {
    id: root
    signal signInRequested(string email, string password, bool rememberMe)
    signal guestRequested()
    signal forgotPasswordRequested(string email)
    signal createAccountRequested()

    property string statusMessage: "Sign in to continue to your CivicSense space."
    property bool busy: false
    property bool showPassword: false
    property bool rememberMe: false
    property bool highContrast: false

    clip: true
    contentWidth: availableWidth

    Rectangle {
        width: root.availableWidth
        implicitHeight: contentColumn.implicitHeight + 40
        color: highContrast ? "#FFFFFF" : "#FFF8EE"

        ColumnLayout {
            id: contentColumn
            width: Math.min(parent.width - 32, 520)
            x: (parent.width - width) / 2
            y: 20
            spacing: 16

            RowLayout {
                Layout.alignment: Qt.AlignHCenter
                spacing: 10
                Rectangle {
                    width: 42; height: 42; radius: 14; color: "#FFCF43"
                    Text { anchors.centerIn: parent; text: "✓"; color: "#18345B"; font.pixelSize: 25; font.bold: true }
                }
                Text {
                    text: "CivicSense <font color='#ED514B'>Access</font>"
                    textFormat: Text.RichText
                    color: "#18345B"; font.pixelSize: 21; font.bold: true
                }
            }

            Image {
                Layout.fillWidth: true
                Layout.preferredHeight: 174
                source: "../assets/civic-community-illustration.png"
                fillMode: Image.PreserveAspectCrop
                asynchronous: true
                mipmap: true
                layer.enabled: true
                Rectangle { anchors.fill: parent; radius: 18; color: "transparent"; border.color: "#302B8FD7" }
            }

            Text {
                Layout.fillWidth: true
                text: "Welcome back"
                color: highContrast ? "#000000" : "#18345B"
                font.pixelSize: 29; font.bold: true
            }
            Text {
                Layout.fillWidth: true
                text: root.statusMessage
                color: highContrast ? "#222222" : "#64748B"
                font.pixelSize: 14; wrapMode: Text.WordWrap
            }

            Text { text: "Email address"; color: "#344B66"; font.bold: true; font.pixelSize: 13 }
            TextField {
                id: emailField
                Layout.fillWidth: true
                Layout.minimumHeight: 52
                placeholderText: "you@example.com"
                inputMethodHints: Qt.ImhEmailCharactersOnly | Qt.ImhNoAutoUppercase
                validator: RegularExpressionValidator { regularExpression: /^[^\s@]+@[^\s@]+\.[^\s@]+$/ }
                background: Rectangle { radius: 13; color: "white"; border.width: 1; border.color: emailField.activeFocus ? "#2B8FD7" : "#D8E2EA" }
            }

            Text { text: "Password"; color: "#344B66"; font.bold: true; font.pixelSize: 13 }
            TextField {
                id: passwordField
                Layout.fillWidth: true
                Layout.minimumHeight: 52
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
                    text: root.showPassword ? "Hide password" : "Show password"
                    flat: true
                    onClicked: root.showPassword = !root.showPassword
                }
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
                    text: "Create account"
                    flat: true
                    onClicked: root.createAccountRequested()
                }
            }
            Button {
                Layout.fillWidth: true
                Layout.minimumHeight: 54
                enabled: !root.busy
                text: root.busy ? "Signing in…" : "Sign in securely  →"
                onClicked: {
                    if (!emailField.acceptableInput || emailField.text.trim().length === 0) {
                        root.statusMessage = "Please enter a valid email address."
                        emailField.forceActiveFocus()
                        return
                    }
                    if (passwordField.text.length < 8) {
                        root.statusMessage = "Please enter your password (at least 8 characters)."
                        passwordField.forceActiveFocus()
                        return
                    }
                    root.signInRequested(emailField.text.trim(), passwordField.text, root.rememberMe)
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
                Layout.minimumHeight: 50
                text: "Explore as a guest"
                onClicked: root.guestRequested()
                background: Rectangle { radius: 13; color: "#EAF8F5"; border.color: "#9ADBD2" }
                contentItem: Text { text: parent.text; color: "#127F76"; font.bold: true; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter }
            }
            Text {
                Layout.fillWidth: true
                text: "Connect this screen to the production authentication API before enabling account access. This component never stores or verifies credentials by itself."
                color: "#8A6A22"; font.pixelSize: 11; wrapMode: Text.WordWrap
            }
        }
    }
}
