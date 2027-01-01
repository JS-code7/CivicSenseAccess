import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

/*
  Native theme-aware Sign-In & Registration screen connected to FastAPI auth.
  Fully supports Light/Dark/High-Contrast and all 3 Experience Themes.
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
    property string emailError: ""
    property string passError: ""

    clip: true
    contentWidth: availableWidth

    Rectangle {
        width: root.availableWidth
        implicitHeight: Math.max(root.height, contentColumn.implicitHeight + 52)
        color: CivicTheme.background

        ColumnLayout {
            id: contentColumn
            width: Math.min(parent.width - 32, 480)
            x: (parent.width - width) / 2
            y: 22
            spacing: 14

            RowLayout {
                Layout.alignment: Qt.AlignHCenter
                spacing: 10
                Rectangle {
                    width: 40; height: 40; radius: 13; color: CivicTheme.yellow
                    Text { anchors.centerIn: parent; text: "✓"; color: CivicTheme.navy; font.pixelSize: 22; font.bold: true }
                }
                Text {
                    text: "CivicSense Access"
                    color: CivicTheme.textPrimary
                    font.pixelSize: Math.round(20 * CivicTheme.fontScale)
                    font.bold: true
                }
            }

            // Editorial showcase hero banner
            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 150
                radius: CivicTheme.radiusCard
                clip: true
                gradient: Gradient {
                    GradientStop { position: 0.0; color: CivicTheme.heroTop }
                    GradientStop { position: 1.0; color: CivicTheme.heroBottom }
                }
                Image {
                    anchors.fill: parent
                    source: "../assets/civic-community-illustration.png"
                    fillMode: Image.PreserveAspectCrop
                    opacity: 0.42
                    asynchronous: true
                    mipmap: true
                }
                ColumnLayout {
                    anchors.left: parent.left; anchors.right: parent.right; anchors.bottom: parent.bottom
                    anchors.margins: 14
                    spacing: 4
                    Text {
                        text: "CITIZEN WORKSPACE"
                        color: "#FFE38A"
                        font.pixelSize: 10; font.weight: Font.Bold; font.letterSpacing: 1.0
                    }
                    Text {
                        Layout.fillWidth: true
                        text: "One calm space for services, health, documents & voice."
                        color: "#FFFFFF"
                        font.pixelSize: Math.round(15 * CivicTheme.fontScale)
                        font.weight: Font.Bold
                        wrapMode: Text.WordWrap
                    }
                }
            }

            GlassSurface {
                Layout.fillWidth: true
                implicitHeight: formCol.implicitHeight + 32

                ColumnLayout {
                    id: formCol
                    anchors.fill: parent
                    anchors.margins: 16
                    spacing: 12

                    RowLayout {
                        Layout.fillWidth: true
                        ColumnLayout {
                            Layout.fillWidth: true
                            spacing: 2
                            Text {
                                text: root.registerMode ? "Create your account" : "Welcome back"
                                color: CivicTheme.textPrimary
                                font.pixelSize: Math.round(21 * CivicTheme.fontScale)
                                font.bold: true
                            }
                            Text {
                                Layout.fillWidth: true
                                text: root.statusMessage
                                color: CivicTheme.textSecondary
                                font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                                wrapMode: Text.WordWrap
                            }
                        }
                    }

                    StatusChip {
                        text: root.backendStatus
                        tone: root.backendStatus.indexOf("Connected") === 0 ? CivicTheme.success : CivicTheme.warning
                    }

                    CivicTextField {
                        id: nameField
                        visible: root.registerMode
                        Layout.fillWidth: true
                        label: "Full name"
                        placeholderText: "Your full name"
                    }

                    CivicTextField {
                        id: emailField
                        Layout.fillWidth: true
                        label: "Email address"
                        placeholderText: "you@example.com"
                        errorText: root.emailError
                        inputMethodHints: Qt.ImhEmailCharactersOnly | Qt.ImhNoAutoUppercase
                        validator: RegularExpressionValidator { regularExpression: /^[^\s@]+@[^\s@]+\.[^\s@]+$/ }
                        onFieldEdited: root.emailError = ""
                    }

                    CivicTextField {
                        id: passwordField
                        Layout.fillWidth: true
                        label: "Password"
                        placeholderText: "At least 8 characters"
                        errorText: root.passError
                        echoMode: root.showPassword ? TextInput.Normal : TextInput.Password
                        inputMethodHints: Qt.ImhNoPredictiveText
                        onFieldEdited: root.passError = ""
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        CheckBox {
                            text: "Keep me signed in"
                            checked: root.rememberMe
                            onToggled: root.rememberMe = checked
                            contentItem: Text {
                                text: parent.text
                                color: CivicTheme.textSecondary
                                font.pixelSize: Math.round(12 * CivicTheme.fontScale)
                                leftPadding: parent.indicator.width + 6
                                verticalAlignment: Text.AlignVCenter
                            }
                        }
                        Item { Layout.fillWidth: true }
                        CivicButton {
                            compact: true
                            variant: "ghost"
                            text: root.showPassword ? "Hide pw" : "Show pw"
                            onClicked: root.showPassword = !root.showPassword
                        }
                    }

                    CivicButton {
                        Layout.fillWidth: true
                        Layout.minimumHeight: CivicTheme.primaryTouchHeight
                        variant: "yellow"
                        enabled: !root.busy
                        text: root.busy ? "Connecting…" : (root.registerMode ? "Create account  →" : "Sign in securely  →")
                        onClicked: {
                            root.emailError = ""
                            root.passError = ""
                            if (!emailField.acceptableInput || emailField.text.trim().length === 0) {
                                root.emailError = "Please enter a valid email address."
                                emailField.forceInputFocus()
                                return
                            }
                            if (passwordField.text.length < 8) {
                                root.passError = "Password must be at least 8 characters."
                                passwordField.forceInputFocus()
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
                    }

                    CivicButton {
                        Layout.fillWidth: true
                        variant: "secondary"
                        text: "Explore as guest (Restricted demo scope)"
                        onClicked: root.guestRequested()
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        CivicButton {
                            compact: true
                            variant: "ghost"
                            text: "Forgot password?"
                            onClicked: root.forgotPasswordRequested(emailField.text.trim())
                        }
                        Item { Layout.fillWidth: true }
                        CivicButton {
                            compact: true
                            variant: "ghost"
                            text: root.registerMode ? "Back to sign in" : "Create account"
                            onClicked: root.registerMode = !root.registerMode
                        }
                    }
                }
            }

            CivicButton {
                Layout.alignment: Qt.AlignHCenter
                compact: true
                variant: "ghost"
                text: root.showServerConfig ? "Hide backend URL settings" : "Configure HTTPS backend URL"
                onClicked: root.showServerConfig = !root.showServerConfig
            }

            GlassSurface {
                visible: root.showServerConfig
                subtle: true
                Layout.fillWidth: true
                implicitHeight: srvCol.implicitHeight + 28
                ColumnLayout {
                    id: srvCol
                    anchors.fill: parent
                    anchors.margins: 14
                    spacing: 8
                    CivicTextField {
                        id: urlField
                        Layout.fillWidth: true
                        label: "HTTPS FastAPI Backend URL"
                        text: root.apiBaseUrl
                        placeholderText: "https://civicsense-access.vercel.app"
                    }
                    CivicButton {
                        Layout.fillWidth: true
                        variant: "primary"
                        text: "Save & Check Connection"
                        onClicked: root.apiUrlChangedRequested(urlField.text)
                    }
                }
            }
        }
    }
}
