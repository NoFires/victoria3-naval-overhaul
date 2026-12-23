[English](CHANGELOG.md) | [简体中文](CHANGELOG_CN.md)

# Changelog — Iron & Steam: Naval Overhaul

## [v0.3.1] - 2026-12-23

### Fixed
- Replaced the four MILITARY_FORMATION_COMMAND_LIMIT_NO_COMMANDER define reads in naval_battle_size with the vanilla literal 20 so mods that lower that global define (such as Officer Class: General Staff) no longer cap uncommanded or junior-officer fleets down to 5 ships in naval battles. Behavior without such mods is unchanged.

## [v0.3.0] - 2026-12-20

### Added
- Added Arms Race tactical counter-orders (Torpedo Raid vs. Destroyer Escort), a two-stage debt crisis review chain (35% / 50% credit utilization), rival reconstruction rematch triggers, and Home/Overseas Estimates spending decisions.
- Added new dockyard and port industrial production methods (sail/steam mail, warship refit berths, merchant/wooden/steam shipyard specializations) and causal event chains driven by deliveries, battle results, and conflicts.
- Extended AI shared-design retirement protection (`overhaul_can_retire_ship_class`) to all 15 obsolete-capable ship classes with persistent monthly `ship_transfer` buyer tracking and chained resale support (A→B→C), verified live on a 1908.1.1 save past the prior 1908.7.18 expiry crash.

### Changed
- Rebalanced reconnaissance and stealth ship modifications: replaced vanilla Searchlights (`+10` detection, `+6` visibility, `-30%` foul-weather accuracy penalty; removed `+50%` multiplier) and Camouflage (`-22%` visibility, `-6%` incoming accuracy), differentiating Catapult Seaplanes (`+28` detection), Fire Control Radar (`+22` / `-45%` foul-weather penalty), Active Sonar (`+20` / `+2` visibility), Passive Hydrophones (`+14` / zero exposure), Dazzle Camouflage (`-10%` incoming accuracy, `-15%` crit), Minesweeping Gear (`+4` detection), and ASW Depth Charges (`+8` detection); added live visibility readouts to the designer condition report.
- Embedded the Supply Ship Yard cap panel natively inside Construction → Ships as a collapsible row (Auto 1.5× / Lean 1× / Lock Current with full demand breakdown); restricted Arms Race battle progress to the locked rival, removed defeat goods-cost discounts, and aligned designer treaty tonnage and blue-water previews.

### Fixed
- Fixed vanilla 1.15.3 Simplified Chinese/English naval battle ship-count header errors, added a fallback Merchant Navy law repair for legacy coastal AI countries lacking an active navy model, and added multiplayer sync/observer-safety tests.

## [v0.2.11] - 2026-12-15

### Changed
- Added an explicit hover tooltip to the Escalator Safeguard badge inside the Naval Arms Race widget showing the active +20% legal tonnage ceiling, and aligned Ship Designer and Arms Race UI styling.
- Refined English and Chinese localization across supply-ship cap and arms-race tooltips.

### Fixed
- Hardened observer-mode state handling and numeric alignment on the Supply Ship Cap construction-panel control.

## [v0.2.10] - 2026-12-13

### Changed
- Major naval powers now favor projecting their main battle fleets in home waters during peacetime while deploying lighter squadrons to overseas stations.
- Over-limit or sanctioned AI navies now halt new treaty-counted capital ship, carrier, and cruiser construction in peacetime, synchronized with Naval Treaty Expanded in any load order, with carrier construction weights aligned across naval doctrines.
- Polished English and Chinese naval terminology across events, ship modifications, and fleet supply tooltips, refined six Chinese ship class names, and refreshed the Victorian cover artwork.

### Fixed
- Fixed edge-case rival and sea-zone checks in Naval Arms Race journal directives when a rival or claim changes.

## [v0.2.9] - 2026-12-13

