import QtQuick

/*
  Native Qt Quick cinematic page-burning / paper-dissolve transition.
  Uses a sweeping diagonal ember edge (char -> molten amber -> golden tip)
  plus gentle rising ember particles. Always respects reducedMotion / cinematicMode
  and should be bypassed for Emergency navigation.
*/
Item {
    id: root
    anchors.fill: parent
    visible: false
    z: 950

    property real progress: 0.0
    property string mode: CivicTheme.cinematicMode // full | balanced | reduced | off
    signal midpointReached()

    function trigger() {
        if (CivicTheme.reducedMotion || mode === "off" || mode === "reduced") {
            root.midpointReached()
            return
        }
        root.progress = 0.0
        root.visible = true
        burnSeq.restart()
    }

    SequentialAnimation {
        id: burnSeq
        ParallelAnimation {
            NumberAnimation {
                target: root
                property: "progress"
                from: 0.0
                to: 1.0
                duration: root.mode === "full" ? 600 : 440
                easing.type: Easing.InOutCubic
            }
            SequentialAnimation {
                PauseAnimation { duration: 150 }
                ScriptAction { script: root.midpointReached() }
            }
        }
        PropertyAction { target: root; property: "visible"; value: false }
    }

    // Sweeping charred parchment + golden ember edge
    Rectangle {
        id: sweepSheet
        width: parent.width * 1.9
        height: parent.height * 1.9
        rotation: -18
        x: (parent.width * 1.15) - (root.progress * parent.width * 2.55)
        y: -parent.height * 0.45
        opacity: root.progress < 0.85 ? 0.94 : Math.max(0, (1.0 - root.progress) / 0.15)

        gradient: Gradient {
            orientation: Gradient.Horizontal
            GradientStop { position: 0.00; color: "transparent" }
            GradientStop { position: 0.34; color: Qt.rgba(1.0, 0.89, 0.54, 0.95) }  // incandescent tip
            GradientStop { position: 0.40; color: Qt.rgba(1.0, 0.62, 0.18, 0.96) }  // golden ember
            GradientStop { position: 0.47; color: Qt.rgba(0.79, 0.36, 0.08, 0.95) } // molten amber
            GradientStop { position: 0.54; color: Qt.rgba(0.16, 0.09, 0.04, 0.92) } // charred umber
            GradientStop { position: 0.64; color: CivicTheme.background }
            GradientStop { position: 1.00; color: CivicTheme.background }
        }
    }

    // Controlled glowing ember particles (Full mode only)
    Repeater {
        model: root.mode === "full" ? 18 : 0
        delegate: Rectangle {
            readonly property real seedY: ((index * 67) % 100) / 100.0
            readonly property real jitter: ((index * 31) % 40) - 20
            readonly property real sz: 3 + (index % 4) * 1.8
            width: sz
            height: sz
            radius: sz / 2
            x: (root.width * (1.02 - root.progress * 1.18)) + jitter
            y: (root.height * seedY) - (root.progress * (40 + (index % 5) * 18))
            color: index % 2 === 0 ? "#FFE38A" : "#FF9F2E"
            opacity: root.visible ? Math.sin(root.progress * Math.PI) * 0.92 : 0.0
        }
    }
}
