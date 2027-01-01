import QtQuick
import QtQuick.Controls

/*
  CivicProgressIndicator — accessible themed linear progress bar.
*/
ProgressBar {
    id: bar
    property color fillColor: CivicTheme.teal
    property int barHeight: 7

    from: 0
    to: 100
    Accessible.name: Math.round((value - from) / Math.max(1, to - from) * 100) + "% complete"

    background: Rectangle {
        implicitHeight: bar.barHeight
        radius: bar.barHeight / 2
        color: CivicTheme.surfaceSecondary
    }
    contentItem: Item {
        Rectangle {
            width: parent.width * Math.max(0, Math.min(1, (bar.value - bar.from) / Math.max(0.001, bar.to - bar.from)))
            height: parent.height
            radius: bar.barHeight / 2
            color: bar.fillColor
            Behavior on width { NumberAnimation { duration: CivicTheme.animMs } }
        }
    }
}
