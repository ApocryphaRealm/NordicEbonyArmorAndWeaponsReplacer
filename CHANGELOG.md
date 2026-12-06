# Changelog - Truly Nordic Ebony Armor and Weapons

## 1.1.0 - 2026-12-06 - untested

### Added
- A standalone version, chosen on the installer's new first page: 'Replacer (changes the game's ebony gear)' - the mod as in 1.0.0 - or 'Standalone (new items at the forge, vanilla ebony unchanged)'. The standalone leaves every vanilla ebony record and mesh as it is and adds the set as new items: the Nordic Ebony Helmet, Armor, Gauntlets, Boots and Shield, and the Nordic Ebony Dagger, Sword, War Axe, Mace, Greatsword, Battleaxe, Warhammer, Bow and Arrow. Each is made at the forge with the Ebony Smithing perk from vanilla's ebony ingredients and tempered the same way, with vanilla ebony's stats, keywords, weight and value; none is given to NPCs or added to vendors or loot. Its plugin is a new light plugin, 'Truly Nordic Ebony Armor and Weapons - Standalone.esp' (55 new records, no override of any vanilla record; masters Skyrim, Update and Dawnguard, whose ebony arrow and arrow recipe it copies), generated from the game's own records by tools/build-standalone-esp.py. The worn armour uses the same meshes\NordicEbony\ meshes as the replacer, so the fur collar and body (CBBE 3BA, HIMBO) choices apply to both; the ground models and weapons install under meshes\NordicEbony\standalone\ instead of vanilla's paths. The SkyPatcher compatibility patches stay replacer-only (they swap other armour onto vanilla's ebony addon).

### Changed
- Installer layout: everything the replacer puts on a vanilla mesh path moved out of the always-installed core into its own folders (worn armour; ground models and weapons; the collarless cuirass's two), installed only by the replacer choice - or, for the ground models and weapons, under meshes\NordicEbony\standalone\ by the standalone choice. The plugin and patch pages now set flags and their files install through the installer's conditional patterns. For a replacer install the files and where they land are the same as 1.0.0.

## 1.0.0 - 2026-11-16 - untested

First public release, under the new name Truly Nordic Ebony Armor and Weapons (it was Nordic Ebony Armor and Weapons
Replacer while in development; the plugin is renamed to match: `Truly Nordic Ebony Armor and Weapons.esp`, still a
light plugin).

### Added
- Two downloads. The MAIN file is the full-3D set: the chain mail is modelled ring by ring (each ring linked four-in-one
  to its neighbours, about 3,200 rings on the helmet and 7,500 on the cuirass), and the rivets, studs, buckles, straps
  and lamellar scales are raised geometry on the helmet, cuirass, gauntlets, boots, shield and weapons. The OPTIONAL
  file is the flat set - the same armour with the mail as a chain-link TruePBR material instead of modelled rings - for
  big battles or older PCs. Measured in one launch: ten NPCs in the 3D set against the same ten in the flat set cost
  about 0.8-1.1 ms of GPU time, hidden in a CPU-bound scene (the frame time stayed within noise); first-person mail has
  no measurable cost. Both are FOMOD installers with the same choices (tools/build-fomod.py builds both;
  tools/package3d.py lays the 3D build from tools/full3d/ over the flat package).
- Our own body fits, made by running BodySlide ourselves: CBBE 3BA for the female set (meshes prebuilt at 3BA's zeroed
  sliders, plus the BodySlide project to build your own preset, slider data in our own files) and HIMBO for the male
  set (HIMBO's own Vanilla-to-HIMBO conversion with every HIMBO slider conformed onto the armour, meshes prebuilt with
  "HIMBO Default", plus the project). Both cover the collarless cuirass too, and the 3D download ships them fitted to
  the 3D set. Vanilla bodies stay the default. Trexasle's HIMBO conversion is not used. In BodySlide the
  projects are the groups "Truly Nordic Ebony - CBBE 3BA" and "Truly Nordic Ebony - HIMBO".
- Installer choice of ESP version (recommended) or No ESP - SkyPatcher. The no-ESP option ships no plugin: the worn
  meshes sit on vanilla's own ebony paths and a SkyPatcher INI gives the helmet the open-helm body slots, so the head is
  not hidden (needs SkyPatcher, Nexus 106659). With it, another mod replacing the vanilla ebony armour meshes wins or
  loses by mod order, the helmet no longer takes the Head slot, and the CBBE 3BA / HIMBO fits do not apply (they sit in
  the ESP version's mesh folder).
- A picture on every body option in the installer (vanilla female, CBBE 3BA, vanilla male, HIMBO).
- Optional installer page 'Compatibility patches (requires SkyPatcher)', with either plugin choice: 'Ryn's Snazzy Last Vigil - Ebony Warrior set' puts the Ebony Warrior's own armour from Ryn's Snazzy Last Vigil (boots, cuirass, gauntlets, helmet, shield) in this look - Ryn's names, stats and enchantments stay, his scimitar stays his, and his craftable Vitreous Ebony set is left alone; it is ticked for you when Ryn's plugin is installed and SkyPatcher reads it only when that plugin is active. 'Ebony Mail in this look' (off by default) gives the Ebony Mail the ebony cuirass's look; its name, stats and enchantment stay vanilla. Both need SkyPatcher (Nexus 106659). The no-ESP option no longer carries these swaps itself, and no longer touches the Vitreous Ebony set.
- Installer pictures for every option that installs a model, and a header showing the whole set (tools/installer-images.py renders them from the built package).
- First-person models for the Wolf sword, greatsword, war axe, battleaxe and dagger. The vanilla first-person records point at 1stpersonebony*.nif, which the development builds did not ship, so in first person those five showed the vanilla ebony art. The new mace and warhammer ship first-person files too; the bow's first-person record uses the same file as third person.
- The four ebony weapons Legacy of Ysgramor has no Wolf version of - the mace, the warhammer, the bow and the arrows, with the quiver and its six quiver arrows and the arrow in flight - now replace the vanilla ebony ones, so the whole ebony set matches. Every piece is cut from NordwarUA's own Wolf ebony weapons and keeps its own UVs on the set's own atlases; there is no new texture. The mace is the war axe's haft and grip with six knotwork flanges and a spiked crown; the warhammer is the battle axe with a round paw-cap hammer, a gold lip and a gnarled striking face; the bow is the sword's blades bent into recurved limbs with fang spurs; the arrows carry the war axe's spike, fangs as vanes and a paw nock; the quiver is the dagger's scabbard with a gold collar and fang plate. Built by tools/build-missing-weapons.py from the Legacy of Ysgramor download and the game's own meshes at build time - the repository carries no art.

### Changed
- The helmet aventail and the cuirass mail are now chain-link metal: bright steel links (metal, roughness 0.25 to 0.35) with dark matte gaps, found from NordwarUA's own shine mask, and shaded in the gaps from his normal map (tools/chainmail.py). Nothing outside the mail changes.
- The all-black look is now our own recolour of NordwarUA's original textures (tools/recolour_black.py): the red and brown cloth, tabard, leather, hafts and shield planks and the fur go black-grey; the steel, the ebony plate, his damascus-look detail and the gold knotwork stay as he painted them. Xtudo's black colourway (Legacy of Ysgramor - My patches and fixes) needs his permission to use, so none of his files is read or shipped any more.
- Every piece is now a Community Shaders TruePBR material (the owner, 2026-11-15): an albedo, NordwarUA's own normal map unchanged, and a roughness/metal/AO/specular map worked out from his own shine masks - metal where his mask says the surface shines; leather, cloth, wood and fur never metal. The metal reflects its surroundings through Community Shaders' cube maps (its Dynamic Cubemaps feature is recommended). The textures moved to textures\pbr\NordicEbony\, so Legacy of Ysgramor installed beside this mod no longer changes the colour of either. Made at build time by tools/truepbr.py, the way the Truly Nordic set's materials are made. Community Shaders with TruePBR is now required.
- Shield: now the same size as the Truly Nordic Carved Weapons Replacer's 'Shield - Clean' (the owner, 2026-11-15). The rim measures 52.8 units across instead of 62.2 (scale 0.848); the four rim fittings still stand just proud of it. It is scaled about the grip - the point on the shield's axis where the arm rests - so it sits in the hand and on the back where it did, and its collision shrinks with it. Made at build time on Legacy of Ysgramor's own mesh by tools/missing_weapons/shield_size.py; nothing is added or removed.
- Bow (rendition r03): each talon now rises from a gold fillet that flares smoothly onto the limb, instead of being pushed into it with a visible oval seat line; the limb's braid ends cleanly at that gold mount. The gold bars over the collar's sides, and the collar's gold lips above and below them, now shade as one piece (they showed a line down the middle). The gold ring where the grip meets each collar is now a clean round ring with the collar lips' profile, instead of the grip's own squashed oval flare.
- Bow (rendition r02): each limb now leaves its collar as a smooth round rod and eases into its flat blade section over about ten units, with no step or facet; the old blade base and its shoulders are gone. The talons are rebuilt as one solid curved claw per limb, rooted in the limb's back just above the collar, curving out and up along the limb to a sharp point, with a gold trim on both edges; the lower talon mirrors the upper. A narrow gold bar now covers each side of the collar where the two knotwork panels meet. The collars' gold lips and end discs, and the string's ends and nock loops, carry proper texture coordinates (they had none to speak of, which can draw dark and flat in game).
- The bow's two guards are replaced by one round collar at each end of the grip, the lower the upper turned over: the Wolf crossguard's knotwork runs all round it between two gold lips, and its top edge carries a shallow groove on each side where the arrow rests. The limbs are round where they leave the collar and flatten into their blade section further out. The talons (the war axe's fang) now sit flush on the back of each limb, rooted on the collar and swept back along the limb toward the tip; the stray sliver at the fang's foot is cut away.
- The bow is fitted to the vanilla bow rig: its string ends sit on the two string bones the draw animation turns (the bow 4 to 5 percent shorter, the limb tips 3.2 units further back than the design sheet), every shape skinned with vanilla bone weights, the string on Bow_StringBone1 and 2.
- Textures are 2K only (the owner, 2026-11-14): the 1K and 4K choices are gone and the 2K textures install with the core; the build refuses any texture over 2048.
- The arrows' shaft uses the war axe's wrapped grip (the same leather wrap as the approved design's battle-axe haft): the game hides the quiver arrows one by one by shape name, so each quiver arrow has to be one shape on one atlas.

### Removed
- Trexasle's HIMBO conversion (Legacy of Ysgramor - HIMBO Conversion asks for its author's permission before its assets are used) and Xonek-only BodySlide slider data: the HIMBO and CBBE 3BA options are our own fits now (see Added).
- The optional Hide Unmatched Weapons plugin and its installer page: the mace, warhammer, bow and arrows now match, so its 113 levelled-list and 7 recipe overrides are gone and those lists and recipes are vanilla again. It was never posted.
- The vanilla ebony mace's belt hook (Scb) is not carried over - no Wolf piece forms a hook; the mace hangs at the hip like the war axe.

### Known
- The Truly Nordic Carved Weapons Replacer's "Ebony Replacer" option replaces the same vanilla ebony weapon files: use one or the other for the vanilla ebony weapons. Its Standalone and Additional Weapons options sit beside this mod.

### Fixed
- The fur collar is a black fur with its strands visible, instead of a flat black shape (a contrast curve about NordwarUA's own fur, tools/recolour_black.py).
- The "Cuirass - No fur collar" installer option now changes the cuirass you wear. It shipped its collarless meshes only on the vanilla paths (meshes\armor\ebony\), while the plugin points the worn cuirass at meshes\NordicEbony\, so it changed only the ground model. The option now also ships them under meshes\NordicEbony\, overriding the core's fur-collared ones (tools/build-fomod.py), and the build stops if they are missing. Found 2026-11-15 before posting.
- Build (tools/missing_weapons/build_stage.py): a shape over the 65535 triangles a game mesh can index now stops the build; before, the export wrapped silently and scrambled the shape's faces.
- Build check (tools/missing_weapons/verify.py): the UV and tangent-frame check now reads the skinned bow's vertices from its skin partition; before, it skipped the bow without saying so.
- Build check (tools/missing_weapons/verify.py): the bow and arrow now fail the build if light can pass through them, if the riser has a gap, if the riser is wider than vanilla's where the arrow rests, or if a string end has no nock.
- Bow: the string met the bare metal at the tips. Each limb tip now has a notch cut into both edges, with a loop of the same wrapped cord through the notches, and the string ends in it on the vanilla string-bone pivot; the tips stand 2.6 units past the string as vanilla's do, so the bow is no longer shortened to fit the rig.
- Bow: the upper guard's arms stood where the arrow rests. The upper guard, the top of the grip and the base of the upper limb are drawn in to the vanilla bow's riser width, an arrow shelf on both sides; the lower guard keeps its arms.
- Bow: light shone through the handle in game. The grip ended short of its guard bands and the limbs started above them, and the spurs and limb bases were open shells; the grip and limbs now meet inside each guard band and every opening is closed. The arrow's head and vanes were open the same way and are closed (the arrows look the same from outside).
- Quiver: turned 180 degrees about its long axis so the decorated side faces out and the steel ring (still pointing up) sits against the wearer's back. The six quiver arrows turn with it. Arrows: the pommel-shaped end is now a slotted black-steel nock with a gold collar, the slot across the arrow square to the cock vane, and the vanes moved back to meet the nock.
- Warhammer: the toothed striking face drew in game as a flat tan disc with a diagonal smear. Its texture window held a ridge in the normal map, and the teeth shared vertices so their lighting averaged flat. The face now uses flat-normal blade steel and every tooth facet has its own vertices. A build check now fails any shape with a hard edge smoothed over.
- The warhammer's round extension, gold lip and toothed striking face drew black and flat in game: their UVs were lost when the head's pieces were joined into one shape (the new pieces' UV layer had another name), so they sampled one corner texel with no tangent frame. Every piece now carries one UV layer under one name before the join, and the build fails if a shape has faces with no UV area or a broken tangent frame.

## Before the first public release

1.0.0 is the first public version (the owner, 2026-11-16: the pages are made again from scratch "set to 1.0 as its
first upload to Nexus"). The builds below were development builds that were never public - one was uploaded under
another number to a page that was never published. They used Xtudo's black colourway and Trexasle's HIMBO conversion,
neither of which is in 1.0.0. Kept as history.

### First development build (numbered 1.0.0 at the time, 2026-09-17)


* NordwarUA's wolf ebony armour and weapons from Legacy of Ysgramor, replacing the game's ebony gear.
* A light plugin - a `.esp` with the light flag, an ESPFE - overriding the four vanilla ebony armour
  ADDON records so the worn armour points at this mod's own meshes and is settled by load order.
  Four records, not the 430 that reference those meshes, because every pre-enchanted variant reaches
  its worn model through the shared addon. Ground models and the weapons keep their vanilla paths.
* Xtudo's all-black colourway throughout - Ebony Black for the plate, cloth and weapons, Full
  Collar Black for the fur - at a choice of 1K, 2K or 4K in the installer.
* A choice of the fur-collared cuirass or NordwarUA's collarless one.
* **Fixed before release: the helmet hid the head** (the owner, 2026-09-16: *"ebony armor helmet
  caused invisible head"*). Vanilla's ebony helmet is a closed helm whose addon sits in slot 30
  (Head) - the head is hidden and the vanilla mesh covers it. NordwarUA's wolf ebony helm is open,
  and its own mod gives the addon slots 31/41/43 (hair, long hair, ears). The addon record kept
  vanilla's slot word, so the head vanished under an open helm. `EbonyHelmetAA` now carries Legacy
  of Ysgramor's slot word (0x2802), declared in the build script as a slot override and checked by
  the verifier, which otherwise still refuses any difference beyond a model path.
* An optional light plugin, `Nordic Ebony - Hide Unmatched Weapons.esp`, that takes the ebony
  mace, warhammer, bow and arrow - which have no wolf counterpart and would otherwise be the only
  vanilla-looking pieces left in the set - out of the game's levelled lists and crafting. 113
  levelled lists overridden (45 of them emptied outright, and dropped from the lists above them),
  7 recipes gated behind a condition that is never true; every enchanted variant is caught because
  the targets are found by model path. Nothing is deleted or made non-playable, so a weapon
  already in a save keeps working. (Promised in the first draft of this changelog, but not built
  until 2026-09-17 - the owner asked to "confirm that the missing ebony weapons are deactivated",
  and they were not.)
* The texture list is derived by reading the shipped meshes, not written by hand, which is how the
  ebony war axe's use of the STEEL axe diffuse was caught.
* **HIMBO and CBBE 3BA options in the installer.** Prebuilt HIMBO male meshes (zeroed sliders,
  collared and collarless cuirass) and HIMBO BodySlide files from Trexasle's Legacy of Ysgramor -
  HIMBO Conversion (Nexus 110002), and CBBE 3BA BodySlide files from Xonek's Legacy of Ysgramor -
  3BA Bodyslide (Nexus 111209), the Ebony variants, renamed to this mod's mesh names by
  `tools/loy-refits.py`. The 3BA set is BodySlide-only: build it once.
