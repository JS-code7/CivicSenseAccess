# CivicSense Access — MynU-Inspired UI Component Library

| Component | Web Class / Function | Native Qt 6.12 QML Component |
|---|---|---|
| Ceramic Card | `.surface` (`#FFFCF7`, `20px` radius, cocoa shadow) | `GlassSurface.qml` |
| Button Variants | `.btn`, `.btn-primary`, `.btn-yellow`, `.btn-accent`, `.btn-danger`, `.btn-ghost` | `CivicButton.qml` |
| Form Input + Error | `.input`, `[aria-invalid="true"]`, `.err-summary` | `CivicTextField.qml` |
| Status Badge | `.pill`, `.pill-teal`, `.pill-warn`, `.pill-red`, `.pill-blue` | `StatusChip.qml` |
| Metric Strip | `.kpi-strip` / `.kpi-cell` (`tabular-nums`) | `HomeScreen.qml` 2×2 KPI tiles |
| Data Table + Split Inspector | `.data-table`, `.data-row`, `openInspector()` (380px drawer) | `GovernmentScreen.qml` / `EverydayScreen.qml` |
| Source / Demo Evidence Card | `.notice`, `copyTextWithFeedback()` | `SourceEvidenceCard.qml` |
| Command Palette | `openCommandPalette()` (`Ctrl+K` / `Cmd+K`, Recent, arrow keys) | `Main.qml` `quickSheet` Dialog |
| Guided 3-Step Wizard | `openJourneyWizard()` (`.wizard-bar`, Back/Next, confirm checkbox) | `GovernmentScreen.qml` wizard Dialog |
| Section / Screen Header | `.section-eyebrow`, `.section-title`, `.topbar` | `CivicHeader.qml`, `CivicSectionHeader.qml` |
| Empty / Loading States | `.empty-state`, `.skeleton` | `CivicEmptyState.qml`, `CivicLoadingState.qml` |
| Progress Bar | `.bar-track` / `.bar-fill` | `CivicProgressIndicator.qml` |
| Bottom Navigation | `.mobile-bottom-nav` (floating pill) | `CivicBottomNavigation.qml` |
| Confirmation Dialog | `openModal()` (focus save/restore) | `ConfirmActionDialog.qml` |
| Page-Burn Transition | `#pageBurnLayer` + `motion.js` | `PageBurnOverlay.qml` |