### Changed
- With an admiral and at least 30 available ships per side, professional navies gain a deployment bonus based on the smaller share of line ships or screens. The bonus starts above 10% and reaches +20% of base deployment when each group makes up at least 30% of available ships.
- Destroyers and torpedo boat destroyers now count as screens. Pure battleship fleets receive no coordination bonus.

### Fixed
- Squall lines and heavy swells now have consistent intensity in battle.

## [v0.2.8] - 2026-12-13

### Changed
- Professional navies favor a mixed battle fleet. With an admiral and at least 30 ships per side, fleets with at least 20% line ships and 20% cruiser screens gain 20% of their base deployment.
- Coastal defense, overseas operations and supply escort now have separate doctrine bonuses. Both fleet sizes now affect deployment.
- Ship designs now draw from 128 names with a year and a suffix when needed.

## [v0.2.7] - 2026-12-12

### Added
- Two new naval battle conditions: Destroyer Smoke Screen and Decisive Line-of-Battle Duel, both affected by Naval Treaty Expanded and Mare Nostrum when loaded.

### Changed
- Naval Arms Race progress is frozen while a country is under Naval Treaty isolation sanctions; the rival's bar gains a bonus while the opponent is isolated, and flagships now add arms race momentum.
- Design events use dynamic AI weights, and treaty-capped navies favor Treaty-Light Scantlings more.
- Naval Treaty Expanded compliance and carrier AI weights are mirrored in this mod, so AI behavior no longer depends on load order.
- AI module budgets shrink under isolation sanctions and grow during an arms race; AI builds more supply ships when holding two or more Mare Nostrum sea zones.

### Fixed
- Unresearched utility modules could still be selected in the Ship Designer. They now appear as locked cards.

## [v0.2.6] - 2026-12-12

### Added
- Full 3-mod soft-compatibility synergy with Mare Nostrum: Maritime Sovereignty and Naval Treaty Expanded (zero hard dependencies, arbitrary load order): added Treaty-Light Scantlings and Wireless Hydrography utility modules (also unlocked for Coastal Defense Ships, Seaplane Tenders, and Aircraft Carriers), unified Global Thalassocracy hegemony tiers with sovereign trade arteries while blocking mothballed/sanctioned pariahs from Tier 2-3 hegemony, and linked naval battle conditions to the Submarine Protocol and secured primary sea lanes.
- Added a non-spammy top-bar alert when trailing an active Naval Arms Race rival and an Escalator Safeguard status pill on the Naval Arms Race banner.
- Completed 100% bespoke Victorian oil painting event art coverage across all naval doctrine, transition, and design events (including Dreadnought Sea Trials, Victorian Royal Naval Drydock, Imperial Coaling Arteries, and Submarine Convoy Periscope), plus bespoke utility module icons and Arms Race rivalry banner artwork.

### Changed
- Upgraded AI hull, secondary, and 6 core utility ship-modification weights (Sonar, Hydrophone, Damage Control, Dazzle Camo, Snorkel, Reinforced Magazine) as well as all doctrine/transition events and Arms Race journal directives to react dynamically to treaty ceilings, submarine protocols, and maritime sovereignty corridors.
- Added a 90-day cooldown on Naval Arms Race battle-won progress surges to prevent skirmish snowballing, added hegemony tier descriptions, and polished player-facing localization prose across English and Simplified Chinese.

## [v0.2.5] - 2026-12-06

### Changed
- Recalibrated the Naval Treaty Expanded synergy tonnage cost divisor and qualitative ceilings inside the Ship Designer (capitals calibrated to 7200 HP / 420 Armor / 13500 Cost, heavy cruisers to 3900 HP / 315 Armor / 3600 Cost, with >16-inch and >8-inch caliber advisories) and synchronized the offline model in sim_overhaul.py.

### Fixed
- Fixed missing .Self in ShipTemplate type comparisons inside gui/ship_designer_popup.gui that caused inaccurate single-ship treaty tonnage displays and error.log spam.
- Fixed Naval Arms Race leading/trailing status localization scope using ROOT.GetCountry instead of JournalEntry.GetCountry.

