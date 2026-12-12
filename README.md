[English](README.md) | [简体中文](README_CN.md)

# Iron & Steam: Naval Overhaul `[Early Demo v0.2.6]`

[![Steam Workshop](https://img.shields.io/badge/Steam%20Workshop-3726415174-1b2838?logo=steam)](https://steamcommunity.com/sharedfiles/filedetails/?id=3726415174)
[![Victoria 3](https://img.shields.io/badge/Victoria%203-1.15.*-blue)](https://store.steampowered.com/app/529340)
[![Multiplayer](https://img.shields.io/badge/Multiplayer-Synchronized-brightgreen)](#version-info)

> **⚠️ Early Demo (`v0.2.6`):** Active playable demo. Core naval combat, the 10-slot ship designer, 100% bespoke Victorian event art, tri-mod synergy with Naval Treaty Expanded & Mare Nostrum: Maritime Sovereignty, and automated numerical regression checks are live. Feedback and PRs welcome!

**Iron & Steam: Naval Overhaul** overhauls naval warfare for **Victoria 3 (`1.15.*`)**—reworking detection, battle size, ship design, convoy raiding, blockades, and maritime power projection so sea control carries genuine strategic weight.

**Load Order:** After framework mods (e.g. Community Mod Framework) and before total conversions. Compatible with **[Naval Treaty Expanded](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)** and **[Mare Nostrum: Maritime Sovereignty](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)** in any order.

---

## Open-Source Collaboration

Open source on GitHub—contributions on balance, 1836–1936 observer runs, flavor/UI, AI tuning, and compatibility patches are welcome:

- **GitHub**: <https://github.com/NoFires/victoria3-naval-overhaul> (includes `sim_overhaul.py --assert-mode` for one-command structure, tech-tree, and counter-matrix checks).

---

## Compatibility Notes

Uses additive injection (`INJECT:` / `TRY_INJECT:`) and targeted `REPLACE:` for naval laws, missions, AI strategies, and the battle-size formula.

- **[Naval Treaty Expanded](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)** & **[Mare Nostrum: Maritime Sovereignty](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)** — Official companion mods with zero-dependency soft integration.
- Modifies base ship types, modification slots, veterancy, and `gui/ship_designer_popup.gui`; incompatible with mods that rework the Ship Designer UI or wholesale replace vanilla ship types.

---

## Current Features (`v0.2.6 Demo`)

### Naval Detection & Battle Size Overhaul
- Scales **Naval Battle Size** by fleet **Detection / enemy Visibility** (`0.35x`–`2.5x`), stopping tiny detachments from stalling main battle fleets.
- Rebalances naval mission modifiers: escort, patrol, and interception reward reconnaissance; convoy raiding rewards stealth and strike power.
- Overhauls ship veterancy so veteran fleets gain meaningful resilience, readiness recovery, and reconnaissance.

### 10-Slot Ship Designer & 4-Pole Counter Loop
- Expands the Ship Designer to **6 core slots** (Hull, Armor, Main Guns, Secondary Armament, Propulsion, Range) + **4 tactical slots** (Fire Control & Recon, Survivability & Damage Control, Special Armament / AA / ASW, Endurance & Operations), with live counter previews and tech-lock padlock badges.
- Adds early-to-late hull/secondary modules plus **19 tactical utility modules**: Copper Sheathing, Armored Ram Bow, Armored Conning Tower, Underway Replenishment, Fire Control Radar, Scouting Seaplane, Sonar Suite, AA Director, Damage Control, Torpedo Tubes, Autoloaders, Dazzle Camo, Submarine Snorkel, Hydrophone Array, Reinforced Magazine, Extra Bunkers, Minesweeping Gear, Treaty-Light Scantlings, and Wireless Hydrography.
- Top-tier modules trade visibility, supply, or strategic goods (`radios`, `oil`, `rubber`), preventing mindless max-stat stacking.
- Delivers a **4-pole counter loop** (**Capital Ships ↔ Submarines / Torpedo Craft ↔ Screening Destroyers ↔ Rapid-Fire Light Cruisers**) with `1.15.3`-validated **default blueprints** for all 22 ship types.

### Strategic Naval Warfare & AI Adaptation
- Strengthens naval blockades, coastal bombardment, and convoy raiding so sustained operations depend on sea presence and supply integrity.
- Reworks naval laws (`Merchant Navy`, `Jeune École`, `Professional Navy`, `Diplomatic Navy`), custom battle conditions, a coastal-rival Naval Arms Race journal (Victorian rivalry banner, paper decrees, victory/defeat/détente endings), and 1836–1936 naval events with bespoke artwork.
- Expands AI design complexity with budget-, fiscal-stress-, wage-, and market-aware weights so AI builds mixed, economically viable fleets.

### Synergy with Naval Treaty Expanded & Mare Nostrum
- Built to pair with **[Naval Treaty Expanded](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)** and **[Mare Nostrum: Maritime Sovereignty](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)** in any load order with zero hard dependencies.
- Treaty tonnage caps turn 10-slot refits into a real **quality vs. quantity** choice, backed by **Treaty-Light Scantlings** and **Wireless Hydrography** (including Coastal Defense Ships, Seaplane Tenders, and Carriers).
- Sovereign primary trade lanes sustain wartime fleet morale and unlock Oceanic/Thalassocracy hegemony tiers (blocked if mothballed or under Council Isolation Sanctions), while Submarine Protocols and sea corridors shape battle conditions.
- Treaty-exempt destroyers and submarines (with snorkels, hydrophones, and Jeune École) serve as potent asymmetric counters for restricted or minor powers.

---

## Version Info

- **Current Version**: `v0.2.6` (Early Demo)
- **Supported Languages**: English, 简体中文 (Full bilingual localization)
- **Multiplayer**: Fully `multiplayer_synchronized = true`
- **Game Version**: Victoria 3 **`1.15.*`** (updated for `1.15.3`)
- **Steam Workshop**: <https://steamcommunity.com/sharedfiles/filedetails/?id=3726415174>
- **GitHub Repository**: <https://github.com/NoFires/victoria3-naval-overhaul>
