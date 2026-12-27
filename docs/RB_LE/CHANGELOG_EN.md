# Leader Editor — changelog

## Contents

- [Version 1.1.1](#version-111)
- [Version 1.1.0](#version-110)
- [Preparation for Stellaris 4.6.2](#preparation-for-stellaris-462)
- [Dossier menu design](#dossier-menu-design)
- [Artwork in progress](#artwork-in-progress)
- [Version 1.0.0](#version-100)
- [Version 0.2.3](#version-023)
- [Version 0.2.2](#version-022)
- [Version 0.2.1](#version-021)
- [Version 0.2.0](#version-020)
- [Version 0.1.13](#version-0113)
- [Version 0.1.12](#version-0112)
- [Version 0.1.11](#version-0111)
- [Version 0.1.10](#version-0110)
- [Version 0.1.9](#version-019)
- [Version 0.1.8](#version-018)
- [Version 0.1.7](#version-017)
- [Version 0.1.6](#version-016)
- [Version 0.1.5](#version-015)
- [Version 0.1.4](#version-014)
- [Version 0.1.3](#version-013)
- [Version 0.1.2](#version-012)
- [Version 0.1.1](#version-011)
- [Version 0.1.0](#version-010)
- [Version 0.0.19](#version-0019)
- [Version 0.0.18](#version-0018)
- [Version 0.0.17](#version-0017)
- [Version 0.0.16](#version-0016)
- [Version 0.0.15](#version-0015)
- [Version 0.0.14](#version-0014)
- [Version 0.0.13](#version-0013)
- [Version 0.0.12](#version-0012)
- [Version 0.0.11](#version-0011)
- [Version 0.0.10](#version-0010)
- [Version 0.0.9](#version-009)
- [Version 0.0.8](#version-008)
- [Version 0.0.7](#version-007)
- [Version 0.0.6](#version-006)
- [Version 0.0.5](#version-005)
- [Version 0.0.4](#version-004)
- [Version 0.0.3](#version-003)
- [Version 0.0.2](#version-002)
- [Version 0.0.1](#version-001)
- [Vanilla research](#vanilla-research)

## Version 1.1.1

- Enabled shared storage with `optimize_memory` for 115 parameterless effects and 1,545 parameterless triggers. This covers repeated checks and actions in trait, occupation, portrait and dossier menus. [Specification and memory measurements](TZ_MEMORY_EN.md)
- Updated authored scripts, trait and occupation generation, pagination checks, descriptors and local Workshop description. Added a [directive check](../../Instruments/RB_LE_Build_Support/check_memory.py). Static analysis counted 8,191,286 assignment nodes with full expansion and 1,353,478 with sharing.
- The repeat build matched byte for byte. Only directives in 21 files and the version number changed in the package compared with 1.1.0. Checks covered 793 grant options, 797 removals, 101 occupations and 31,494 preview variants. Actual memory usage requires in-game measurement.

## Version 1.1.0

- Rebuilt trait, occupation and portrait catalogues for Stellaris 4.6.2 (9281). Two elf ruler outfits add 94 humanoid appearance combinations.
- Occupation sources now account for the volcanic exotic-gas zone and current construction requirements. Updated four trait cards, a conditional scientist description and negative-trait ruler icon variants.
- Added a reproducible shared-parser build with JSON rules, a version comparison and a separate candidate package. [Build guide](../../Instruments/RB_LE_Build_Support/README_EN.md)
- A playtest on 4.6.2 confirmed that edited human and arthropoid appearances could be applied and recognized. The session log contained no Leader Editor errors. The release uses the game files from the tested 1.0.1 build with the descriptor version raised to 1.1.0.

## Preparation for Stellaris 4.6.2

Drafted requirements for a full rebuild using the shared parser. The draft covers JSON authoring rules, portrait comparison down to individual layer variants, and review of changes affecting menus, occupations and tooltips. [Draft requirements](../../Instruments/RB_LE_Build_Support/TZ_EN.md)

## Dossier menu design

Drafted negative trait grant requirements for Stellaris 4.6.1. They group 49 families into five sections and specify eligibility for 90 rank entries. Obelisk’s Curse is available only for removal from a leader who has it. [Draft requirements](NEGATIVE_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md)

Specified recipients for all 39 unique-leader destiny trait IDs. The design lists class or specialization for 31 transferable traits and explains the eight personal restrictions. [Grant rules and exceptions](DESTINY_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md#unique-leader-traits)

Drafted the grant menu for the 85 destiny trait IDs in Stellaris 4.6.1. The four branches specify recipients, visibility, ranks and checks after granting. [Destiny Traits requirements](DESTINY_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md)

Drafted the display order for basic level-up traits. Council traits form one continuous group, followed by the six mutually exclusive occupation traits. [Level-up trait display order](BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_EN.md#level-up-trait-display-order)

The specification defines a single veteran trait list with wraparound navigation and up to ten traits per page. Related traits appear together. Mutually exclusive choices share a page whenever the group fits. [Veteran Traits](DOSSIER_MENU_REQUIREMENTS_EN.md#veteran-traits)

The specification adds Veteran Class below Traits. It lists the choices for each base class and describes how to switch specializations through Remove Traits. [Veteran Class](DOSSIER_MENU_REQUIREMENTS_EN.md#veteran-class)

The specification describes one-click removal of any vanilla trait the selected leader holds. It covers ranks, tooltips for one-time effects and navigation when the list becomes empty. [Trait removal](DOSSIER_MENU_REQUIREMENTS_EN.md#trait-removal)

Updated the catalog specification. Section and navigation buttons show only text, and each trait row shows one icon for the offered rank. The first hover displays the vanilla description, effects and the reason for an inactive bonus marked with a cross. [Trait option tooltip](BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_EN.md#trait-option-tooltip)

The 0.1.1 design covers all nine sections of the basic Add Traits catalog. Both ranks of Planar Theorist serve as an icon test case in the complete build. [Catalog scope](BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_EN.md#how-to-read-the-tables)

The Add Traits and Remove Traits design now places the assembled vanilla icon before the trait name. Each rank uses its own layers and evaluates their visibility for the selected leader. [Icons in trait menu rows](BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_EN.md#icons-in-trait-menu-rows)

The design and CSV now group six basic traits without a confirmed vanilla grant under Special traits. The design records species requirements for the six unique traits of named characters. The three states of Azaryn’s nuclei are reference entries. Planar Theorist I is available to scientists in any role with Astral Planes and `tech_rift_sphere`. [Trait requirements](BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_EN.md)

Restored technology, tradition and building requirements in the basic trait menu design. The table records rank-specific conditions and distinguishes alternative routes for Backup Clone and Synthetic. Event completion is optional. [Visibility requirements](BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_EN.md#empire-progression-and-grant-sources)

Clarified portrait selection. Every visit starts on the first option for each control. Cancel preserves the original appearance and Accept saves the displayed preview. Added counts from the vanilla 4.6.0 files for all five appearance controls. [Parameters and checks](DOSSIER_MENU_REQUIREMENTS_EN.md#portrait-editor-prototype)

The portrait editor specification now proposes a test for choosing phenotype, texture, hairstyle and clothing separately. It covers both first-time editing of a vanilla leader and reopening a previously chosen combination. [Portrait editor prototype](DOSSIER_MENU_REQUIREMENTS_EN.md#portrait-editor-prototype)

Added Change portrait to the Personal details menu structure. The prototype specification now defines command visibility and how to verify preview, cancellation and application of a single appearance change. [Portrait editor prototype](DOSSIER_MENU_REQUIREMENTS_EN.md#portrait-editor-prototype)

Refined the portrait preview design for Personal details. The controls cycle through variants in the leader's current portrait set. Unique appearances cannot be edited. The specification records outstanding technical questions and verification scenarios. [Personal details](DOSSIER_MENU_REQUIREMENTS_EN.md#personal-details)

Added Change gender to the dossier specification for every selected leader. The screen offers the other two vanilla values regardless of species, empire or unique character status. [Personal details](DOSSIER_MENU_REQUIREMENTS_EN.md#personal-details)

Confirmed the Change personal ethic command. The specification gives Rejuvenate and Age up steps of 1, 5, 10, 50 and 100 years. Rejuvenation can bring organic leaders down to age 16 and synthetic leaders down to age 0. [Personal details](DOSSIER_MENU_REQUIREMENTS_EN.md#personal-details)

Updated the labels to Add Traits and Remove Traits. The first-stage specification gives both catalogs only Back and Exit. Future removal covers every trait held by the selected leader, including traits outside the Add Traits catalog.

The specification records four dossier sections, a shared menu for adding and removing traits, and separate XP and level actions. Changes to personal ethics and age are proposed for discussion. [Menu structure and personal details proposal](DOSSIER_MENU_REQUIREMENTS_EN.md)

## Artwork in progress

The Leader Editor cover was approved for Steam Workshop. The [artwork integration specification](ARTWORK_INTEGRATION_0_2_1_EN.md) covers all 17 images, maps illustrations to events and identifies the screens that show a leader portrait.

The Personnel Department decision icon was approved. The Steam Workshop cover draft shows a personnel officer adding a third gold chevron to an avian commander’s dossier. [512 × 512 cover](artwork/thumbnail.png) · [Source](artwork/rb_le_workshop_cover.png)

The Negative Traits illustration of the bribery inquiry was approved. The draft icon for the Personnel Department planetary decision shows a green dossier bearing the same gold emblem as the personnel file cover. [Source](artwork/rb_le_decision_personnel_department.png) · [In-game size 45 × 45](artwork/rb_le_decision_personnel_department_45x45.png)

The Peacekeeper medal ceremony was approved for Destiny Traits. The Negative Traits draft illustrates the Corrupt trait. A personnel officer shows a governor footage of him accepting a bribe at a freight terminal. [Source](artwork/rb_le_negative_traits.png) · [450 × 150 preview](artwork/rb_le_negative_traits_450x150.png)

A new Destiny Traits draft depicts the Peacekeeper trait. A mediator receives a medal before a packed assembly. The screen behind her shows the former enemies signing their peace treaty in her presence. [Source](artwork/rb_le_destiny_traits_peacekeeper.png) · [450 × 150 preview](artwork/rb_le_destiny_traits_peacekeeper_450x150.png)

In the second Destiny Traits draft, the leader activates a planetary shield as a fragment of the moon strikes above the capital. The witness and a member of the review board appear at the left edge of the archival image. [Source](artwork/rb_le_destiny_traits_v2.png) · [450 × 150 preview](artwork/rb_le_destiny_traits_v2_450x150.png)

The second Veteran Traits draft was approved. The Destiny Traits draft shows an avian ambassador recalling first contact before a review board. An archival photograph captures the moment the two envoys reached out to one another. [Source](artwork/rb_le_destiny_traits.png) · [450 × 150 preview](artwork/rb_le_destiny_traits_450x150.png)

In the second Veteran Traits draft, all three officers wear well-kept fleet uniforms and study the replay with serious expressions. The officer on the right sits upright and watches the convoy turn. [Source](artwork/rb_le_veteran_traits_v2.png) · [450 × 150 preview](artwork/rb_le_veteran_traits_v2_450x150.png)

The Basic Traits banner was approved. The Veteran Traits draft shows an evacuation debrief. A veteran officer uses a holographic replay to show two colleagues how they guided three transports through a debris field. [Source](artwork/rb_le_veteran_traits.png) · [450 × 150 preview](artwork/rb_le_veteran_traits_450x150.png)

The Traits banner with removable tokens was approved. The Basic Traits draft is the first photograph in the assessment series. A candidate plots a course on a star chart while an examiner observes with a slate in hand. [Source](artwork/rb_le_basic_traits.png) · [450 × 150 preview](artwork/rb_le_basic_traits_450x150.png)

The Experience and Level draft was approved with the album on the left and the level badge on the right. The Traits draft pairs an avian leader’s portrait with three removable rank I tokens based on the in-game trait icons. [Source](artwork/rb_le_traits.png) · [450 × 150 preview](artwork/rb_le_traits_450x150.png)

The third Experience and Level draft places four photographs and two empty mounts on the left page. The large three-chevron level badge returns to the right page, above an experience gauge with four of its six segments lit. [Source](artwork/rb_le_experience_album_v2.png) · [450 × 150 preview](artwork/rb_le_experience_album_v2_450x150.png)

The second Experience and Level draft shows four photographs from the leader’s career and two empty photo mounts on the right page. Each photograph corresponds to one of the four illuminated segments on the six-segment experience gauge. [Source](artwork/rb_le_experience_album.png) · [450 × 150 preview](artwork/rb_le_experience_album_450x150.png)

The former occupation banner was approved. The Experience and Level draft shows an expedition leader tracing a route on a star chart for a junior officer. The facing page displays the leader’s level insignia and experience gauge. [Source](artwork/rb_le_experience_and_level.png) · [450 × 150 preview](artwork/rb_le_experience_and_level_450x150.png)

The Change Age banner was approved. The new former occupation draft shows a metallurgist’s personnel file, with a foundry photograph and an old work badge beside the leader’s official portrait. [Source](artwork/rb_le_former_occupation.png) · [450 × 150 preview](artwork/rb_le_former_occupation_450x150.png)

The Change Personal Ethic banner was approved. The Change Age draft shows three service portraits of the same leader at different ages in an open personnel file. [Source](artwork/rb_le_change_age.png) · [450 × 150 preview](artwork/rb_le_change_age_450x150.png)

Approved the Personnel File banner. Drafted the personal ethic selection banner, showing an archivist moving the egalitarian token from its case into the leader’s record. All eight tokens use the base game’s ethics icons as references. [Artwork](artwork/rb_le_personal_ethic.png) · [450 × 150 preview](artwork/rb_le_personal_ethic_450x150.png)

Approved the Scientists’ Register. Drafted the Personnel File banner. An archivist opens a folder bearing the personnel service emblem. Its first page shows a homeworld, career milestones and aptitude badges. [Artwork](artwork/rb_le_personal_dossier.png) · [450 × 150 preview](artwork/rb_le_personal_dossier_450x150.png)

Approved the revised Ruler’s Dossier and Commanders’ Register. Drafted the Scientists’ Register with eight researchers and an open file for the selected xenobiologist. The file includes a field photograph and two scientific aptitude badges. [Artwork](artwork/rb_le_scientist_dossiers.png) · [450 × 150 preview](artwork/rb_le_scientist_dossiers_450x150.png)

Redrew the Ruler’s Dossier as a personnel file. The spread pairs the head of state’s formal portrait with an archival image of her address to the assembly and two aptitude badges. [Artwork](artwork/rb_le_ruler_dossier.png) · [450 × 150 preview](artwork/rb_le_ruler_dossier_450x150.png)

Redrew the Commanders’ Register to match the Officials’ Register. One of eight officers is selected. Her open file includes a photograph from the bridge, aptitude badges and a fleet manoeuvre diagram. [Artwork](artwork/rb_le_commander_dossiers.png) · [450 × 150 preview](artwork/rb_le_commander_dossiers_450x150.png)

Drafted a second Officials’ Register banner. Beside a roster of eight civil officials, the selected ambassador’s dossier shows previous postings and proficiency in negotiation and administration. [Artwork](artwork/rb_le_official_dossiers.png) · [450 × 150 preview](artwork/rb_le_official_dossiers_450x150.png)

Drafted the Officials’ Register banner. A planetary administrator and a port engineer review a freight terminal. A scale model on the table matches the cargo gantry outside the window. [Artwork](artwork/rb_le_official_register.png) · [450 × 150 preview](artwork/rb_le_official_register_450x150.png)

The flagship bridge scene was approved for the Commanders’ Register. The commander takes the watch officer’s report as the squadron holds formation in orbit. [Artwork](artwork/rb_le_commander_register.png) · [450 × 150 preview](artwork/rb_le_commander_register_450x150.png)

The address to the delegates was approved for the Ruler's Record banner. The state emblem appears on the standard, lectern and ruler's sash. [Artwork](artwork/rb_le_ruler_address.png) · [450 × 150 preview](artwork/rb_le_ruler_address_450x150.png)

Drafted the Ruler's Record banner showing the head of state signing the register on taking office. [Artwork](artwork/rb_le_ruler_record.png) · [450 × 150 preview](artwork/rb_le_ruler_record_450x150.png)

The Personnel Department ID handover scene was approved for the main menu.

Created a second Personnel Department banner draft. A personnel officer hands a new recruit their ID card, with their dossier open on the desk. [Artwork](artwork/rb_le_personnel_department_intake.png) · [Game-size preview, 450 × 150](artwork/rb_le_personnel_department_intake_450x150.png)

- Created the first Personnel Department illustration, showing an imperial archive and a terminal retrieving an officer’s file. [Source image](artwork/rb_le_personnel_department.png) · [450 × 150 preview](artwork/rb_le_personnel_department_450x150.png)

## Version 1.0.0

Released build 0.2.3 as 1.0.0 after a final check in Stellaris 4.6.1. The game log showed no Leader Editor errors when changing a leader’s gender or cycling through appearance options.

Prepared the Steam Workshop description in [English](WORKSHOP_DESCRIPTION_EN.txt) and [Russian](WORKSHOP_DESCRIPTION_RU.txt).

## Version 0.2.3

Change Gender now takes place in an operating theatre. The portrait editor shows the leader in a beauty salon both when selecting a feature and when cycling its variants. [Portrait screen backgrounds](PORTRAIT_ROOMS_0_2_3_EN.md)

## Version 0.2.2

- Personal Details, Change Gender, Background and both portrait editing screens now show the live portrait in a Personnel Department interview room with an open file on the terminal. [Interview room artwork](INTERVIEW_ROOM_0_2_2_EN.md)

## Version 0.2.1

- The launcher and Steam Workshop use the Leader Editor cover. The Personnel Department planetary decision has a personnel file icon.
- Added 15 illustrations across 69 screens. Each leader register has its own artwork. Trait subcategories and pages use their section’s illustration. Five personal details and appearance screens display a live portrait. [Event mapping](ARTWORK_INTEGRATION_0_2_1_EN.md#event-illustration-mapping)

## Version 0.2.0

- The verified 0.1.13 build is now version 0.2.0.

## Version 0.1.13

- The Russian tooltips for adding and removing Disorganized I and II now describe the troops’ conduct in terms that apply to any commander. This removes the `[Root.GetHisHer]` lookup from those tooltips.

## Version 0.1.12

- When adding or removing either rank of Disorganized, the Russian description now looks up the selected leader’s pronoun. The generator checks English and Russian for substitutions, including those in referenced localization strings.
- Planet and sector effects for Lawless, Corrupt and other traits that affect crime now look up the modifier label on the selected leader’s empire.

## Version 0.1.11

Add Traits now includes Negative Traits. Five lists cover 49 families and 90 vanilla trait IDs across their ranks. Granting an upgrade replaces the previous rank and preserves pending level-up choices. A leader who already has Obelisk’s Curse can have it removed. [Catalog and eligibility](NEGATIVE_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md)

## Version 0.1.10

- The Harkaloid Organ grant and removal tooltips read accumulated lifespan only for a leader with a combat counter. Before any days accrue, they show the vanilla explanation of the effect.
- Conditional tooltip lines read numeric bonuses from the selected leader’s owner. For Harkaloid Organ this supplies the accumulated years and the colony ideological reach percentage from current wars.

## Version 0.1.9

- Added four Destiny Traits branches to Add Traits. Available options depend on the selected leader and empire. Empty branches are hidden. Granting a trait refreshes the list and preserves the pending vanilla level-up choice.
- Of the 39 unique-leader IDs, 31 can be granted to eligible regular leaders. Eight personal IDs require proof of identity. Two stay hidden from the grant menu because the game retains no reliable identifier for their holders. Kronen can upgrade from rank I to rank II, replacing the earlier rank.

## Version 0.1.8

The basic level-up list starts with general traits, followed by class traits without alternatives and then mutually exclusive class pairs. All 32 council trait families appear together next, including the four ship focuses. The six occupation traits close the list.

## Version 0.1.7

Related traits now appear together within each Add Traits → Basic Traits section. Visible mutually exclusive choices fit on one page and an upgrade takes its family’s place.

Fixed the tooltips for Righteous and other traits that modify crime. When granting or removing a trait, the game resolves the modifier label against the selected leader’s empire.

## Version 0.1.6

Shortened the Add Traits visibility check, which reached the engine’s trigger depth limit at startup when checking Backup Clone. The menu checks basic and veteran traits directly on the selected leader and shows the button when at least one trait is available.

## Version 0.1.5

The dossier now offers Veteran Class to a leader without a specialization. Choose from four options for the leader’s primary class. To switch, remove the current specialization under Traits → Remove Traits first.

Traits → Add Traits now lists veteran traits with an icon, description and effects for the available rank. The catalog covers 134 families and 355 ranked entries. Related traits appear together. When a mutually exclusive group would cross a page boundary, the group moves to the following page.

## Version 0.1.4

Fixed an issue that left only Back and Exit in Remove Traits even when the leader had several traits. When building the page, the game now checks each trait directly on the selected leader. Add Traits uses the same approach to check grant eligibility.

## Version 0.1.3

Traits → Remove Traits lists the selected leader’s traits, including negative traits, unique traits and subclasses. The editor recognizes 797 vanilla IDs. Each row displays the icon for the current rank. Its tooltip describes the effects and identifies one-time changes the leader keeps.

One click removes the entire current rank and refreshes the list. An empty final page returns to the preceding page. Removing the last trait returns to Traits and hides Remove Traits.

## Version 0.1.2

The editor prepares the visible folders and rows before drawing the catalog. Folder buttons use text, and each trait row displays one icon for the rank on offer. The editor rechecks eligibility when granting the trait.

Hovering over any of the 251 basic trait entries shows its name, rank, vanilla description and effects. Bonuses include their values and scope. When the vanilla icon carries a cross, the tooltip explains how the selected leader’s assignment affects the bonus.

## Version 0.1.1

Traits → Add Traits → Basic Traits now offers nine sections and 251 grantable entries including ranks. The selected leader's current empire, progression requirements, preceding rank and direct opposites determine which entries appear. Granting a trait refreshes the list. An empty section returns to its nearest available ancestor.

Each row shows the localized name and the offered rank's icon assembled from vanilla layers. Conditional markers follow the selected leader. Long lists wrap in both directions with ten available traits per page. [Eligibility table](BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_EN.md) · [Build and verification](../../Instruments/RB_LE_Basic_Traits/README_EN.md)

## Version 0.1.0

Removed the 103 diagnostic entries written to `error.log` when the former occupation catalogue opened. The in-game test of 0.0.19 covered all 101 occupations and three page changes without an `Invalid context switch` error. The release includes the verified branch office checks. [Occupation visibility](DOSSIER_MENU_REQUIREMENTS_EN.md#occupation-visibility-in-460)

## Version 0.0.19

Fixed the branch office owner check in the former occupation catalogue. On colonies without a branch office, the editor skips that check for `criminal`, `dystopian_enforcer`, `enforcer` and `healthcare`. Existing jobs and other sources remain eligible. The diagnostic markers are still enabled for in-game verification. [Occupation visibility](DOSSIER_MENU_REQUIREMENTS_EN.md#occupation-visibility-in-460)

## Version 0.0.18

Opening the former occupation catalogue writes the start and end of the scan to `error.log`, along with each occupation ID immediately before its availability check. Paging does not repeat the trace. The order of the entries shows which occupation the editor was checking when an error occurred. [Catalogue diagnostics](DOSSIER_MENU_REQUIREMENTS_EN.md#occupation-visibility-in-460)

## Version 0.0.17

Fixed two formulas the former occupation catalogue uses to determine whether a subject can host another overlord holding. In 0.0.16 Stellaris rejected dynamic expressions in the `base` field. The generator now starts with a numeric base and adds the empire modifiers and calculated quota through `add`.

A regression check detects the previous error in the generated game files. Nine synthetic cases covered the overlord bonus, the four-holding cap and buildings spread across several colonies. The game log confirmed that both parsing errors were gone. A separate `Invalid context switch` error recurred when the catalogue opened. [Requirements and checks](DOSSIER_MENU_REQUIREMENTS_EN.md#occupation-visibility-in-460)

## Version 0.0.16

Leader registers and the occupation catalogue show Next, Previous, Back and Exit in that order. Both page controls appear when the list has at least two pages. Paging wraps in either direction between the first and last pages.

Back opens the parent of each submenu. Exit closes the entire department. The portrait preview uses the full labels Next variant and Previous variant. Returning from an individual feature keeps the working preview. Returning from the feature list discards it. [Navigation rules](DOSSIER_MENU_REQUIREMENTS_EN.md#navigation-across-all-menus)

## Version 0.0.15

In-game testing confirmed that the selected leader's former occupation changes successfully.

The dossier now includes Background. Players can view the selected leader's former occupation and choose another available to the leader's current empire. The list checks the leader's personal ethic, vanilla scripted assignments and conditions on owned colonies, including inhabited arks. Leaders with the Gestalt Consciousness personal ethic have no Background command.

The catalogue contains 101 occupations and shows up to ten eligible choices per page. Selecting one returns the player to the same leader's updated dossier. Added Russian and English menu text, a rule generator and a check that each button assigns the occupation it displays. [Visibility rules and in-game checks](DOSSIER_MENU_REQUIREMENTS_EN.md#occupation-visibility-in-460)

## Version 0.0.14

Personal details now includes Change gender. The screen shows the selected leader’s portrait, name and current gender. Choosing either of the other two values refreshes the screen. Robots and unique leaders can also use this command.

`game.log` records the leader’s gender after a change, the saved RB_LE appearance number when inspecting Personal details, and the catalogue opened by the portrait editor. The catalogue entry includes the phenotype count and the number of attachment or hairstyle choices for its first phenotype.

In-game testing confirmed that selecting Male switched a vanilla human portrait and opened the male portrait catalogue. [Test result](VANILLA_LEADERS_4_6_0_EN.md#editor-scope-and-character-background)

## Version 0.0.13

Each combination of phenotype, texture, stage, attachment and clothing has its own portrait key. Accept assigns the preview key to the selected leader and reads it back before returning to Personal details. A change to the hairstyle or clothing alone now selects a distinct portrait.

Each control displays Next above Previous. Both directions wrap between the first and last choices, including transitions between phenotypes with different sets of appearance details.

## Version 0.0.12

Accept now applies the displayed portrait key and the chosen attachment and clothing to the selected leader. Before returning to the dossier, the editor reads the portrait key back from the leader. If the game fails to confirm the change, the editor displays a message and restores the previous layer indices. Each application records its result in `game.log`. [Portrait effects](../../RB_LE/mod/common/scripted_effects/rb_le_portrait.txt)

## Version 0.0.11

Fixed the portrait effect chain that reached the Stellaris 4.6.0 nesting limit during startup. Opening the editor, stepping through options and accepting now share one hidden event. It selects the phenotype, checks the control ranges and prepares the preview. The build check follows scripted effects from each menu button. [Editor events](../../RB_LE/mod/events/rb_le_portrait_events.txt)

## Version 0.0.10

Personal details now offers a portrait editor for ordinary leaders across species. It recognises the current appearance and offers the available phenotypes, colours, hairstyles or attachments, clothes and evolution stages. Each visit starts on the first choices. Players can accept the preview or cancel to keep the original appearance. A separate sample species supplies the preview. [Editor behaviour and in-game checks](DOSSIER_MENU_REQUIREMENTS_EN.md#portrait-editor-prototype)

Added a vanilla catalogue generator and a graphics resource check. Five vanilla attachment selectors lack definitions and two stages of `bio7` lack mask textures. The editor offers the remaining available choices for those portraits. [Build and verify the catalogue](../../Instruments/RB_LE_Portraits/README_EN.md)

## Version 0.0.9

Selecting phenotype 2 repeatedly generated a fresh portrait each time. The editor now creates one preview for the selected scientist and reuses it when the player returns to that phenotype. Apply takes the appearance from the displayed preview. The reverse arrow shows the scientist's original portrait for comparison. Matching hair, clothes and colours after application requires an in-game check. [Portrait preview test](DOSSIER_MENU_REQUIREMENTS_EN.md#portrait-editor-prototype)

## Version 0.0.8

Personal details displays the selected leader in the vanilla communication window. In a separate test game, `event rb_le.90` sets up a trial with two human phenotypes. Preview and Apply are available only for the test scientist when the current phenotype is recognized. Recognition and preservation of hairstyle and clothing require in-game verification. [Test procedure](DOSSIER_MENU_REQUIREMENTS_EN.md#portrait-editor-prototype)

## Version 0.0.7

The dossier lets the player change the selected leader’s personal ethic and age, grant or remove XP, and lower their base level. Each age step displays the resulting age. Traits opens two catalogs with Back and Exit. Returning from the dossier restores the originating register page. [Menu rules and in-game checks](DOSSIER_MENU_REQUIREMENTS_EN.md)

## Version 0.0.6

The dossier shows the selected leader's gender immediately after their name. The English and Russian screens use the game's own labels. [Dossier fields](REQUIREMENTS_0_0_4_EN.md#dossier-fields)

## Version 0.0.5

In the 0.0.4 in-game test, the selected ruler's personal ethic, homeworld, world type and former occupation were blank. Opening the dossier logged seven `Unknown promotion` and four `Unknown property` messages. The Russian and English dossiers now request the species, ethic, homeworld, occupation and specialization lines directly on the selected leader. Leaders from an ark use the name of their saved home colony. [Dossier scope bindings](VANILLA_CHANGES_EN.md#leader-details)

## Version 0.0.4

The Personnel Department dossier shows age, years of service, species and species class, type used by trait conditions, personal ethic, home colony, and former occupation. Training lists the class, chosen specialization, level, and experience. An extra line shows effective skill when a bonus changes it. At the level cap the dossier displays the game's standard message. Updated the English and Russian text. [Specification and in-game checks](REQUIREMENTS_0_0_4_EN.md)

## Version 0.0.3

Set the display name to **Leader Editor** in the package and launcher descriptors. The internal identifier is `RB_LE`. Removed the empty `interface` and `common/button_effects` directories left by the card button prototype.

During the 0.0.2 in-game test on Stellaris 4.6.0, the log recorded a dossier opening in each of the four sections, navigation back to the lists, and exit from the main menu. The session recorded no errors for Leader Editor.

## Version 0.0.2

The in-game 0.0.1 test showed that the card button received the player country. Removed the interface override, button handler and UI Overhaul Dynamic dependency. The Personnel Department planetary decision opens registers for the ruler, commanders, officials and scientists. Empty sections are hidden, lists show ten names per page, and Back from a dossier returns to its originating page. Added a vanilla event illustration and updated both localisations. [Specification and in-game checks](REQUIREMENTS_0_0_2_EN.md)

## Version 0.0.1

Moved the documentation and trait tables to `docs/RB_LE`. Updated links to game files and the paths used by the table scripts. Added a local Stellaris launcher descriptor, `RB_LE.mod`, pointing to `RB_LE/mod`.

Added Edit Dossier to the UI Overhaul Dynamic leader card. When the engine passes a leader to the button, an event shows that leader’s name and a single Exit option. Other cases write a diagnostic to `game.log`. The package includes English and Russian localisation. Verifying which character the engine supplies requires an in-game test. [Specification and acceptance tests](REQUIREMENTS_0_0_1_EN.md) · [Affected files and functions](VANILLA_CHANGES_EN.md)

## Vanilla research

Prepared visibility rules for the 102 original candidates and a register of vanilla job providers. There are 101 conditional choices. The only slot grant for `sand_caretaker` requires a Machine Intelligence without the gestalt ethic. Corrected its catalogue verdict and the totals. [Specification and tables](DOSSIER_MENU_REQUIREMENTS_EN.md#occupation-visibility-in-460)

Clarified former occupation eligibility for playable empires in the dossier requirements. Overseer is excluded from selection. Confirmed vanilla assigns it to the leader gifted to a Scion. [Selection rule](DOSSIER_MENU_REQUIREMENTS_EN.md#former-occupation)

The dossier requirements now filter former occupations by the leader's personal ethic, an overall Yes in the catalogue and availability in the current empire. [Selection rules](DOSSIER_MENU_REQUIREMENTS_EN.md#former-occupation)

The former occupation catalogue now shows an overall answer for each ID, pop-based generation, its basis and an example source of job slots. The direct assignment columns explicitly identify their script commands. Civilian is marked as available through pop-based generation. [Reading the result](BACKGROUND_JOBS_4_6_0_EN.md#which-jobs-can-be-a-former-occupation)

Surveyed 369 job definitions and their contextual names for the Background menu. The CSV records display name relationships, explicit leader assignments, predicates and generation weights. [Findings and menu proposal](BACKGROUND_JOBS_4_6_0_EN.md)

Documented leader classes and properties, traits and ranks, assignments, the council, lifecycle events and character selection in the Stellaris 4.6.0 interface. The study identifies vanilla sources and in-game checks for future feature selection. [Research overview](VANILLA_LEADERS_4_6_0_EN.md)

Recorded the decisions to preserve class and grant traits. Added vanilla examples for discussing XP, subclasses, background, age, gender and portrait editing. [Editor scope and character background](VANILLA_LEADERS_4_6_0_EN.md#editor-scope-and-character-background)

Marked editing a leader's personal ethic as required. Compared the starting ruler's biography input, the character card's background display and the effect that sets an existing leader's description. Recorded the acceptance check for free text entry.

Counted forward and reverse conflict declarations across all 797 trait IDs. Documented the categories of acquisition conditions and technology prerequisites, including compound conditions and exclusions outside `opposites`. [Opposites and acquisition requirements](VANILLA_LEADERS_4_6_0_EN.md#opposites-and-acquisition-requirements)

Counted the five gameplay trait types and checked examples distinguishing type, rank and display rarity. [Traits and progression](VANILLA_LEADERS_4_6_0_EN.md#traits-and-progression)

Compiled a Russian-language table of all 254 basic traits with names, descriptions, forward and reverse opposites, and acquisition requirements. [Stellaris 4.6.0 basic traits workbook](BASIC_LEADER_TRAITS_4_6_0_RU.xlsx)

Added a Russian CSV covering all 254 basic traits in the 16 agreed columns. Rank, replaced traits, direct opposites, classes, gestalt eligibility, species type, personal ethic and selection flags have dedicated fields for filtering. [Basic traits CSV](BASIC_LEADER_TRAITS_4_6_0_RU.csv)

Expanded the CSV to 22 columns. Six traits require the leader to be in the recruitment pool when choosing the trait, including when spending an earned level-up. Added separate country filters for crisis factions, Wilderness, machine intelligence, nomads and gestalt consciousness. The leader gestalt column now describes the character's own requirements. [Final table](BASIC_LEADER_TRAITS_4_6_0_RU.csv)

Assigned all 254 basic traits to eight menu sections in the final CSV. Added columns for the section, subsection, vanilla acquisition method and references to trait definitions or grants in game scripts. The starting-ruler-only section contains the first ranks of Buccaneer, Trailblazer and Treasure Hoarder. Six traits are marked as having an unconfirmed acquisition method. [Basic traits and menu sections](BASIC_LEADER_TRAITS_4_6_0_RU.csv)

All ranks of a basic trait now share the menu folder of its first rank. Buccaneer, Trailblazer and Treasure Hoarder ranks II and III moved to the starting-ruler-only section. Gifted II moved to the recruitment pool section. The table lists the acquisition conditions for each rank separately.

Documented trait visibility filters for the selected leader and their empire, hiding empty branches at every depth and paginating the available entries. [Add Traits menu visibility](VANILLA_LEADERS_4_6_0_EN.md#add-traits-menu-visibility)

Catalogued button eligibility for all 254 basic traits across eight menu sections. Listed the exact predecessor IDs for 36 promotions in 32 chains, documented story states, and recorded direct opposites for each rank that declares them. [Requirements for adding basic traits](BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_EN.md)

Confirmed the visibility rule for direct opposites. An add or upgrade button is hidden whenever the leader holds any trait in the target rank’s list.

Drafted the 0.0.1 specification for Edit Dossier on the UI Overhaul Dynamic leader card. It defines an event with a one-line description containing the selected leader’s name, a single Exit option and an in-game check of the character passed by the button. [Specification for 0.0.1](REQUIREMENTS_0_0_1_EN.md)