## [v0.2.4] - 2026-12-04

### Changed
- Rebuilt the Naval Treaty Expanded synergy readout in the Ship Designer (gui/ship_designer_popup.gui, standalone-safe) to show live calculated single-ship treaty tonnage directly on the designer panel, with a unified itemized breakdown (Hull Class Base + Structural Durability + Armor Belt + Armament/Yard Cost) and live qualitative redline and main-gun caliber advisories (>16-inch capitals, >8-inch cruisers), removing naval power projection from treaty accounting.
- Modularized hull and secondary ship modifications, doctrine/transition events, and ships/arms-race localization files; upgraded Naval Arms Race journal widgets with rich FancyTooltips and synchronized sim_overhaul.py tonnage modeling and regression assertions with the updated formula.

## [v0.2.3] - 2026-12-01

### Added
- Victoria 3 1.15.3 compatibility: merged vanilla 1.15.3 ship balance updates (Monitor pre-dreadnought obsolescence, Early Troop Ship hardwood 230 to 210, Troop Ship carrying capacity 1.25 to 2 and +0.25 naval invasion efficiency, Protected/Armored Cruiser modification cost fix) and replaced all 29 newly tech-locked default modifications so every ship blueprint works cleanly out of the box.
- Added 5 early- and transition-era ship modifications (Shell-Gun Broadsides, Rifled Secondary Batteries, Copper Sheathing, Armored Ram Bow, and Armored Conning Tower) with differentiated icons across the 1836-1875 progression.
- Added 3 early-to-mid-era flavor events (Shell-Gun Trials, Overseas Coaling Stations, and Ramming vs. Rifled Broadsides) plus naval battle environment graphics assets eliminating missing battle-condition asset errors.
- Added Victorian Naval Arms Race journal widgets featuring a head-to-head ruler rivalry banner with live combat fleet power and two-column paper decree cards, plus an honorable Detente resolution when relations recover during naval restraint.

### Changed
- Ship Designer UI now displays live template counter stats, semantic empty-slot labels, and dimmed/padlocked states on core modifications whose unlocking technology has not yet been researched.
- Reworked Naval Arms Race to lock onto a coastal rival, measure combat fleet power projection (excluding unarmed supply/troop ships), add a 50% midpoint marker and red/green glow to the rivalry bar, and support bidirectional victory, defeat, and detente outcomes.
- Rebalanced under-tuned naval event and journal modifiers (Radar Breakthrough, Construction Boom, Victory Morale, and Flagship Triumph) and tightened era tech gates on Extra Bunkers, Underway Replenishment, and Sonar Suite.

### Fixed
- Fixed an interest group scope error in the Submarine Raiding event and balanced event choices and illustrations.

## [v0.2.2] - 2026-11-30

### Fixed
- Fixed fleets getting permanently stuck around ~95% hull hit points ("Repairing" with an empty shipyard queue and unable to move) and decimal max HP caused by Victoria 3 1.15.1's unimplemented `ship_hit_points_max_mult` engine bug.
- Replaced all 4 shared hull modifications with 4 displacement-tiered hull groups (Light / Medium / Heavy / Capital — 16 modules total) using pure non-negative integer `ship_hit_points_max_add` and displacement-scaled construction goods, re-baselining all 21 combat ship types to clean integer HP values.
- Added an automatic temporary save-compatibility layer (`99_legacy_hull_compat.txt`) so existing saves load cleanly without errors and immediately unstick affected fleets on reload.
- Added regression assertions in `sim_overhaul.py` banning `ship_*_max_mult`, negative `ship_hit_points_max_add`, and non-integer ship HP combinations.

## [v0.2.1] - 2026-11-22

### Fixed
- Ship Designer: module icons in the left panel were partially clipped; modification slot heights now fit the 1/2/3-row module grids again.

## [v0.2.0] - 2026-11-21

