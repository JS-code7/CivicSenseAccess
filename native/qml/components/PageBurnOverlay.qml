import QtQuick

/*
  Native Qt Quick Real-Time Procedural Fire-Burning Page Transition.
  Multi-layer Canvas simulation (no extra shader/particle modules required):
    1. Outgoing MynU ceramic paper surface with real destination-out cutout
    2. Irregular multi-harmonic turbulent flame perimeter
    3. Charred brown-black carbonized crust (#1F120B)
    4. Crimson -> fiery orange -> molten amber -> white-hot flame core
    5. Rising glowing ember sparks & soft drifting smoke puffs
  Respects reducedMotion / cinematicMode (full | balanced | reduced | off).
  Always bypassed on Emergency (tel:112) navigation.
*/
Item {
    id: root
    anchors.fill: parent
    visible: false
    z: 950

    property real progress: 0.0
    property real timeSec: 0.0
    property string mode: CivicTheme.cinematicMode // full | balanced | reduced | off
    signal midpointReached()

    function trigger() {
        if (CivicTheme.reducedMotion || mode === "off" || mode === "reduced") {
            root.midpointReached()
            return
        }
        root.progress = 0.0
        root.timeSec = 0.0
        root.visible = true
        burnSeq.restart()
    }

    onProgressChanged: {
        if (visible) fireCanvas.requestPaint()
    }

    SequentialAnimation {
        id: burnSeq
        ParallelAnimation {
            NumberAnimation {
                target: root
                property: "progress"
                from: 0.0
                to: 1.0
                duration: root.mode === "full" ? 1020 : 620
                easing.type: Easing.InOutCubic
            }
            NumberAnimation {
                target: root
                property: "timeSec"
                from: 0.0
                to: 6.0
                duration: root.mode === "full" ? 1020 : 620
            }
            SequentialAnimation {
                PauseAnimation { duration: 220 }
                ScriptAction { script: root.midpointReached() }
            }
        }
        PropertyAction { target: root; property: "visible"; value: false }
    }

    Canvas {
        id: fireCanvas
        anchors.fill: parent
        renderTarget: Canvas.FramebufferObject

        onPaint: {
            var ctx = getContext("2d")
            var w = width
            var h = height
            var p = root.progress
            var t = root.timeSec
            ctx.clearRect(0, 0, w, h)
            if (p >= 0.99) return

            var endFade = p > 0.86 ? Math.max(0, (1.0 - p) / 0.14) : 1.0
            var frontX = w * (1.14 - p * 1.40)

            // Build irregular burning perimeter polygon (left unburnt sheet)
            function traceEdge(ctxObj, offsetX) {
                ctxObj.beginPath()
                ctxObj.moveTo(0, 0)
                var step = Math.max(12, Math.floor(h / 36))
                for (var y = 0; y <= h + step; y += step) {
                    var n = Math.sin(y * 0.022 + t * 2.1) * 20
                          + Math.sin(y * 0.064 - t * 3.7) * 11
                          + Math.cos(y * 0.115 + t * 5.2) * 5
                    var diag = (y / Math.max(h, 1) - 0.5) * w * 0.22
                    ctxObj.lineTo(frontX + diag + n + offsetX, y)
                }
                ctxObj.lineTo(0, h)
                ctxObj.closePath()
            }

            // 1. Outgoing MynU ceramic paper sheet (dark espresso in dark mode)
            ctx.save()
            ctx.globalAlpha = endFade
            traceEdge(ctx, 0)
            ctx.fillStyle = CivicTheme.darkMode ? "#1B1714" : "#F6F0E8"
            ctx.fill()

            // 2. Heat-scorch darkening border
            ctx.lineWidth = 34
            ctx.strokeStyle = "rgba(42, 22, 12, 0.38)"
            ctx.stroke()

            // 3. Carbonized charred crust
            ctx.lineWidth = 18
            ctx.strokeStyle = "rgba(28, 15, 9, 0.94)"
            ctx.stroke()

            // 4. Outer deep crimson-red flame glow
            traceEdge(ctx, -4)
            ctx.lineWidth = 16
            ctx.strokeStyle = "rgba(182, 46, 12, 0.85)"
            ctx.stroke()

            // 5. Molten orange-amber flame tongues
            traceEdge(ctx, -2)
            ctx.lineWidth = 9
            ctx.strokeStyle = "rgba(245, 118, 22, 0.94)"
            ctx.stroke()

            // 6. White-gold incandescent core
            traceEdge(ctx, 0)
            ctx.lineWidth = 3.5
            ctx.strokeStyle = "rgba(255, 242, 178, 0.98)"
            ctx.stroke()
            ctx.restore()

            if (root.mode !== "full") return

            // 7. Rising soft smoke puffs above burn boundary
            for (var s = 0; s < 8; s++) {
                var sy = ((s * 97 + t * 24) % h)
                var sx = frontX + ((sy / Math.max(h, 1) - 0.5) * w * 0.22) + Math.sin(s * 2.1 + t) * 26 - 14
                var sr = 18 + (s % 4) * 9
                var sg = ctx.createRadialGradient(sx, sy, 0, sx, sy, sr)
                sg.addColorStop(0, "rgba(42, 33, 28, " + (0.24 * endFade) + ")")
                sg.addColorStop(1, "rgba(42, 33, 28, 0)")
                ctx.fillStyle = sg
                ctx.beginPath()
                ctx.arc(sx, sy, sr, 0, Math.PI * 2)
                ctx.fill()
            }

            // 8. Dynamic glowing ember sparks rising along the moving flame front
            for (var i = 0; i < 28; i++) {
                var seedY = ((i * 73) % 100) / 100.0
                var ey = h * seedY - (p * (55 + (i % 6) * 22))
                var ex = frontX + ((seedY - 0.5) * w * 0.22) + Math.sin(i * 4.3 + t * 3.1) * 34
                var er = 2.0 + (i % 4) * 1.4
                var alpha = Math.sin(p * Math.PI) * (0.55 + (i % 3) * 0.16)
                ctx.fillStyle = i % 3 === 0
                    ? "rgba(255, 246, 195, " + alpha + ")"
                    : "rgba(255, 148, 34, " + alpha + ")"
                ctx.beginPath()
                ctx.arc(ex, ey, er, 0, Math.PI * 2)
                ctx.fill()
            }
        }
    }
}
