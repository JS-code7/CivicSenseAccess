import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

/*
  CivicTextField — dark-mode-safe labeled input with focus ring & inline error text.
*/
ColumnLayout {
    id: root
    property string label: ""
    property string errorText: ""
    property alias text: field.text
    property alias placeholderText: field.placeholderText
    property alias echoMode: field.echoMode
    property alias inputMethodHints: field.inputMethodHints
    property alias validator: field.validator
    property alias acceptableInput: field.acceptableInput
    property alias activeFocusField: field.activeFocus
    property bool multiline: false
    signal accepted()
    signal fieldEdited()

    spacing: 5

    function forceInputFocus() {
        field.forceActiveFocus()
    }

    Text {
        visible: root.label !== ""
        text: root.label
        color: CivicTheme.textSecondary
        font.pixelSize: Math.round(12 * CivicTheme.fontScale)
        font.weight: Font.Bold
        Layout.fillWidth: true
    }

    TextField {
        id: field
        Layout.fillWidth: true
        Layout.minimumHeight: CivicTheme.minTouchHeight
        color: CivicTheme.textPrimary
        placeholderTextColor: CivicTheme.textMuted
        selectionColor: CivicTheme.accent
        selectedTextColor: CivicTheme.accentFg
        leftPadding: 14
        rightPadding: 14
        font.pixelSize: Math.round(14 * CivicTheme.fontScale)
        Accessible.name: root.label !== "" ? root.label : field.placeholderText

        onAccepted: root.accepted()
        onTextEdited: root.fieldEdited()

        background: Rectangle {
            radius: CivicTheme.radiusControl
            color: CivicTheme.surface
            border.width: field.activeFocus || root.errorText !== "" || CivicTheme.surfaceMode === "high_contrast" ? 2 : 1.5
            border.color: root.errorText !== "" ? CivicTheme.danger
                        : field.activeFocus ? CivicTheme.focusRing
                        : CivicTheme.borderStrong
            Behavior on border.color { ColorAnimation { duration: CivicTheme.animMs > 0 ? 140 : 0 } }
        }
    }

    Text {
        visible: root.errorText !== ""
        text: root.errorText
        color: CivicTheme.danger
        font.pixelSize: Math.round(11 * CivicTheme.fontScale)
        font.weight: Font.DemiBold
        wrapMode: Text.WordWrap
        Layout.fillWidth: true
    }
}
