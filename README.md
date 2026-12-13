[English](README.md) | [简体中文](README_CN.md)

# Iron & Steam: Naval Overhaul `[Early Demo v0.2.10]`

[![Steam Workshop](https://img.shields.io/badge/Steam%20Workshop-3726415174-1b2838?logo=steam)](https://steamcommunity.com/sharedfiles/filedetails/?id=3726415174)
[![Victoria 3](https://img.shields.io/badge/Victoria%203-1.15.*-blue)](https://store.steampowered.com/app/529340)
[![Multiplayer](https://img.shields.io/badge/Multiplayer-Synchronized-brightgreen)](#version-info)

> **⚠️ Early Demo Notice (`v0.2.10`):** Currently in early playable demo stage. Core naval combat changes, the 10-slot ship designer, related events, and companion mod integration are implemented while long-campaign pacing continues to be tuned. Bug reports and balance feedback are welcome.

**Iron & Steam: Naval Overhaul** is a naval warfare overhaul for **Victoria 3 (`1.15.*`)** covering naval detection, engagement battle size, ship design, convoy raiding, blockades, and naval AI.

**Load Order:** Recommended after framework mods (such as Community Mod Framework) and before total conversions. Compatible with **[Naval Treaty Expanded](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)** and **[Mare Nostrum: Maritime Sovereignty](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)** in any load order.

---

## Open Source & Feedback

- **GitHub Repository**: <https://github.com/NoFires/victoria3-naval-overhaul>
- Issues, balance feedback, and Pull Requests are welcome (includes `sim_overhaul.py --assert-mode` for contributor checks).

---

## Compatibility

- Uses `INJECT:` / `TRY_INJECT:` and targeted `REPLACE:` for naval laws, naval missions, AI strategies, and the naval battle size formula.
- Modifies base ship type definitions, modification slots, veterancy levels, and `gui/ship_designer_popup.gui`; conflicts with other mods that rework the Ship Designer UI or replace all vanilla ship types.
- No hard dependencies on **[Naval Treaty Expanded](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)** or **[Mare Nostrum: Maritime Sovereignty](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)**; cross-mod interactions activate automatically when loaded together.

---

## Current Features (`v0.2.10`)

### Naval Detection & Battle Size
- Both fleet sizes, detection and visibility affect deployment. The reconnaissance factor ranges from 0.65 to 1.5.
- With an admiral and at least 30 available ships per side, professional navies gain a deployment bonus based on the smaller share of line ships or screens. The bonus starts above 10% and reaches +20% of base deployment when each group makes up at least 30% of available ships. Destroyers and torpedo boat destroyers now count as screens. Pure battleship fleets receive no coordination bonus.
- Rebalances naval mission modifiers: escort, patrol, and interception focus on reconnaissance, while convoy raiding favors stealth and strike efficiency.
- Adjusts ship veterancy progression so veteran fleets gain stronger resilience, readiness recovery, and spotting.

### 10-Slot Ship Designer & Fleet Counters
- Expands the Ship Designer to **6 core slots** (Hull, Armor, Main Guns, Secondary Armament, Propulsion, Range) + **4 tactical slots** (Fire Control & Recon, Survivability & Damage Control, Special Armament / AA / ASW, Endurance & Operations), with template counter-stat previews and padlock badges on unresearched core modules.
- Adds early-to-late hull and secondary upgrades plus **19 tactical utility modules**: Copper Sheathing, Armored Ram Bow, Armored Conning Tower, Underway Replenishment, Fire Control Radar, Scouting Seaplane, Sonar Suite, AA Director, Damage Control, Torpedo Tubes, Autoloaders, Dazzle Camo, Submarine Snorkel, Hydrophone Array, Reinforced Magazine, Extra Bunkers, Minesweeping Gear, Treaty-Light Scantlings, and Wireless Hydrography.
- High-tier modules carry visibility, supply, or strategic goods (`radios`, `oil`, `rubber`) tradeoffs rather than pure upgrades.
- Establishes clear ship-class counters (**Capital Ships ↔ Submarines / Torpedo Craft ↔ Screening Destroyers ↔ Rapid-Fire Light Cruisers**) with ready-to-use **default blueprints** for all 22 ship types.

### Strategic Naval Warfare & AI Adaptation
- Increases the economic and supply impact of naval blockades, coastal bombardment, and convoy raiding.
- Reworks naval laws (`Merchant Navy`, `Jeune École`, `Professional Navy`, `Diplomatic Navy`), adds custom naval battle conditions, updates the coastal-rival Naval Arms Race journal (rivalry banner, decree cards, and victory/defeat/détente outcomes), and adds 1836–1936 naval events.
- Raises AI ship-design complexity limits, weights module choices by budget, fiscal strain, military wages, and market goods availability, and anchors major battle fleets in home waters during peacetime while deploying lighter squadrons overseas.

### Mod Synergy
- **With [Naval Treaty Expanded](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)**: Tonnage caps on capital ships and cruisers create a tradeoff between ship quality and fleet size, unlocking **Treaty-Light Scantlings** (including Coastal Defense Ships, Seaplane Tenders, and Carriers), while over-limit or sanctioned AI navies pause new treaty-counted warship keels and treaty-exempt destroyers and submarines serve as asymmetric counters.
- **With [Mare Nostrum: Maritime Sovereignty](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)**: Holding sovereign primary arteries sustains wartime fleet morale and unlocks Tier 2–3 oceanic hegemony bonuses (disabled while mothballed or under Council Isolation Sanctions), **Wireless Hydrography** aids sea-lane spotting, and Submarine Protocols and sea corridors affect battle conditions.

---

## Version Info

- **Current Version**: `v0.2.10` (Early Demo)
- **Supported Languages**: English, 简体中文
- **Multiplayer**: Synchronized
- **Game Version**: Victoria 3 **`1.15.*`** (updated for `1.15.3`)
- **Steam Workshop**: <https://steamcommunity.com/sharedfiles/filedetails/?id=3726415174>
- **GitHub Repository**: <https://github.com/NoFires/victoria3-naval-overhaul>
