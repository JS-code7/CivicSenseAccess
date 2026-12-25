import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import CivicSense

ScrollView {
    signal openEmergency()
    signal openEeg()
    property string allergyResult: ""

    ColumnLayout {
        width: parent.width - 32
        x: 16
        spacing: 12

        Text {
            text: "Health & Care Coordination"
            color: CivicTheme.textPrimary
            font.pixelSize: Math.round(18 * CivicTheme.fontScale)
            font.weight: Font.Bold
        }
        StatusChip { text: "Non-diagnostic • Local records only"; tone: CivicTheme.warning }

        Rectangle {
            Layout.fillWidth: true
            implicitHeight: allergyCol.implicitHeight + 28
            radius: CivicTheme.radiusCard
            color: CivicTheme.surface
            border.width: 1
            border.color: CivicTheme.border
            ColumnLayout {
                id: allergyCol
                anchors.fill: parent
                anchors.margins: 14
                spacing: 8
                Text { text: "Allergy Ingredient Preflight"; color: CivicTheme.textPrimary; font.weight: Font.DemiBold }
                TextField { id: ingField; Layout.fillWidth: true; placeholderText: "Paste package ingredients..." }
                TextField { id: algField; Layout.fillWidth: true; text: "peanut, milk" }
                Button {
                    Layout.fillWidth: true
                    Layout.minimumHeight: CivicTheme.minTouchHeight
                    text: "Check Label Text"
                    onClicked: {
                        var res = civicBridge.checkAllergy(ingField.text, algField.text)
                        allergyResult = res.verdict + " — " + res.disclaimer
                    }
                }
                Text {
                    Layout.fillWidth: true
                    visible: allergyResult !== ""
                    wrapMode: Text.WordWrap
                    color: CivicTheme.textSecondary
                    text: allergyResult
                }
            }
        }
        Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "Emergency Plan (SOS)"; onClicked: openEmergency() }
        Button { Layout.fillWidth: true; Layout.minimumHeight: CivicTheme.minTouchHeight; text: "EEG Research Demo (Simulation)"; onClicked: openEeg() }
    }
}