### Added
- **Naval arms race journal**: active-race modifiers, a 5-year timeout with cooldown, status lines for leading / trailing / wartime, a map mode with rival stripes, and a diplomatic inquiry button.
- **Events**: sail-to-ironclad transition, submarine raiding and convoy reform, fire-control and radar breakthrough, naval aviation trials, and a flagship victory triumph.
- **Naval battle conditions**: night action, sudden squall, submarine ambush waters, heavy swell, clear horizon.
- **Underway Replenishment Gear** utility module for all hull types.

### Changed
- Ship veterancy now uses `REPLACE:` entries in our own file instead of overriding the vanilla file, for better mod compatibility.
- AI keeps utility slots in peacetime (`SHIP_DESIGN_UTILITY_MOD_MIN_SCORE` 1.65 -> 1.125).
- Offline simulator treats torpedo craft as treaty-exempt, matching Naval Treaty Expanded.

### Fixed
- Battle condition triggers now use `scope:attacker` / `scope:defender`.
- Ship designer hull modifier display null context.

## [v0.1.1] - 2026-11-14

### Fixed
- **AI Naval Construction & Strategy Injection (`common/ai_strategies/zz_naval_overhaul_strategy.txt`)**: Restored Vanilla base `max_ship_design_complexity` (`10 + country_rank - 4`) and all 7 `ai_ship_category_*` weights inside `INJECT:ai_strategy_default` so `INJECT:` no longer drops Vanilla baseline categories or complexity capacity.
- **Ship Designer Popup Null Safety (`gui/ship_designer_popup.gui`)**: Restored `datacontext = "[ShipType.GetModifier]"` on the hull base modifier display so inspecting/opening a hull without an active `ShipTemplate` no longer logs null-datacontext GUI errors.
- **Metadata ID**: Populated `"id" : "iron_and_steam_naval_overhaul"` in `.metadata/metadata.json`.

### Changed & Improved
- **Fiscal, Wage & Doctrine-Aware AI Ship Design (`common/script_values/zz_naval_overhaul_script_values.txt`, `common/defines/01_naval_overhaul_defines.txt`, `common/ship_modifications/`)**:
  - Added `ship_mod_budget_high_mult`, `ship_mod_budget_mid_mult`, and `ship_mod_budget_low_mult` driven by `military_wage_level`, `scaled_debt`, `in_default`, `is_at_war`, `country_rank`, and diplomatic strategy.
  - Widened `SHIP_DESIGN_MODIFICATION_RANDOM_FACTOR` (`0.25 -> 0.65`), calibrated `SHIP_CONSTRUCTION_COST_MODIFICATION_LEVEL_FACTOR` (`1.028 -> 1.042`), and tightened market price rejection (`1.45`) so AI navies build varied, budget-appropriate ship designs instead of uniformly maxing every slot.
  - Calibrated `max_ship_design_complexity` offset (`+6`, min `8`) with law/wage/debt modifiers.
- **Naval Treaty Expanded Synergy**:
  - Added `ship_power_projection_add` scaling on offensive ship modifications so heavy armaments directly affect NTE treaty tonnage.
  - Added treaty-aware freeze/pause handling in `je_naval_arms_race` (`common/journal_entries/01_naval_arms_race_je.txt`) when a country enters the Global Naval Limitation Treaty or Naval Holiday.
- **Offline Simulation & Validation (`sim_overhaul.py`)**: Aligned `--assert-mode` complexity checks with the calibrated `+6` baseline and verified all 22 ship types, 295 modifications, and 10 slots.
- **Documentation**: Synced `README.md` and added `README_CN.md` to match Steam Workshop `v0.1.1`.

## [v0.1.0] - 2026-11-14

### Added
- Initial Early Demo release of **Iron & Steam: Naval Overhaul** for Victoria 3 (`1.15.*`).
- Detection/visibility-scaled `REPLACE:naval_battle_size` (`0.35x`–`2.5x`), 10-slot Ship Designer (6 core + 4 tactical utility slots), 13 new utility modules, 4-pole counter matrix, rebalanced naval laws/missions/veterancy, and `sim_overhaul.py` regression suite.
