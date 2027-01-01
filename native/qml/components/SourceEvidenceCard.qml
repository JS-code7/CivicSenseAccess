import QtQuick
import QtQuick.Layouts

GlassSurface {
    id: card
    property string sourceId: ""
    property string title: ""
    property string excerpt: ""
    property string freshness: "DEMO_PACK"
    width: parent ? parent.width : 320
    implicitHeight: col.implicitHeight + 28

    // Crisp left accent bar matching web .notice aesthetic
    Rectangle {
        anchors.left: parent.left
        anchors.top: parent.top
        anchors.bottom: parent.bottom
        width: 4
        color: card.freshness === "OFFICIAL" ? CivicTheme.success
             : card.freshness === "LOCAL" ? CivicTheme.blue
             : CivicTheme.warning
    }

    ColumnLayout {
        id: col
        anchors.fill: parent
        anchors.leftMargin: 18
        anchors.rightMargin: 14
        anchors.topMargin: 14
        anchors.bottomMargin: 14
        spacing: 7

        RowLayout {
            Layout.fillWidth: true
            StatusChip { text: card.sourceId; tone: CivicTheme.primary }
            Item { Layout.fillWidth: true }
            StatusChip {
                text: card.freshness
                tone: card.freshness === "OFFICIAL" ? CivicTheme.success : CivicTheme.warning
            }
        }
        Text {
            Layout.fillWidth: true
            text: card.title
            wrapMode: Text.WordWrap
            color: CivicTheme.textPrimary
            font.pixelSize: Math.round(14 * CivicTheme.fontScale)
            font.weight: Font.Bold
        }
        Text {
            Layout.fillWidth: true
            text: card.excerpt
            wrapMode: Text.WordWrap
            color: CivicTheme.textSecondary
            font.pixelSize: Math.round(12 * CivicTheme.fontScale)
            lineHeight: 1.3
        }
    }
}
