import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

/*
  CivicLoadingState — lightweight themed busy indicator card for async actions.
*/
GlassSurface {
    id: root
    property string message: "Loading…"
    Layout.fillWidth: true
    implicitHeight: row.implicitHeight + 28
    Accessible.name: root.message

    RowLayout {
        id: row
        anchors.centerIn: parent
        spacing: 12

        BusyIndicator {
            running: root.visible
            implicitWidth: 26
            implicitHeight: 26
        }
        Text {
            text: root.message
            color: CivicTheme.textSecondary
            font.pixelSize: Math.round(13 * CivicTheme.fontScale)
            font.weight: Font.DemiBold
        }
    }
}
