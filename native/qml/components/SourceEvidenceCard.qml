import QtQuick
import QtQuick.Layouts
import CivicSense

Rectangle {
    id: card
    property string sourceId: ""
    property string title: ""
    property string excerpt: ""
    property string freshness: "DEMO_PACK"
    width: parent ? parent.width : 320
    implicitHeight: col.implicitHeight + 28
    radius: CivicTheme.radiusCard
    color: CivicTheme.surface
    border.width: 1
    border.color: CivicTheme.border

    ColumnLayout {
        id: col
        anchors.fill: parent
        anchors.margins: 14
        spacing: 6

        RowLayout {
            Layout.fillWidth: true
            StatusChip { text: card.sourceId; tone: CivicTheme.navy }
            Item { Layout.fillWidth: true }
            StatusChip { text: card.freshness; tone: CivicTheme.warning }
        }
        Text {
            Layout.fillWidth: true
            text: card.title
            wrapMode: Text.WordWrap
            color: CivicTheme.textPrimary
            font.pixelSize: Math.round(14 * CivicTheme.fontScale)
            font.weight: Font.DemiBold
        }
        Text {
            Layout.fillWidth: true
            text: card.excerpt
            wrapMode: Text.WordWrap
            color: CivicTheme.textSecondary
            font.pixelSize: Math.round(13 * CivicTheme.fontScale)
        }
    }
}
