# Fleet ship designs

## Contents

- [Corvettes](#corvettes)
  - [Razyezd scout corvette](#razyezd-scout-corvette)
  - [Brosok interceptor corvette](#brosok-interceptor-corvette)
  - [Prolom strike corvette](#prolom-strike-corvette)
  - [Shkval strike corvette](#shkval-strike-corvette)
  - [Ukol close-combat corvette](#ukol-close-combat-corvette)
  - [Zaslon missile defense corvette](#zaslon-missile-defense-corvette)
  - [Zavesa flak corvette](#zavesa-flak-corvette)
- [Frigates](#frigates)
  - [Zalp torpedo frigate](#zalp-torpedo-frigate)
  - [Kopyo artillery torpedo frigate](#kopyo-artillery-torpedo-frigate)
- [Destroyers](#destroyers)
  - [Leningrad escort destroyer](#leningrad-escort-destroyer)
  - [Kronstadt long-range escort destroyer](#kronstadt-long-range-escort-destroyer)
  - [Rymnik multirole destroyer](#rymnik-multirole-destroyer)
  - [Gangut anti-corvette destroyer](#gangut-anti-corvette-destroyer)
  - [Borodino line destroyer](#borodino-line-destroyer)
  - [Königsberg artillery destroyer](#königsberg-artillery-destroyer)
  - [Sinop long-range fire support destroyer](#sinop-long-range-fire-support-destroyer)
  - [Chesma missile destroyer](#chesma-missile-destroyer)
  - [Izmail assault destroyer](#izmail-assault-destroyer)
- [Cruisers](#cruisers)
  - [Magnitogorsk heavy artillery cruiser](#magnitogorsk-heavy-artillery-cruiser)
  - [Novosibirsk artillery torpedo cruiser](#novosibirsk-artillery-torpedo-cruiser)
  - [Samara carrier cruiser](#samara-carrier-cruiser)
  - [Chelyabinsk line cruiser](#chelyabinsk-line-cruiser)
  - [Nizhny Tagil assault torpedo cruiser](#nizhny-tagil-assault-torpedo-cruiser)
- [Defense platforms](#defense-platforms)
  - [Platform equipment at the cruiser stage](#platform-equipment-at-the-cruiser-stage)
  - [Admiral Nakhimov close defense platform](#admiral-nakhimov-close-defense-platform)
  - [Marshal Chuikov disruptor platform](#marshal-chuikov-disruptor-platform)
  - [Admiral Gorshkov missile platform](#admiral-gorshkov-missile-platform)
  - [Admiral Makarov torpedo platform](#admiral-makarov-torpedo-platform)
  - [Admiral Ushakov medium artillery platform](#admiral-ushakov-medium-artillery-platform)
  - [Marshal Voronov heavy artillery platform](#marshal-voronov-heavy-artillery-platform)
  - [Marshal Rokossovsky heavy laser platform](#marshal-rokossovsky-heavy-laser-platform)
  - [Marshal Govorov point-defense platform](#marshal-govorov-point-defense-platform)
  - [Marshal Pokryshkin fighter platform](#marshal-pokryshkin-fighter-platform)
  - [Admiral Spiridov long-range missile platform](#admiral-spiridov-long-range-missile-platform)
  - [Marshal Kazakov heavy plasma platform](#marshal-kazakov-heavy-plasma-platform)
  - [General Rodimtsev autocannon platform](#general-rodimtsev-autocannon-platform)

**Reference designs for 2205.10.03** · Stellaris 4.6.2 · 23 designs from `GAME.sav`. Select the Soviet RB_ST sections shown in red in the ship designer. Tables omit the Soviet prefix.

The number before × counts occupied slots. Auxiliary counts (A) are per ship. Each Auxiliary Fire-control module adds 5 percentage points of accuracy before target evasion. Range and excess power use installed components only and exclude external bonuses.

In RB_ST, corvettes, frigates, destroyers and cruisers each have 80 auxiliary slots (A). Fit **10 reactor boosters per ship**. A defense platform has two sections with 80 auxiliary slots each. The [90-platform standard](FLEET_COMPOSITIONS_EN.md#90-platform-standard-with-proton-launchers) uses **10 boosters per section, 20 per platform**. Replace them one for one when upgrading.

Once Regenerative Hull Tissue is available, fit **10 modules per ship** or **10 per platform section, 20 per platform** in auxiliary slots (A) on every design. This requires 100 power per ship or 200 per platform. Keep Crystal-Infused Plating in the S and M defense slots. Free auxiliary slot counts reflect the equipment listed in each table, including Regenerative Hull Tissue.

## Corvettes

All seven corvettes use 10 small defense slots and five Advanced Afterburners II. Razyezd fires missiles out to range 110. Zaslon and Zavesa provide cover within 30. The other four corvettes close on the target in Swarm mode.

### Razyezd scout corvette

**Mission.** Scout ahead of the main fleet and track the direction of enemy movements.

| Component | Equipment |
|---|---|
| Section · Interceptor | 3 × S Quantum Missiles IV |
| Combat computer | Advanced Combat Computer (Artillery). The corvette fires at missile range and tries to pull away when the enemy closes |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (S) | 2 × Advanced Shields IV · 2 × Durasteel Armor IV · 6 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **5** |
| Auxiliary Fire-control (A) | **0**. All three missile launchers already have 100% accuracy |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **39 of 80** |
| Calculated excess power | +366 |
| Priorities | Sensor range for detection, sublight speed for repositioning, then survivability |

**Deployment.** In the main fleet, Razyezd provides missile fire. In a reconnaissance fleet, it enters systems with the group and supports the interceptors on contact. If sensors reach the neighboring system, it can observe that system from this side of the hyperlane.

[RB_ST corvette sections](../../RB_ST/mod/common/section_templates/rb_st_corvette.txt)

### Brosok interceptor corvette

**Mission.** Use scout reports to intercept fast enemy ships and engage them at close range.

| Component | Equipment |
|---|---|
| Section · Interceptor | 2 × S X-Ray Laser IV · 1 × S Ripper Autocannon II |
| Combat computer | Advanced Combat Computer (Swarm). The corvette closes in and circles the target, firing all three weapons |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (S) | 2 × Advanced Shields IV · 2 × Durasteel Armor IV · 6 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **5** |
| Auxiliary Fire-control (A) | **3**. Two units bring laser accuracy to 100%. The third brings autocannon accuracy to 100% |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **36 of 80** |
| Calculated excess power | +332 |

### Prolom strike corvette

**Mission.** Attack armored destroyers and cruisers. The plasma weapons open fire at range 40. The autocannon joins at 30 to strip shields and expose the armor.

| Component | Equipment |
|---|---|
| Section · Interceptor | 2 × S Plasma Accelerator II · 1 × S Ripper Autocannon II |
| Combat computer | Advanced Combat Computer (Swarm) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (S) | 2 × Advanced Shields IV · 2 × Durasteel Armor IV · 6 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **5** |
| Auxiliary Fire-control (A) | **4**. Four modules raise plasma accelerator accuracy from 80% to 100%. The autocannon needs only three |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **35 of 80** |
| Calculated excess power | +314 |

### Shkval strike corvette

**Mission.** Strip shields quickly at close range so Prolom can break through the armor. The plasma weapon fires at range 40 and both autocannons join at 30.

| Component | Equipment |
|---|---|
| Section · Interceptor | 1 × S Plasma Accelerator II · 2 × S Ripper Autocannon II |
| Combat computer | Advanced Combat Computer (Swarm) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (S) | 2 × Advanced Shields IV · 2 × Durasteel Armor IV · 6 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **5** |
| Auxiliary Fire-control (A) | **4**. Three units raise autocannon accuracy from 85% to 100%. The fourth brings plasma accuracy from 80% to 100% |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **35 of 80** |
| Calculated excess power | +314 |

### Ukol close-combat corvette

**Mission.** Close with agile ships and damage their hulls while their shields and armor are still up.

| Component | Equipment |
|---|---|
| Section · Interceptor | 3 × S Ion Disruptor II |
| Combat computer | Advanced Combat Computer (Swarm). The corvette closes in and circles within range of all three weapons |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (S) | 2 × Advanced Shields IV · 2 × Durasteel Armor IV · 6 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **5** |
| Auxiliary Fire-control (A) | **0**. Disruptors have 100% base accuracy |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **39 of 80** |
| Calculated excess power | +366 |

### Zaslon missile defense corvette

**Mission.** Escort the strike fleet and intercept missiles that pass within range of the ship’s point defense.

| Component | Equipment |
|---|---|
| Section · Picket Ship | 1 × P Barrier Point-Defense II · 1 × S Advanced Railgun IV · 1 × S X-Ray Laser IV |
| Combat computer | Advanced Combat Computer (Picket). The corvette fights at small laser range (40) and intercepts missiles within 30 |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (S) | 2 × Advanced Shields IV · 2 × Durasteel Armor IV · 6 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **5** |
| Auxiliary Fire-control (A) | **5**. Raises point-defense and kinetic accuracy from 75% to 100%. Two units suffice for the laser |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **34 of 80** |
| Calculated excess power | +322 |

### Zavesa flak corvette

**Mission.** Protect the fleet from hostile strike craft, including during attacks on platforms with hangars.

| Component | Equipment |
|---|---|
| Section · Picket Ship | 1 × P Flak Cannons II · 2 × S X-Ray Laser IV |
| Combat computer | Advanced Combat Computer (Picket). The corvette fights at small laser range (40) and covers nearby ships with flak within 30 |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (S) | 2 × Advanced Shields IV · 2 × Durasteel Armor IV · 6 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **5** |
| Auxiliary Fire-control (A) | **5**. Raises flak accuracy from 75% to 100%. Two units suffice for both lasers |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **34 of 80** |
| Calculated excess power | +322 |

## Frigates

Both designs use the [RB_ST Torpedo Boat section](../../RB_ST/mod/common/section_templates/rb_st_frigate.txt) with one G and one S slot. Keep Zalp and Kopyo as separate designs for their distinct roles in [fleets with proton launchers](FLEET_COMPOSITIONS_EN.md#fleets-with-proton-launchers).

### Zalp torpedo frigate

**Mission.** Close quickly with a large target to launch armored torpedoes at range 30 or less. Quantum missiles open fire at 100.

| Component | Equipment |
|---|---|
| Section · Torpedo Boat | 1 × S Quantum Missiles IV · 1 × G Armored Torpedoes II |
| Combat computer | Advanced Combat Computer (Siege) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (S) | 3 × Advanced Shields IV · 3 × Durasteel Armor IV · 4 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **15** |
| Auxiliary Fire-control (A) | **0** |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **29 of 80** |
| Calculated excess power | +1005 |

### Kopyo artillery torpedo frigate

**Mission.** Engage large ships and starbases at long range. Sinop's heavy kinetic guns weaken shields so Kopyo can hit armor and hull.

| Component | Equipment |
|---|---|
| Section · Torpedo Boat | 1 × S Quantum Missiles IV · 1 × G Proton Launchers I |
| Combat computer | Advanced Combat Computer (Artillery) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (S) | 3 × Advanced Shields IV · 3 × Durasteel Armor IV · 4 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **10** |
| Auxiliary Fire-control (A) | **5** |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **29 of 80** |
| Calculated excess power | +989 |

Five fire control modules raise proton launcher accuracy from 75% to 100% before target evasion. With the computer's 10% range bonus, the calculated ranges are 45–132 for the proton launcher and up to 110 for quantum missiles. Only the missile launcher can fire inside 45.

## Destroyers

All nine designs use the Soviet destroyer hull. Their names commemorate battles in Russian military history from the age of Rurik through the end of World War II.

The bow holds 15 small defense slots. All 80 auxiliary slots are in the stern. Fit one Advanced Cloaking Field Generator II per destroyer.

[RB_ST destroyer sections](../../RB_ST/mod/common/section_templates/rb_st_destroyer.txt) · [Combat computers in RB_ST](../RB_ST/VANILLA_CHANGES_EN.md#standard-hulls-and-components)

### Leningrad escort destroyer

**Mission.** Protect the fleet from missiles and strike craft with two point-defense systems and one flak battery.

| Component | Equipment |
|---|---|
| Bow · Picket Ship Bow | 1 × P Flak Cannons II · 1 × S X-Ray Laser IV · 1 × S Ripper Autocannon II |
| Stern · Picket Ship Stern | 2 × P Barrier Point-Defense II |
| Combat computer | Advanced Combat Computer (Picket). At the expected combat range of 30, the autocannon and all three defensive weapons can fire |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Bow defenses (S) | 4 × Advanced Shields IV · 4 × Durasteel Armor IV · 7 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **10** |
| Auxiliary Fire-control (A) | **5**. Raises base accuracy for both point-defense systems and the flak battery from 75% to 100% |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **29 of 80** |
| Calculated excess power | +1014 |

### Kronstadt long-range escort destroyer

**Mission.** Shield Königsberg, Sinop, Chesma and Kopyo from missiles and strike craft in the main fleet while contributing to its missile salvo.

| Component | Equipment |
|---|---|
| Bow · Gunship Bow | 1 × M Swarmer Missiles I · 2 × S Quantum Missiles IV |
| Stern · Picket Ship Stern | 1 × P Barrier Point-Defense II · 1 × P Flak Cannons II |
| Combat computer | Advanced Combat Computer (Picket). All three missile launchers can fire at the expected range of 100 |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Bow defenses (S) | 4 × Advanced Shields IV · 4 × Durasteel Armor IV · 7 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **10** |
| Auxiliary Fire-control (A) | **5**. Raises base accuracy for the point-defense system and flak battery from 75% to 100% |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **29 of 80** |
| Calculated excess power | +1015 |

**Combat check.** Both defensive weapons cover a radius of 30. When Leningrad moves forward, check whether Kronstadt stays with the long-range ships and intercepts incoming missiles and strike craft.

### Rymnik multirole destroyer

**Mission.** Engage light ships. Kinetic guns strip shields, plasma damages armor and two small lasers join at closer range.

| Component | Equipment |
|---|---|
| Bow · Gunship Bow | 1 × M Plasma Accelerator II · 2 × S Advanced Railgun IV |
| Stern · Interceptor Ship Stern | 2 × S X-Ray Laser IV |
| Combat computer | Advanced Combat Computer (Picket) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Bow defenses (S) | 4 × Advanced Shields IV · 4 × Durasteel Armor IV · 7 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **10** |
| Auxiliary Fire-control (A) | **5** |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **29 of 80** |
| Calculated excess power | +977 |

### Gangut anti-corvette destroyer

**Mission.** Close quickly with agile enemy corvettes and destroy them at short range. Gangut can cover the roles of Brosok and Shkval in the combat reconnaissance fleet.

| Component | Equipment |
|---|---|
| Bow · Gunship Bow | 1 × M Plasma Accelerator II · 2 × S Ripper Autocannon II |
| Stern · Interceptor Ship Stern | 1 × S Ripper Autocannon II · 1 × S X-Ray Laser IV |
| Combat computer | Advanced Combat Computer (Picket). All five weapons can fire at the expected range of 30 |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Bow defenses (S) | 4 × Advanced Shields IV · 4 × Durasteel Armor IV · 7 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **15** |
| Auxiliary Fire-control (A) | **4**. All five weapons reach 100% accuracy before target evasion |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **25 of 80** |
| Calculated excess power | +875 |

### Borodino line destroyer

**Mission.** Attack armored destroyers and cruisers at medium range. Both plasma weapons keep firing as the target closes.

| Component | Equipment |
|---|---|
| Bow · Gunship Bow | 1 × M Plasma Accelerator II · 2 × S Advanced Railgun IV |
| Stern · Gunship Stern | 1 × M Plasma Accelerator II |
| Combat computer | Advanced Combat Computer (Picket) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Bow defenses (S) | 4 × Advanced Shields IV · 4 × Durasteel Armor IV · 7 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **10** |
| Auxiliary Fire-control (A) | **5** |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **29 of 80** |
| Calculated excess power | +967 |

### Königsberg artillery destroyer

**Mission.** Attack the armor of large ships and stations from long range. The large plasma weapon cannot fire at targets closer than 45.

| Component | Equipment |
|---|---|
| Bow · Artillery Bow | 1 × L Plasma Accelerator II |
| Stern · Gunship Stern | 1 × M Advanced Railgun IV |
| Combat computer | Advanced Combat Computer (Artillery) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Bow defenses (S) | 4 × Advanced Shields IV · 4 × Durasteel Armor IV · 7 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **10** |
| Auxiliary Fire-control (A) | **5** |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **29 of 80** |
| Calculated excess power | +953 |

### Sinop long-range fire support destroyer

**Mission.** Strip shields with the kinetic battery while firing swarmer missiles. The Artillery computer extends both weapons to range 132. Inside 45, only the swarmer missiles can fire.

| Component | Equipment |
|---|---|
| Bow · Artillery Bow | 1 × L Kinetic Battery I |
| Stern · Gunship Stern | 1 × M Swarmer Missiles I |
| Combat computer | Advanced Combat Computer (Artillery) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Bow defenses (S) | 4 × Advanced Shields IV · 4 × Durasteel Armor IV · 7 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **10** |
| Auxiliary Fire-control (A) | **5** |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **29 of 80** |
| Calculated excess power | +985 |

### Chesma missile destroyer

**Mission.** Coordinate heavy missile salvos with Razyezd and Sinop to make it harder for enemy defenses to intercept missiles and Zalp’s torpedoes.

| Component | Equipment |
|---|---|
| Bow · Gunship Bow | 1 × M Swarmer Missiles I · 2 × S Quantum Missiles IV |
| Stern · Interceptor Ship Stern | 2 × S Quantum Missiles IV |
| Combat computer | Advanced Combat Computer (Picket). All five launchers can fire at the expected range of 100 |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Bow defenses (S) | 4 × Advanced Shields IV · 4 × Durasteel Armor IV · 7 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **10** |
| Auxiliary Fire-control (A) | **0**. All five launchers have 100% base accuracy |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **34 of 80** |
| Calculated excess power | +1053 |

### Izmail assault destroyer

**Mission.** Close quickly and join Ukol corvettes in damaging enemy hulls while shields and armor are still up.

| Component | Equipment |
|---|---|
| Bow · Gunship Bow | 1 × M Ion Disruptor II · 2 × S Ion Disruptor II |
| Stern · Interceptor Ship Stern | 2 × S Ion Disruptor II |
| Combat computer | Advanced Combat Computer (Picket) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Bow defenses (S) | 4 × Advanced Shields IV · 4 × Durasteel Armor IV · 7 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **15** |
| Auxiliary Fire-control (A) | **0**. All five disruptors have 100% base accuracy |
| Shield Capacitor (A) | **5** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Advanced Cloaking Field Generator II (A) | **1** |
| Free auxiliary slots (A) | **29 of 80** |
| Calculated excess power | +933 |

## Cruisers

Cruisers take their names from Cities of Labor Valor. The bow and core each have 10 medium defense slots. Fit 2 shields, 2 armor plates and 6 Crystal-Infused Plating modules in each section for a total of **4 shields, 4 armor plates and 12 plating modules per cruiser**.

All 80 auxiliary slots are in the stern. Each cruiser carries **10 Shield Capacitors, 5 Shield Hardeners and 5 Reactive Armor modules**. All five designs omit the cloaking field generator.

[RB_ST cruiser sections](../../RB_ST/mod/common/section_templates/rb_st_cruiser.txt)

### Magnitogorsk heavy artillery cruiser

**Mission.** Strip shields from heavy targets with two kinetic batteries. Both batteries and both swarmer launchers reach 132. Inside 45, only missiles can fire.

| Component | Equipment |
|---|---|
| Bow · Artillery Bow | 1 × L Kinetic Battery I |
| Core · Artillery Core | 1 × L Kinetic Battery I · 1 × M Swarmer Missiles I |
| Stern · Broadside Stern | 1 × M Swarmer Missiles I |
| Combat computer | Advanced Combat Computer (Artillery) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (M) for bow and core, each | 2 × Advanced Shields IV · 2 × Durasteel Armor IV · 6 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **10** |
| Auxiliary Fire-control (A) | **5** |
| Shield Capacitor (A) | **10** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Cloaking field generator (A) | **0** |
| Free auxiliary slots (A) | **25 of 80** |
| Calculated excess power | +2450 |

### Novosibirsk artillery torpedo cruiser

**Mission.** Attack large ships and starbases. The kinetic battery and two proton launchers cover ranges 45–132. Swarmer missiles reach 132 and quantum missiles reach 110.

| Component | Equipment |
|---|---|
| Bow · Artillery Bow | 1 × L Kinetic Battery I |
| Core · Torpedo Core | 2 × G Proton Launchers I · 2 × S Quantum Missiles IV |
| Stern · Broadside Stern | 1 × M Swarmer Missiles I |
| Combat computer | Advanced Combat Computer (Artillery) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (M) for bow and core, each | 2 × Advanced Shields IV · 2 × Durasteel Armor IV · 6 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **10** |
| Auxiliary Fire-control (A) | **5** |
| Shield Capacitor (A) | **10** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Cloaking field generator (A) | **0** |
| Free auxiliary slots (A) | **25 of 80** |
| Calculated excess power | +2268 |

### Samara carrier cruiser

**Mission.** Support the fleet with strike craft and missiles. The hangar carries eight strike craft. The Carrier computer adds 50% to engagement range, giving the hangar a nominal engagement range of 187.5. Swarmer missile range remains 120.

| Component | Equipment |
|---|---|
| Bow · Broadside Bow | 2 × M Swarmer Missiles I |
| Core · Hangar Core | 1 × P Barrier Point-Defense II · 1 × P Flak Cannons II · 1 × H Advanced Strike Craft III |
| Stern · Broadside Stern | 1 × M Swarmer Missiles I |
| Combat computer | Advanced Combat Computer (Carrier) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (M) for bow and core, each | 2 × Advanced Shields IV · 2 × Durasteel Armor IV · 6 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **10** |
| Auxiliary Fire-control (A) | **5** |
| Shield Capacitor (A) | **10** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Cloaking field generator (A) | **0** |
| Free auxiliary slots (A) | **25 of 80** |
| Calculated excess power | +2507 |

### Chelyabinsk line cruiser

**Mission.** Fight at medium range. Railguns open fire at 75 and four plasma accelerators join at 60. The Line computer adds 10 percentage points of accuracy and three fire control modules add 15, bringing railgun accuracy from 75% to 100% before evasion.

| Component | Equipment |
|---|---|
| Bow · Broadside Bow | 2 × M Advanced Railgun IV |
| Core · Broadside Core | 3 × M Plasma Accelerator II |
| Stern · Broadside Stern | 1 × M Plasma Accelerator II |
| Combat computer | Advanced Combat Computer (Line) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (M) for bow and core, each | 2 × Advanced Shields IV · 2 × Durasteel Armor IV · 6 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **10** |
| Auxiliary Fire-control (A) | **3** |
| Shield Capacitor (A) | **10** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Cloaking field generator (A) | **0** |
| Free auxiliary slots (A) | **27 of 80** |
| Calculated excess power | +2426 |

### Nizhny Tagil assault torpedo cruiser

**Mission.** Close with large targets under cover of missile fire. Six quantum missile launchers open fire at 100, followed by three torpedo launchers at 30. Both weapon types have 100% base accuracy.

| Component | Equipment |
|---|---|
| Bow · Torpedo Bow | 1 × G Armored Torpedoes II · 2 × S Quantum Missiles IV |
| Core · Torpedo Core | 2 × G Armored Torpedoes II · 2 × S Quantum Missiles IV |
| Stern · Gunship Stern | 2 × S Quantum Missiles IV |
| Combat computer | Advanced Combat Computer (Siege) |
| Reactor and sensors | Antimatter Reactor IV · Subspace Sensors III |
| Propulsion | Plasma Thrusters III · Hyper Drive III |
| Defenses (M) for bow and core, each | 2 × Advanced Shields IV · 2 × Durasteel Armor IV · 6 × Crystal-Infused Plating I |
| Advanced Reactor Booster III (A) | **10** |
| Advanced Afterburners II (A) | **15** |
| Auxiliary Fire-control (A) | **0** |
| Shield Capacitor (A) | **10** |
| Shield Hardener I (A) | **5** |
| Reactive Armor I (A) | **5** |
| Regenerative Hull Tissue (A) | **10** |
| Cloaking field generator (A) | **0** |
| Free auxiliary slots (A) | **25 of 80** |
| Calculated excess power | +2326 |

## Defense platforms

Plan starbase defenses before hostilities begin. The platforms should cover long and short ranges, intercept missiles and counter strike craft from the first engagement. Allow for several threats, since there may be little time to refit between attacks.

Each design uses two identical sections with weapons chosen for the intended target and range. All 12 designs appear in the [approved 20-, 40- and 80-platform layouts](FLEET_COMPOSITIONS_RU.md#пополнение-оборонительных-периметров). The same document covers reinforcement order and [deployment by defensive layer](FLEET_COMPOSITIONS_RU.md#баланс-по-эшелонам) in Russian.

Once proton launchers are available, expand to the [90-platform standard](FLEET_COMPOSITIONS_EN.md#90-platform-standard-with-proton-launchers) using the same 12 designs. Tables listing 10 reactor boosters per platform describe early builds. The current fit uses 20 boosters and takes up 10 additional auxiliary slots.

Each Soviet defense platform carries **10 shield capacitors across both sections combined**. These add 100% to base shield capacity and consume 200 power.

Fire-control counts apply to the entire platform. Each unit adds 5 percentage points of accuracy to weapons on both sections. Figures assume starting weapons without other accuracy bonuses. With a computer that provides +10 accuracy, kinetic guns and point defenses need three units and lasers already reach 100%.

The designs honor military and naval commanders from the history of Rus’, Russia and the USSR.

### Platform equipment at the cruiser stage

At the [cruiser stage](FLEET_COMPOSITIONS_EN.md#cruiser-stage-fleets), keep [90 platforms per starbase](FLEET_COMPOSITIONS_EN.md#90-platform-standard-with-proton-launchers). All 12 designs match the 2205.10.03 save. The counts below are targets for one starbase.

- **Per section**, fit 2 Advanced Shields IV, 2 Durasteel Armor IV plates and 6 Crystal-Infused Plating I modules. In the auxiliary slots, fit 10 Advanced Reactor Boosters III, 10 Regenerative Hull Tissue modules and 5 Shield Capacitors.
- **Per platform**, add 5 Shield Hardeners I, 5 Reactive Armor I modules and the fire control modules listed below. Before adding fire control modules, 100 of the 160 auxiliary slots remain free.
- **Common components** include an Antimatter Reactor IV, Subspace Sensors III and an Advanced Combat Computer (Platform). Use two identical [Soviet RB_ST sections](../../RB_ST/mod/common/section_templates/rb_st_military_station_small.txt).

| Design | Per starbase | Section | Weapons per section | Fire control per platform |
|---|---:|---|---|---:|
| Marshal Govorov | 14 | Point defense | 2 × P Barrier Point-Defense II · 2 × P Flak Cannons II | 5 |
| Marshal Pokryshkin | 11 | Hangar | 1 × H Advanced Strike Craft III | 0 |
| Admiral Makarov | 10 | Missile | 1 × G Armored Torpedoes II · 1 × G Proton Launchers I | 5 |
| Marshal Voronov | 10 | Heavy | 1 × L Kinetic Battery I | 5 |
| Admiral Ushakov | 10 | Medium | 1 × M Plasma Accelerator II · 1 × M Advanced Railgun IV | 5 |
| Admiral Gorshkov | 8 | Light | 4 × S Quantum Missiles IV | 0 |
| Admiral Nakhimov | 7 | Light | 2 × S X-Ray Laser IV · 2 × S Advanced Railgun IV | 5 |
| Admiral Spiridov | 6 | Medium | 2 × M Swarmer Missiles I | 0 |
| Marshal Rokossovsky | 5 | Heavy | 1 × L X-Ray Laser IV | 2 |
| General Rodimtsev | 4 | Light | 4 × S Ripper Autocannon II | 3 |
| Marshal Kazakov | 3 | Heavy | 1 × L Plasma Accelerator II | 4 |
| Marshal Chuikov | 2 | Light | 4 × S Ion Disruptor II | 0 |

Marshal Voronov replaces both railguns with Kinetic Batteries I. With the hull bonus, maximum range rises from 130 to 156 and minimum range stays at 45. Admiral Makarov carries 2 Armored Torpedo II launchers and 2 Proton Launchers I across both sections. Both Marshal Pokryshkin hangars carry Advanced Strike Craft III.

The individual entries below describe platform roles and earlier builds. Use the summary table above for current refits.

### Admiral Nakhimov close defense platform

**Mission.** Engage agile corvettes approaching the station. Small kinetic guns fire first to strip shields, then lasers hit the armor at closer range.

| Component | Earlier build · [current equipment](#platform-equipment-at-the-cruiser-stage) |
|---|---|
| Hull and sections | Soviet defense platform with 2 identical light sections, each with 4 S weapon slots |
| Per section | 2 small kinetic guns and 2 small lasers |
| Platform total | 4 small kinetic guns and 4 small lasers |
| Range with hull bonus | 65 for starting kinetic guns and 52 for starting lasers |
| Defenses per section (M) | 2 shields, 2 armor plates and 6 slots reserved for hull reinforcement |
| Combat computer | The Soviet platform’s computer adds 25% fire rate and raises tracking for both weapon types from 50% to 65% before sensor bonuses |
| Auxiliary fire control (A) | **5**. Lasers reach 100% accuracy with the second unit and kinetic guns with the fifth |
| Reactor boosters (A) | **10** per platform |
| Shield capacitors (A) | **10** per platform |
| Shield hardeners (A) | **5** per platform |
| Regenerative Hull Tissue (A) | **10 per section, 20 per platform** |
| Free auxiliary slots (A) | **110 of 160** |

The design honors Admiral Pavel Nakhimov, one of the commanders who led the defense of Sevastopol. [Museum of the Defense of Sevastopol](https://sevmuseum.ru/scientific-activity/article/litsa-goroda/pavel-stepanovich-nakhimov/)

### Marshal Chuikov disruptor platform

**Mission.** Engage corvettes that break through to the station. Nakhimov opens fire on approach and Chuikov joins at range 39. Disruptors partially bypass shields and armor. A hit slows shield, armor and hull regeneration for 10 days.

| Component | Earlier build · [current equipment](#platform-equipment-at-the-cruiser-stage) |
|---|---|
| Hull and sections | Soviet defense platform with 2 identical light sections |
| Weapons (S) | 4 small disruptors per section, 8 total |
| Defenses per section (M) | 2 shields, 2 armor plates and 6 slots reserved for hull reinforcement |
| Combat computer | The Soviet platform’s computer adds 25% fire rate and raises small disruptor tracking from 60% to 75% before sensor bonuses |
| Auxiliary fire control (A) | **0**. Disruptors have 100% base accuracy |
| Reactor boosters (A) | **10** per platform |
| Shield capacitors (A) | **10** per platform |
| Shield hardeners (A) | **5** per platform |
| Regenerative Hull Tissue (A) | **10 per section, 20 per platform** |
| Free auxiliary slots (A) | **115 of 160** |

The design honors Marshal Vasily Chuikov. Under his command, the 62nd Army held Stalingrad in close-quarters street fighting. [Presidential Library on Chuikov](https://www.prlib.ru/Great_Russia/military_XX/Chuykov) · [Close combat in the 62nd Army](https://29.mchs.gov.ru/deyatelnost/press-centr/vse_novosti/2197592)

### Admiral Gorshkov missile platform

**Mission.** Fire on approaching ships, including missile corvettes that stay outside Nakhimov’s range. Eight small launchers deliver a heavy opening salvo. Standard missiles gain evasion from tier II onward.

| Component | Earlier build · [current equipment](#platform-equipment-at-the-cruiser-stage) |
|---|---|
| Hull and sections | Soviet defense platform with 2 identical light sections |
| Weapons (S) | 4 small anti-ship missile launchers per section, 8 total |
| Range with hull bonus | 130 |
| Defenses per section (M) | 2 shields, 2 armor plates and 6 slots reserved for hull reinforcement |
| Combat computer | The Soviet platform’s computer adds 25% fire rate and raises missile tracking from 25% to 40% before sensor bonuses |
| Auxiliary fire control (A) | **0**. Missiles have 100% base accuracy |
| Reactor boosters (A) | **10** per platform |
| Shield capacitors (A) | **10** per platform |
| Shield hardeners (A) | **5** per platform |
| Regenerative Hull Tissue (A) | **10 per section, 20 per platform** |
| Free auxiliary slots (A) | **115 of 160** |

The design honors Admiral of the Fleet of the Soviet Union Sergey Gorshkov, under whose leadership missiles became a mainstay of naval firepower. [Central Naval Museum](https://navalmuseum.ru/news?id=149)

### Admiral Makarov torpedo platform

The [90-platform standard](FLEET_COMPOSITIONS_EN.md#90-platform-standard-with-proton-launchers) uses ten Makarovs to engage large targets with proton launchers at long range and space torpedoes up close. The previous perimeter had five Makarovs with four space torpedo launchers each. Keep the design name when upgrading.

| Component | Earlier build · [current equipment](#platform-equipment-at-the-cruiser-stage) |
|---|---|
| Hull and sections | Soviet defense platform with 2 identical missile sections |
| Weapons per section (G) | 1 space torpedo launcher and 1 proton launcher, **2 + 2** per platform |
| Defenses per section (M) | 2 shields III, 2 armor plates III and 6 Crystal-Infused Plating I modules |
| Reactor and sensors | Antimatter Reactor and Subspace Sensors |
| Combat computer | Advanced Combat Computer (Platform) |
| Reactor boosters III (A) | **10 per section, 20 per platform** |
| Auxiliary fire control (A) | **5** per platform. Proton launcher accuracy rises from 75% to 100% before target evasion |
| Shield capacitors (A) | 5 per section, **10** per platform |
| Shield hardeners (A) | **5** per platform |
| Reactive armor (A) | **5** per platform |
| Regenerative Hull Tissue (A) | **10 per section, 20 per platform** |
| Free auxiliary slots (A) | **95 of 160** |

With the hull bonus (+30%) and a Target Uplink Computer on the starbase (+50%), the calculated ranges are 0–54 for space torpedoes and 45–216 for proton launchers. Measure range from the platform.

Vice Admiral Stepan Makarov commanded the Veliky Knyaz Konstantin. In January 1878, boats from that ship achieved the first wartime sinking of an enemy vessel with torpedoes. [Presidential Library on Makarov](https://www.prlib.ru/node/618926) · [RB_ST missile section](../../RB_ST/mod/common/section_templates/rb_st_military_station_small.txt)

### Admiral Ushakov medium artillery platform

**Mission.** Engage destroyers and cruisers as they approach the station. Kinetic guns open fire on shields and plasma weapons damage armor and hulls at closer range.

| Component | Earlier build · [current equipment](#platform-equipment-at-the-cruiser-stage) |
|---|---|
| Hull and sections | Soviet defense platform with 2 identical medium sections |
| Weapons per section (M) | 1 medium kinetic gun and 1 medium plasma weapon |
| Platform total | 2 medium kinetic guns and 2 medium plasma weapons |
| Range with hull bonus | 97.5 for kinetic guns and 78 for plasma weapons |
| Defenses per section (M) | 2 shields, 2 armor plates and 6 slots reserved for hull reinforcement |
| Combat computer | The Soviet platform’s computer adds 25% fire rate. Tracking before sensor bonuses is 45% for kinetic guns and 35% for plasma weapons |
| Auxiliary fire control (A) | **5**. Before target evasion, plasma weapons reach 100% accuracy with the fourth unit and kinetic guns with the fifth |
| Reactor boosters (A) | **10** per platform |
| Shield capacitors (A) | **10** per platform |
| Shield hardeners (A) | **5** per platform |
| Regenerative Hull Tissue (A) | **10 per section, 20 per platform** |
| Free auxiliary slots (A) | **110 of 160** |

The design honors Admiral Fyodor Ushakov, commander of the Russian squadron at the Battle of Cape Tendra. [National Guard Museum](https://museum.rosguard.gov.ru/news/article/11-sentyabrya--den-pobedy-russkoj-eskadry-pod-komandovaniem-ff-ushakova-nad-tureckoj-eskadroj-u-mysa-tendra-1790-god)

### Marshal Voronov heavy artillery platform

**Mission.** Weaken the shields of approaching cruisers before they enter medium battery range. Large guns deliver powerful salvos against less agile targets. Ushakov handles the escort destroyers.

| Component | Earlier build · [current equipment](#platform-equipment-at-the-cruiser-stage) |
|---|---|
| Hull and sections | Soviet defense platform with 2 identical heavy sections |
| Weapons (L) | 1 large kinetic gun per section, 2 total |
| Range | Maximum of 130 with the hull bonus and a base minimum of 45 |
| Defenses per section (M) | 2 shields, 2 armor plates and 6 slots reserved for hull reinforcement |
| Combat computer | The Soviet platform’s computer adds 25% fire rate and raises kinetic gun tracking from 5% to 20% before sensor bonuses |
| Sensors | Use the best available. Tracking reaches 35% with standard sensors and this computer |
| Auxiliary fire control (A) | **5**. Raises accuracy for both guns from 75% to 100% before target evasion |
| Reactor boosters (A) | **10** per platform |
| Shield capacitors (A) | **10** per platform |
| Shield hardeners (A) | **5** per platform |
| Regenerative Hull Tissue (A) | **10 per section, 20 per platform** |
| Free auxiliary slots (A) | **110 of 160** |

The design honors Chief Marshal of Artillery Nikolai Voronov, who coordinated artillery operations at Stalingrad. [Military Historical Museum of Artillery](https://museum-artillery.ru/ru/temporal/exhibitions-archive/voronov.html)

### Marshal Rokossovsky heavy laser platform

**Mission.** Attack cruiser armor at long range. Voronov’s heavy kinetic guns strip shields and Rokossovsky’s lasers damage the exposed armor.

| Component | Earlier build · [current equipment](#platform-equipment-at-the-cruiser-stage) |
|---|---|
| Hull and sections | Soviet defense platform with 2 identical heavy sections |
| Weapons (L) | 1 large laser per section, 2 total |
| Range with hull bonus | 104. Large lasers have no minimum range |
| Defenses per section (M) | 2 shields, 2 armor plates and 6 slots reserved for hull reinforcement |
| Combat computer | The Soviet platform’s computer adds 25% fire rate and raises laser tracking from 5% to 20% before sensor bonuses |
| Sensors | Use the best available. Standard sensors add up to 15 tracking points |
| Auxiliary fire control (A) | **2**. Raises accuracy for both lasers from 90% to 100% before target evasion |
| Reactor boosters (A) | **10** per platform |
| Shield capacitors (A) | **10** per platform |
| Shield hardeners (A) | **5** per platform |
| Regenerative Hull Tissue (A) | **10 per section, 20 per platform** |
| Free auxiliary slots (A) | **113 of 160** |

The design honors Marshal of the Soviet Union Konstantin Rokossovsky. In July 1943, the Central Front under his command defended the northern flank of the Kursk salient and stopped the German 9th Army. [Artillery Museum on the Battle of Kursk](https://museum-artillery.ru/ru/temporal/exhibitions-archive/kurskaya-bitva.html)

### Marshal Govorov point-defense platform

**Mission.** Intercept missiles and strike craft approaching the station or neighboring platforms once they enter defensive range.

| Component | Earlier build · [current equipment](#platform-equipment-at-the-cruiser-stage) |
|---|---|
| Hull and sections | Soviet defense platform with 2 identical point-defense sections |
| Weapons per section (P) | 2 point-defense systems and 2 flak batteries |
| Platform total | 4 point-defense systems and 4 flak batteries |
| Defenses per section (M) | 2 shields, 2 armor plates and 6 slots reserved for hull reinforcement |
| Combat computer | The Soviet platform’s computer adds 25% fire rate and 15 tracking points to both weapon types |
| Sensors | Use the best available. Standard sensors add up to 15 tracking points |
| Auxiliary fire control (A) | **5**. Raises point-defense and flak accuracy from 75% to 100% before target evasion |
| Reactor boosters (A) | **10** per platform |
| Shield capacitors (A) | **10** per platform |
| Shield hardeners (A) | **5** per platform |
| Regenerative Hull Tissue (A) | **10 per section, 20 per platform** |
| Free auxiliary slots (A) | **110 of 160** |

### Marshal Pokryshkin fighter platform

**Mission.** Intercept incoming strike craft. Against ships, fighters attack agile targets beyond the range of Nakhimov’s small guns. Govorov handles missile interception.

| Component | Earlier build · [current equipment](#platform-equipment-at-the-cruiser-stage) |
|---|---|
| Hull and sections | Soviet defense platform with 2 identical hangar sections |
| Hangars (H) | 1 hangar per section, 2 total, both operating the same fighter type |
| Air group | Up to 8 fighters per hangar, 16 total. Together the hangars replace 1 craft per day at the base rate |
| Defenses per section (M) | 2 shields, 2 armor plates and 6 slots reserved for hull reinforcement |
| Auxiliary fire control (A) | **0**. Fighters have 100% base accuracy |
| Reactor boosters (A) | **10** per platform |
| Shield capacitors (A) | **10** per platform |
| Shield hardeners (A) | **5** per platform |
| Regenerative Hull Tissue (A) | **10 per section, 20 per platform** |
| Free auxiliary slots (A) | **115 of 160** |

The design honors Marshal of Aviation Alexander Pokryshkin, commander of the 9th Guards Fighter Aviation Division. [Central Air Force Museum](https://cmvvs.ru/muzejnaya-deyatelnost/alleya-geroe-aviatorov/pokryshkin.html)

### Admiral Spiridov long-range missile platform

**Mission.** Open fire at range 156 and support [Admiral Gorshkov](#admiral-gorshkov-missile-platform) as the target reaches 130. Swarmer missiles have no evasion but have more armor and hull than standard missiles, so they may take more hits to intercept.

| Component | Earlier build · [current equipment](#platform-equipment-at-the-cruiser-stage) |
|---|---|
| Hull and sections | Soviet defense platform with 2 identical medium sections |
| Weapons (M) | 2 swarmer missile launchers per section, 4 total |
| Range with hull bonus | 156 |
| Defenses per section (M) | 2 shields, 2 armor plates and 6 slots reserved for hull reinforcement |
| Combat computer | The Soviet platform’s computer adds 25% fire rate and raises swarmer missile tracking from 30% to 45% before sensor bonuses |
| Sensors | Use the best available. Standard sensors add up to 15 tracking points, bringing swarmer missiles to 60% with this computer |
| Auxiliary fire control (A) | **0**. Swarmer missiles have 100% base accuracy |
| Reactor boosters (A) | **10** per platform |
| Shield capacitors (A) | **10** per platform |
| Shield hardeners (A) | **5** per platform |
| Regenerative Hull Tissue (A) | **10 per section, 20 per platform** |
| Free auxiliary slots (A) | **115 of 160** |

**Rate of fire.** Each of Spiridov’s four swarmer launchers fires twice in the time it takes Gorshkov’s eight small launchers to complete one average cycle. With equal fire rate bonuses, both platforms average eight launches in that time.

**In-game check.** Field two Gorshkov platforms in the first battle and one Gorshkov alongside one Spiridov in the second. Compare missile damage over the same interval against the same fleet with point defense.

The design honors Admiral Grigory Spiridov, one of the commanders at the [Battle of Chesma in 1770](https://navalmuseum.ru/news/memorable?id=536). The [Chesma missile destroyer](#chesma-missile-destroyer) takes its name from the same battle. Both designs use swarmer missiles.

### Marshal Kazakov heavy plasma platform

**Mission.** Damage the armor and hulls of large ships after [Marshal Voronov](#marshal-voronov-heavy-artillery-platform) weakens their shields. Heavy plasma weapons open fire at range 104 and [Admiral Ushakov’s](#admiral-ushakov-medium-artillery-platform) medium plasma weapons join at 78. When a target closes inside the heavy plasma minimum range, [Marshal Rokossovsky’s](#marshal-rokossovsky-heavy-laser-platform) lasers can keep firing.

Plasma weapons deal 200% of base damage to armor, 150% to hulls and only 25% to shields. Kazakov depends on the other platforms to strip shields quickly.

| Component | Earlier build · [current equipment](#platform-equipment-at-the-cruiser-stage) |
|---|---|
| Hull and sections | Soviet defense platform with 2 identical heavy sections |
| Weapons (L) | 1 large plasma weapon per section, 2 total |
| Range | Maximum of 104 with the hull bonus and a base minimum of 45 |
| Defenses per section (M) | 2 shields, 2 armor plates and 6 slots reserved for hull reinforcement |
| Combat computer | The Soviet platform’s computer adds 25% fire rate and raises plasma tracking from 5% to 20% before sensor bonuses |
| Sensors | Use the best available. Standard sensors add up to 15 tracking points |
| Auxiliary fire control (A) | **4**. Raises accuracy for both plasma weapons from 80% to 100% before target evasion |
| Reactor boosters (A) | **10** per platform |
| Shield capacitors (A) | **10** per platform |
| Shield hardeners (A) | **5** per platform |
| Regenerative Hull Tissue (A) | **10 per section, 20 per platform** |
| Free auxiliary slots (A) | **111 of 160** |

**In-game check.** Test two pairs against the same cruiser group. Pair Voronov with Rokossovsky first, then with Kazakov. Compare damage to armor and hull over the same interval and record how often targets move inside the plasma weapons’ minimum range.

The design honors Marshal of Artillery [Vasily Kazakov](https://www.marshalkazakov.ru/index.php?id=cv&page=bio). [Konstantin Rokossovsky commanded the Central Front and Nikolai Voronov represented Stavka](https://docs.historyrussia.org/ru/nodes/307008) at Kursk. The battle ties the names of all three heavy platforms together.

### General Rodimtsev autocannon platform

**Mission.** Stop agile corvettes that reach the station. Autocannons deal 150% of base damage to shields, 125% to hulls and only 25% to armor. All eight small slots carry autocannons. [Admiral Nakhimov’s](#admiral-nakhimov-close-defense-platform) lasers and [Marshal Pokryshkin’s](#marshal-pokryshkin-fighter-platform) fighters should damage armor on approach. [Marshal Chuikov’s](#marshal-chuikov-disruptor-platform) disruptors can bypass some of the remaining armor.

| Component | Earlier build · [current equipment](#platform-equipment-at-the-cruiser-stage) |
|---|---|
| Hull and sections | Soviet defense platform with 2 identical light sections |
| Weapons (S) | 4 small autocannons per section, 8 total |
| Range with hull bonus | 39 |
| Defenses per section (M) | 2 shields, 2 armor plates and 6 slots reserved for hull reinforcement |
| Combat computer | The Soviet platform’s computer adds 25% fire rate and raises autocannon tracking from 75% to 90% before sensor bonuses |
| Sensors | Basic radar with this computer provides enough tracking against targets with up to 90% evasion |
| Auxiliary fire control (A) | **3**. Raises accuracy for all eight autocannons from 85% to 100% before target evasion |
| Reactor boosters (A) | **10** per platform |
| Shield capacitors (A) | **10** per platform |
| Shield hardeners (A) | **5** per platform |
| Regenerative Hull Tissue (A) | **10 per section, 20 per platform** |
| Free auxiliary slots (A) | **112 of 160** |

**In-game check.** On a copy of the save, test two reinforcements for the same perimeter against the same corvette group. Add Rodimtsev in one battle and another Nakhimov in the other. Compare garrison losses and count the corvettes that reach range 39 with armor intact.

The design honors General Alexander Rodimtsev. In September 1942, his 13th Guards Rifle Division [reinforced Vasily Chuikov’s 62nd Army in central Stalingrad](https://umc-gochs34.ru/news/?i=285&t=82). In this perimeter both platforms engage at range 39.
