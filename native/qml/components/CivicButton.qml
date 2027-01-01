import QtQuick
import QtQuick.Controls

/*
  CivicButton — reusable native button aligned with web .btn variants.
  Variants: primary | yellow | accent | secondary | danger | ghost
  Respects CivicTheme.minTouchHeight, focus ring, reduced motion, and high contrast.
*/
Button {
    id: btn
    property string variant: "secondary"
    property bool compact: false
    property bool fullWidth: false

    implicitHeight: compact ? 38 : CivicTheme.minTouchHeight
    implicitWidth: fullWidth && parent ? parent.width : Math.max(compact ? 64 : 96, btnText.implicitWidth + (compact ? 24 : 32))
    hoverEnabled: true
    focusPolicy: Qt.StrongFocus
    Accessible.role: Accessible.Button
    Accessible.name: btn.text

    readonly property color bgColor: {
        if (!btn.enabled) return CivicTheme.surfaceSecondary
        if (variant === "primary") return btn.down ? CivicTheme.primaryPressed : CivicTheme.primary
        if (variant === "yellow") return btn.down ? "#F0B429" : CivicTheme.yellow
        if (variant === "accent") return btn.down ? Qt.darker(CivicTheme.accent, 1.15) : CivicTheme.accent
        if (variant === "danger") return btn.down ? Qt.darker(CivicTheme.danger, 1.18) : CivicTheme.danger
        if (variant === "ghost") return btn.down ? CivicTheme.accentSoft : "transparent"
        return btn.down ? CivicTheme.surfaceSecondary : CivicTheme.surface
    }

    readonly property color fgColor: {
        if (!btn.enabled) return CivicTheme.textMuted
        if (variant === "primary") return CivicTheme.primaryFg
        if (variant === "yellow") return CivicTheme.navy
        if (variant === "accent") return CivicTheme.accentFg
        if (variant === "danger") return "#FFFFFF"
        if (variant === "ghost") return CivicTheme.primary
        return CivicTheme.textPrimary
    }

    readonly property color strokeColor: {
        if (btn.activeFocus) return CivicTheme.focusRing
        if (!btn.enabled) return CivicTheme.border
        if (variant === "yellow") return "#DDA019"
        if (variant === "primary" || variant === "accent" || variant === "danger") return "transparent"
        if (variant === "ghost") return "transparent"
        return CivicTheme.borderStrong
    }

    scale: (btn.down && !CivicTheme.reducedMotion) ? 0.975 : 1.0
    Behavior on scale { NumberAnimation { duration: CivicTheme.animMs > 0 ? 110 : 0; easing.type: Easing.OutCubic } }

    background: Rectangle {
        radius: compact ? 10 : CivicTheme.radiusControl
        color: btn.bgColor
        border.width: btn.activeFocus ? 2 : (CivicTheme.surfaceMode === "high_contrast" ? 2 : 1)
        border.color: btn.strokeColor
        opacity: btn.enabled ? 1.0 : 0.62

        Rectangle {
            visible: btn.variant === "yellow" && btn.enabled && CivicTheme.surfaceMode !== "high_contrast"
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.bottom: parent.bottom
            height: 3
            radius: parent.radius
            color: "#D99B16"
            opacity: 0.45
        }
    }

    contentItem: Text {
        id: btnText
        text: btn.text
        color: btn.fgColor
        font.pixelSize: Math.round((compact ? 12 : 14) * CivicTheme.fontScale)
        font.weight: Font.Bold
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter
        elide: Text.ElideRight
    }
}
