[English](README.md) | [简体中文](README_CN.md)

# Iron & Steam: Naval Overhaul `[Early Demo v0.3.1]`

[![Steam Workshop](https://img.shields.io/badge/Steam%20Workshop-3726415174-1b2838?logo=steam)](https://steamcommunity.com/sharedfiles/filedetails/?id=3726415174)
[![Victoria 3](https://img.shields.io/badge/Victoria%203-1.15.*-blue)](https://store.steampowered.com/app/529340)
[![Multiplayer](https://img.shields.io/badge/Multiplayer-Synchronized-brightgreen)](#version-info)

> **⚠️ Early Demo Notice (`v0.3.1`):** Currently in early playable demo stage. Core naval combat changes, the 10-slot ship designer, related events, and companion mod integration are implemented while long-campaign pacing continues to be tuned. Bug reports and balance feedback are welcome.

**Iron & Steam: Naval Overhaul** is a naval warfare overhaul for **Victoria 3 (`1.15.*`)** covering naval detection, engagement battle size, ship design, convoy raiding, blockades, and naval AI.

**Load Order:** Recommended after framework mods (such as Community Mod Framework) and before total conversions. Compatible with **[Naval Treaty Expanded](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)** and **[Mare Nostrum: Maritime Sovereignty](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)** in any load order.

---

## Open Source & Feedback

- **GitHub Repository**: <https://github.com/NoFires/victoria3-naval-overhaul>
- Issues, balance feedback, and Pull Requests are welcome (includes `sim_overhaul.py --assert-mode` for contributor checks).

---

## Compatibility

- Uses `INJECT:` / `TRY_INJECT:` and targeted `REPLACE:` for naval laws, naval missions, AI strategies, and the naval battle size formula.
- Changes ship types, slots and veterancy. Mods replacing the same ship types, `gui/ship_designer_popup.gui` or `gui/construction_panel.gui` can hide designs, previews or supply controls.
- No hard dependencies on **[Naval Treaty Expanded](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)** or **[Mare Nostrum: Maritime Sovereignty](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)**; cross-mod interactions activate automatically when loaded together.

---

## Current Features

### Naval Detection & Battle Size
- Both fleet sizes, detection and visibility affect deployment. The reconnaissance factor ranges from 0.65 to 1.5.
- With an admiral and at least 30 available ships per side, professional navies gain a deployment bonus based on the smaller share of line ships or screens. The bonus starts above 10% and reaches +20% of base deployment when each group makes up at least 30% of available ships. Destroyers and torpedo boat destroyers now count as screens. Pure battleship fleets receive no coordination bonus.
- Rebalances naval mission modifiers: escort, patrol, and interception focus on reconnaissance, while convoy raiding favors stealth and strike efficiency.
- Adjusts ship veterancy progression so veteran fleets gain stronger resilience, readiness recovery, and spotting.

### 10-Slot Ship Designer & Fleet Counters
- Expands the Ship Designer to **6 core slots** (Hull, Armor, Main Guns, Secondary Armament, Propulsion, Range) + **4 tactical slots** (Fire Control & Recon, Survivability & Damage Control, Special Armament / AA / ASW, Endurance & Operations), with template counter-stat previews and padlock badges on unresearched core modules.
- Adds early-to-late hull and secondary upgrades plus **19 tactical utility modules**: Copper Sheathing, Armored Ram Bow, Armored Conning Tower, Underway Replenishment, Fire Control Radar, Scouting Seaplane, Sonar Suite, AA Director, Damage Control, Torpedo Tubes, Autoloaders, Dazzle Camo, Submarine Snorkel, Hydrophone Array, Reinforced Magazine, Extra Bunkers, Minesweeping Gear, Treaty-Light Scantlings, and Wireless Hydrography.
- Check the template role, visibility, supplies and material costs. Pre-dreadnoughts unlock Treaty-Light Scantlings, trading protection for speed and range.
- Establishes clear ship-class counters (**Capital Ships ↔ Submarines / Torpedo Craft ↔ Screening Destroyers ↔ Rapid-Fire Light Cruisers**) with ready-to-use **default blueprints** for all 22 ship types.

### Strategic Naval Warfare & AI Adaptation
- Increases the economic and supply impact of naval blockades, coastal bombardment, and convoy raiding.
- Four naval laws and seven battle conditions shape combat. New deliveries or convoy losses can reopen sea trials and escort debates.
- AI fleets weigh budgets, wages and available goods when fitting ships. In peacetime, battle fleets favor home waters and light squadrons deploy overseas.
- AI rebels delay retiring sail ships. Other AIs wait on classes covered by active ship transfers.
- At hegemony II or III in peacetime, **Limit Overseas Estimates** caps both benefits and costs at I for at least a year.

### Supply & Shipyards
- In **Construction → Ships**, expand **Supply ships** below Navy maintenance cost. Compare assignments, upkeep and weekly costs. The cap pauses new supply ship construction. Upkeep continues.
- **Auto 1.5×** adds a 50% reserve for losses. **Lean 1×** follows demand with less upkeep. **Hold now** replaces losses up to the current total. Check for shortages before expeditions.
- Ports use **Berth Allocation** to run more packets or trade merchant marine output for services and naval construction. Shipyards use **Slipway Allocation** to favor merchant hulls or warships.

### Naval Arms Race
- Recognized coastal powers can check the Journal at navy size 20. Starting normally requires dreadnoughts, navy size 40 and an eligible coastal rival. Beat that rival at sea for +6 progress once per 90 days.
- **Raid** with 4 torpedo boats or submarines against at least 3 modern line ships and fewer than 3 escorts. **Screen** with 3 destroyers or torpedo boat destroyers against at least 4 raiders. Each order earns 2–2.5 points a month while conditions hold. Naval goods cost +4% until recall. After 180 days, switch orders or select the same one to recall it.
- Under emergency funding, crossing 35% credit use from below puts naval orders under review. Keep the orders and at 50% you must choose between naval and civilian steel contracts. A repeat review in this race needs fresh funding below 25% debt.
- At peace with your rival, pursue détente through diplomatic restraint and +20 relations. Regroup for 60 months after victory or 48 after defeat. A rematch also requires 10% growth in the losing fleet’s power, war between you or a fresh sea dispute. Another eligible rival can start a new race.

### Mod Synergy
- **With [Naval Treaty Expanded](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)**, the designer previews remaining quota after one hull. On regulated hulls, reaching an HP, armor or cost limit adds 8 t and removes the discount. Mothballing, isolation and bilateral restrictions freeze the race. Global signatories need the escalator clause. Mothballing, isolation and excess tonnage each suspend all hegemony bonuses.
- **With [Mare Nostrum: Maritime Sovereignty](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)**, the designer estimates blue-water power. A challenged or recently lost sea lane allows an early race with ironclads and navy size 35. Hegemony II requires one sea and III requires three including a primary artery.

---

## Version Info

- **Current Version**: `v0.3.1` (Early Demo)
- **Supported Languages**: English, 简体中文
- **Multiplayer**: Synchronized
- **Game Version**: Victoria 3 **`1.15.*`** (updated for `1.15.3`)
- **Steam Workshop**: <https://steamcommunity.com/sharedfiles/filedetails/?id=3726415174>
- **GitHub Repository**: <https://github.com/NoFires/victoria3-naval-overhaul>
