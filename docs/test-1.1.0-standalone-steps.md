# Truly Nordic Ebony Armor and Weapons 1.1.0 - standalone test (one combined run, Njordlinger, profile Njordlinger Test)

Plan: `D:\Claude output\4. plans\truly-nordic-ebony-standalone-20261206.md`, Tests section.

## Profile set-up (mo2-ctl, before launch)
- ENABLE  `test Truly Nordic Ebony Armor and Weapons 1.1.0 standalone` and its plugin
  `Truly Nordic Ebony Armor and Weapons - Standalone.esp`.
- DISABLE `test Nordic Ebony Armor and Weapons Replacer 1.1.0` (the old development replacer build) and its plugin
  `Nordic Ebony Armor and Weapons Replacer.esp`, and any other folder of this mod
  (`test Truly Nordic Ebony Armor and Weapons 1.0.0`, `unpublished Nordic Ebony Armor and Weapons Replacer`), so the
  standalone is the ONLY install of this mod. Other mods that retexture or replace vanilla ebony (Ebony Armors and
  Weapons Retexture SE, Truly Nordic Carved Weapons ebony options) stay as the profile has them: "vanilla look" below
  means whatever those give, NOT our wolf look.

The new forms are in an ESL-flagged plugin: their runtime FormIDs are FE xxx 800.. - resolve them in game
(`help "Nordic Ebony" 4` lists them with their IDs), never from this file.

## Part A - standalone, worn / ground / first person
1. `coc QASmoke`. EXPECTED: you are in the QA test hall.
2. `player.additem 00013961 1` (vanilla ArmorEbonyCuirass) and `player.additem 000139B1 1` (vanilla EbonySword),
   equip both. EXPECTED: both look like the profile's ordinary ebony (no fur mantle, no wolf heads, not the all-black
   Wolf set). Names "Ebony Armor" / "Ebony Sword".
3. `help "Nordic Ebony" 4`. EXPECTED: 14 items (Nordic Ebony Helmet, Armor, Gauntlets, Boots, Shield, Dagger, Sword,
   War Axe, Mace, Greatsword, Battleaxe, Warhammer, Bow, Arrow) plus the projectile "Nordic Ebony Arrow".
4. `player.additem` each of the 14 (IDs from step 3; 20 arrows). EXPECTED: all appear in the inventory with the same
   armour rating / damage, weight and value as the vanilla ebony item of the same kind (compare with step 2's items).
5. Equip helmet, armor, gauntlets, boots and shield, third person. EXPECTED: the black Wolf ebony set with the fur
   collar; the HEAD and face are visible under the open helm (no invisible head, no floating helmet).
6. Drop each armour piece and the shield. EXPECTED: the ground models are the Wolf pieces (not vanilla ebony, not a
   red/purple "missing mesh" error marker).
7. Equip in turn the sword, dagger, war axe, mace, greatsword, battleaxe, warhammer and bow (with Nordic Ebony
   arrows); look in third person, then first person (tfc off, toggle POV), draw and sheathe. EXPECTED: every weapon
   is the Wolf design in both views; the bow's quiver on the back is the Wolf quiver; shoot one arrow - the arrow in
   flight and stuck in the target is the Wolf arrow. Drop the sword: the ground model is the Wolf sword.
8. First person with the armor equipped: EXPECTED the Wolf cuirass arms/gauntlets, not vanilla ebony.

## Part B - standalone, crafting
9. `player.removeperk 000CB412` (Ebony Smithing, the perk the vanilla ebony recipes' condition names)
   then activate a blacksmith forge in QASmoke (if there is none in reach: `coc Riverwood`, Alvor's forge beside his
   house). EXPECTED: no Nordic Ebony recipes listed (vanilla ebony recipes absent too).
10. `player.addperk 000CB412`, `player.additem 0005AD9D 30` (ebony ingot), `player.additem 000800E4 10`
    (leather strips), reopen the forge. EXPECTED: under Ebony the Nordic Ebony Helmet, Armor, Gauntlets, Boots,
    Shield, Dagger, Sword, War Axe, Mace, Greatsword, Battleaxe, Warhammer, Bow are listed BESIDE the vanilla ebony
    ones, with the same ingredients; Nordic Ebony Arrow (x24) is listed. Craft one Nordic Ebony Sword: EXPECTED it is
    added and looks like the Wolf sword.
11. At a grindstone and an armour workbench: EXPECTED the Nordic Ebony sword and armor can be tempered (one ebony
    ingot), and the item gains a quality name (Fine etc.).

## Part C - replacer regression (only if time allows; needs a reinstall)
12. Install the same package with the Replacer choice (ESP version, defaults) into a separate folder, disable the
    standalone folder, relaunch. EXPECTED: as 1.0.0 - vanilla ebony cuirass worn shows the Wolf look, a vanilla ebony
    sword shows the Wolf sword, helmet shows the head; no "Nordic Ebony" items exist.

## Send back
A pass/fail per step, screenshots of steps 5, 6, 7 (one weapon each view) and 10, and any step that showed vanilla
ebony art or a missing-mesh marker, with the item name.
