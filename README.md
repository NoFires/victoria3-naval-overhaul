[English](README.md) | [简体中文](README_CN.md)

# Iron & Steam: Naval Overhaul `[v0.2.6 Demo]`

[![Steam Workshop](https://img.shields.io/badge/Steam%20Workshop-3726415174-1b2838?logo=steam)](https://steamcommunity.com/sharedfiles/filedetails/?id=3726415174)
[![Victoria 3](https://img.shields.io/badge/Victoria%203-1.15.*-blue)](https://store.steampowered.com/app/529340)
[![Multiplayer](https://img.shields.io/badge/Multiplayer-Synchronized-brightgreen)](#version-info--source)

> **Early Demo (`v0.2.6`):** Active playable demo. Core naval combat, the 10-slot ship designer, bespoke Victorian event artwork, and 3-mod synergy are live and verified while long-campaign pacing is still being tuned. Bug reports, balance feedback, and PRs are always welcome!

In vanilla Victoria 3, massive battle fleets can get stalled endlessly by a handful of tiny ships, and ship design mostly boils down to clicking the highest-tier slot every time. **Iron & Steam: Naval Overhaul** reworks detection, engagement size, ship customization, blockades, and convoy warfare so reconnaissance, fleet composition, and logistics actually decide who rules the sea.

---

## What It Changes

### 1. Detection, Visibility & Naval Battle Size
- Scales **Naval Battle Size** from your fleet's **Detection / enemy Visibility** ratio (`0.35x` to `2.5x`), stopping tiny detachments from stalling main battle fleets forever.
- Rebalances naval mission modifiers: escort, patrol, and interception reward good reconnaissance, while convoy raiding rewards stealth and strike efficiency.
- Overhauls ship veterancy so seasoned fleets pull ahead in sustained resilience, readiness recovery, and spotting.

### 2. 10-Slot Ship Designer & Fleet Counters
- Expands the Ship Designer to **6 core slots** (Hull, Armor, Main Guns, Secondary Armament, Propulsion, Range) plus **4 tactical slots** (Fire Control & Recon, Survivability & Damage Control, Special Armament / AA / ASW, Endurance & Operations), complete with live counter-stat previews and padlock badges on unresearched core modules.
- Adds early-to-late hull and secondary upgrades plus **19 tactical utility modules**: Copper Sheathing, Armored Ram Bow, Armored Conning Tower, Underway Replenishment, Fire Control Radar, Scouting Seaplane, Sonar Suite, AA Director, Damage Control, Torpedo Tubes, Autoloaders, Dazzle Camo, Submarine Snorkel, Hydrophone Array, Reinforced Magazine, Extra Bunkers, Minesweeping Gear, Treaty-Light Scantlings, and Wireless Hydrography.
- Top-tier modules come with real costs in higher visibility, supply draw, or strategic goods (`radios`, `oil`, `rubber`), so stacking everything blindly rarely pays off.
- Establishes clear ship-class counters (**Capital Ships ↔ Submarines / Torpedo Craft ↔ Screening Destroyers ↔ Rapid-Fire Light Cruisers**) and ships ready-to-use **default blueprints** for all 22 ship types to cut down late-game and MP micro.

### 3. Blockades, Arms Races & Smarter AI Ship Design
- Strengthens naval blockades, coastal bombardment, and convoy raiding so losing sea control hurts where it counts.
- Updates naval laws (`Merchant Navy`, `Jeune École`, `Professional Navy`, `Diplomatic Navy`), adds custom naval battle conditions, reworks the coastal-rival Naval Arms Race journal (rivalry banner, decree cards, and victory/defeat/détente outcomes), and adds 1836–1936 naval events with bespoke Victorian artwork.
- Expands AI ship-design complexity and teaches AI to weigh budgets, debt, wages, and market goods when picking modules so it builds balanced, affordable fleets.

---

## Companion Mod Synergy

Works completely standalone, and automatically integrates with our other two naval mods in any load order:

- **With [Naval Treaty Expanded](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983):** Real treaty tonnage caps turn 10-slot refits into a genuine **quality vs. quantity** tradeoff, backed by **Treaty-Light Scantlings** (including Coastal Defense Ships, Seaplane Tenders, and Carriers), while treaty-exempt destroyers and submarines become dangerous asymmetric counters.
- **With [Mare Nostrum: Maritime Sovereignty](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281):** Holding sovereign primary trade lanes sustains wartime fleet morale and unlocks Tier 2–3 Oceanic/Thalassocracy hegemony (blocked while mothballed or under Council Isolation Sanctions), **Wireless Hydrography** aids sea-lane spotting, and Submarine Protocols and sea corridors shape battle conditions.

---

## Compatibility & Load Order

- Load after framework mods (such as Community Mod Framework) and before total conversions; compatible with **[Naval Treaty Expanded](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)** and **[Mare Nostrum: Maritime Sovereignty](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)** in any order.
- Because this mod expands base ship types, veterancy, and the 10-slot Ship Designer popup, it will conflict with other mods that rework the Ship Designer UI or replace all vanilla ship types. Other economy, diplomacy, politics, and UI mods should work fine alongside it.

---

## Version Info & Source

- **Version:** `v0.2.6` for Victoria 3 **`1.15.*`** (tested on `1.15.3`)
- **Languages & MP:** Full English & Simplified Chinese localization, multiplayer synchronized
- **Steam Workshop:** <https://steamcommunity.com/sharedfiles/filedetails/?id=3726415174>
- **GitHub:** <https://github.com/NoFires/victoria3-naval-overhaul> (issues, balance feedback, and PRs welcome; includes `sim_overhaul.py --assert-mode` for contributors)
