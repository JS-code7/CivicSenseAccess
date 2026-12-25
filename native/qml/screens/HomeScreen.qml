import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import CivicSense

ScrollView {
    signal openAsk()
    signal navigateTab(int idx)
    signal openAac()
    signal openEmergency()

    ColumnLayout {
        width: parent.width - 32
        x: 16
        spacing: 14

        Item { height: 6 }
        GlassSurface {
            Layout.fillWidth: true
            implicitHeight: heroCol.implicitHeight + 32
            ColumnLayout {
                id: heroCol
                anchors.fill: parent
                anchors.margins: 16
                spacing: 10
                StatusChip { text: "Six engines • One journey"; tone: CivicTheme.teal }
                Text {
                    Layout.fillWidth: true
                    text: "How can CivicSense help today?"
                    wrapMode: Text.WordWrap
                    color: CivicTheme.textPrimary
                    font.pixelSize: Math.round(20 * CivicTheme.fontScale)
                    font.weight: Font.Bold
                }
                Button {
                    Layout.fillWidth: true
                    Layout.minimumHeight: CivicTheme.primaryTouchHeight
                    text: "Ask CivicSense (Text / Voice)"
                    onClicked: openAsk()
                }
            }
        }

        RowLayout {
            Layout.fillWidth: true
            spacing: 10
            Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "Health"; onClicked: navigateTab(1) }
            Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "Government"; onClicked: navigateTab(2) }
            Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "Everyday"; onClicked: navigateTab(3) }
        }

        GlassSurface {
            Layout.fillWidth: true
            implicitHeight: quickCol.implicitHeight + 28
            ColumnLayout {
                id: quickCol
                anchors.fill: parent
                anchors.margins: 14
                spacing: 8
                Text {
                    text: "Quick Inclusive Actions"
                    color: CivicTheme.textPrimary
                    font.pixelSize: Math.round(15 * CivicTheme.fontScale)
                    font.weight: Font.DemiBold
                }
                Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "AAC Phrase Board"; onClicked: openAac() }
                Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "Emergency Plan (tel:112)"; onClicked: openEmergency() }
            }
        }
        Item { height: 12 }
    }
}
