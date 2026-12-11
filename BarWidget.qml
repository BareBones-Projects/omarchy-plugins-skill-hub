// BareBones Projects | CULTURE BY CONCEPT
// Designed by: Justin Levesque-Welsch
// SPDX-FileCopyrightText: 2026 BareBones Projects
// SPDX-License-Identifier: MIT
// BareBones Projects, Designed by: Justin Levesque-Welsch
// Native Omarchy Quattro bar entry. Never opens a browser.
import QtQuick
import qs.Ui

BarWidget {
    id: root
    moduleName: "barebones.skill-hub"
    readonly property bool opened: panelLoader.item ? panelLoader.item.opened === true : false
    readonly property bool popoutSwitchClosing: panelLoader.item ? panelLoader.item.popoutSwitchClosing === true : false
    function open() { if (panelLoader.item) panelLoader.item.open() }
    function close() { if (panelLoader.item) panelLoader.item.close() }
    function toggle() { if (panelLoader.item) panelLoader.item.toggle() }
    function closeForPopoutSwitch() { if (panelLoader.item) panelLoader.item.closeForPopoutSwitch() }
    function injectPanel() {
        if (!panelLoader.item) return
        panelLoader.item.bar = root.bar
        panelLoader.item.anchorItem = button
        panelLoader.item.hostWidget = root
    }
    implicitWidth: button.implicitWidth
    implicitHeight: button.implicitHeight
    onBarChanged: injectPanel()
    Loader {
        id: panelLoader
        active: true
        source: Qt.resolvedUrl("Panel.qml")
        visible: false
        onLoaded: { root.injectPanel(); Qt.callLater(root.injectPanel) }
    }
    WidgetButton {
        id: button
        anchors.fill: parent
        bar: root.bar
        text: "[ SKILLS ]"
        tooltipText: "Skill Hub: Skills / MCP / System AI"
        onPressed: function(buttonCode) { if (buttonCode === Qt.LeftButton) root.toggle() }
    }
}
