# Claude handoff — Kenrori Skyfarer Assistant

## Objective
Audit, stabilize and refactor the imported **v3.5.0 userscript snapshot**, prioritizing real working GBF functionality over version increases or concept imagery. This is **not** a production-verified release.

## Starting point
- Main userscript: `Kenrori-Skyfarer-Assistant.user.js` (single file, ~856 KB, 8,873 lines).
- Version declared in header: `3.5.0`.
- Original SHA-256: `fd864470574eb6436633dd5bd64c224c778b6222f5b8d0c1400ed67159711c3a`.
- Original Git blob SHA: `118c6434297cb06b16f277abe1a04d10752a3a3f`.
- The file includes **GM storage**, Battle Macros, Assistant, HUD and UI implementation. Large embedded asset strings increase size.
- Offline/UI test reports are historical and limited; there has **not** been full hands-on testing in GBF in Brave + Tampermonkey.

## User priorities
1. **One unified UI:** a compact HUD + one main Assistant panel, with Farm configuration inside it. No need to hide/close one window to access another.
2. **HUD:** show pinned *Weapon/Item* farm quantities versus goals (for example `3/5`, `26/100`); raid count small/optional. Modes Mini / Compact / Expanded. Always easy to pause, stop, and open details.
3. **PC and Android:** Brave + Tampermonkey on PC; Firefox, Brave and SkyLeap used on Android (userscript support differs). Avoid blocking the game controls or clipping forms.
4. **Background behavior:** diagnose timer throttling, tab freezing and watchdog false positives when switching to other fullscreen/borderless games. Never claim the browser can be forced to run while suspended.
5. Preserve modules: Battle Macro, Quest/Host Raid, Sandbox, Raid Finder, Unite and Fight, Boss Academy, Grid/Team/Class/Summon, Build Advisor, Damage Lab, Farm Planner, Eternals/Evokers, wiki/database, backup.
6. Vietnamese UI/explanations; retain official **English/Japanese** names for entities. **Do not translate weapon names.**
7. Visual: clean GBF-inspired sky/navy/gold UI, understated small Bahamut emblem. Avoid excessive ornament, giant logos, tall HUD, or oversized raid counters.

## Code audit before major changes
- Identify code that actually runs vs. placeholders and mock/manual inputs.
- Map roots, event listeners, startup ordering, iframe and Shadow DOM ownership, shared state, storage keys, and life-cycle cleanup.
- Validate transitions between battle HUD, Assistant, Farm settings; investigate double instances and stale readiness signals.
- Inventory dangerous global patches and compatibility risks (visibility API / timers / RAF / keepalive / reload).
- Verify stop/pause behavior, safety monitors, error handling, deduplication, storage migrations and backup/restore.
- Keep third-party credentials/private account data out of Git and diagnostics. Do not commit live tokens.
- Verify image and asset provenance before distributing imagery.

## Development workflow
- Keep `main` at the initial snapshot until tested improvements are reviewed.
- Work on `develop` or feature branches. Propose focused pull requests and record changes.
- Run `node --check Kenrori-Skyfarer-Assistant.user.js` and add repeatable unit/integration smoke tests before modifying farm behavior.
- Test UI on 390px and >=1280px viewports with Chromium/Playwright when available. DOM simulations are not equivalent to actual game tests.
- Document procedures for checking Brave + Tampermonkey in GBF. Preserve a known-working script backup and never run simultaneous controllers.
- Label each feature precisely as tested in browser, tested in game, inferred, or unverified. Do not invent completion, drop rates, metadata, or test results.
- Never automatically deploy to Greasy Fork or release to users without explicit go-ahead.

## Definition of done for next milestone
- HUD and unified panel work without duplicate overlays, clashing controls or lost form data.
- Weapon/Item goals display provenance (loot since reset vs declared initial inventory), and do not count unseen drops.
- Verified data migration and backup restore; no regressions in current farm flows.
- Repeatable tests in repo, changelog, screenshots of *actual rendered UI*, and documented manual tests in GBF.

Please start with a **written audit report**, risk ranking, architecture map, and test plan; then implement fixes incrementally.
