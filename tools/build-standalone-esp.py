#!/usr/bin/env python3
r"""Generate the STANDALONE light plugin: the set as new items at the forge, vanilla's ebony gear left untouched.

WHY A STANDALONE (the owner, 2026-12-06: "add standalone version for truly nordic ebony armor replacer set" - four
Nexus users asked; plan: 4. plans\truly-nordic-ebony-standalone-20261206.md)
    The replacer changes the game's own ebony armour and weapons. The standalone adds a second set - "Nordic Ebony
    Helmet", "Nordic Ebony Sword" and so on - and leaves every vanilla ebony record and mesh as it was. Legacy of
    Ysgramor itself ships the same kind of option (NW_Wolf_Armor_Standalone.esp, items at the forge only).

WHAT IT ADDS - NEW FORMS ONLY, NOT ONE OVERRIDE
    For every base (non-enchanted) ebony piece - helmet, cuirass, gauntlets, boots, shield, dagger, sword, war axe,
    mace, greatsword, battleaxe, warhammer, bow, arrows - a copy of the WINNING vanilla record as a new form:
      * the name "Nordic Ebony <piece>" (vanilla's own name with "Ebony " replaced, read from the game's strings
        files, so the piece word is vanilla's and not ours);
      * worn armour: a copy of each armour addon, pointed at meshes\NordicEbony\m and \f - the folder the replacer
        plugin points vanilla's addons at, so the worn meshes (and the body fits) are shared - with the helmet's
        open-helm slot word (build-arma-esl.py's SLOT_OVERRIDE, one source of truth);
      * ground models, weapons, the shield's addon, the first-person weapon statics and the arrow's projectile:
        copies pointed at meshes\NordicEbony\standalone\<vanilla path> - the same NIFs the replacer installs at
        vanilla paths, which the FOMOD installs there instead for this option;
      * stats, keywords, value, weight, sounds, enchantment slots: vanilla's, byte for byte;
      * crafting: a copy of EVERY constructible object whose created object is one of those pieces - the forge
        recipe (same perk condition, same ingredients, same workbench) and the tempering recipe.
    No leveled lists, no NPC outfits, no vendor lists: the set is found at the forge only.

MASTERS, AND WHY THERE IS STILL NO FORMID TRANSLATION
    As in build-arma-esl.py: the master list is the standard Bethesda one truncated to the shortest prefix that
    covers every plugin a source record comes from. Every source plugin's own master table must be exactly the
    standard prefix before it (asserted), so its records' FormIDs - and the references inside them - mean the same
    file in this plugin as in their own, and are copied unchanged. A record from Update.esm can only reference
    Skyrim/Update forms; one from Dawnguard.esm only Skyrim/Update/Dawnguard forms; so taking every master up to the
    highest source plugin is sufficient without parsing every field. (The ebony arrow's winning record and its
    recipe are Dawnguard's, so Dawnguard.esm is a master - every Skyrim SE install has it.)

    New forms take the file index after the masters, object IDs from 0x800 up (ESL range).

STRINGS
    Skyrim.esm and the DLC are localized: their FULL and DESC hold string IDs. This plugin is not localized, so the
    names are written as text. DESC is carried as the text it resolves to (empty for every base piece).

Usage:  python tools/build-standalone-esp.py [output .esp path]
        python tools/build-standalone-esp.py --verify <package folder>   (every model path it names is shipped)
"""
import importlib.util
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, ".."))

_spec = importlib.util.spec_from_file_location("arma_esl", os.path.join(HERE, "build-arma-esl.py"))
arma_esl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(arma_esl)

GAME_DATA, DLC_DIR, STANDARD = arma_esl.GAME_DATA, arma_esl.DLC_DIR, arma_esl.STANDARD
LANGUAGE = os.environ.get("SKYRIM_LANGUAGE", "english")

PLUGIN_NAME = "Truly Nordic Ebony Armor and Weapons - Standalone.esp"
AUTHOR = arma_esl.AUTHOR
DESCRIPTION = "Truly Nordic Ebony as new items at the forge (Nordic Ebony ...); vanilla ebony unchanged."
EDID_PREFIX = "TrulyNordic"
NAME_FROM, NAME_TO = "Ebony ", "Nordic Ebony "
STANDALONE_DIR = "NordicEbony\\standalone\\"     # meshes\NordicEbony\standalone\<vanilla path>

# The base pieces, by vanilla EditorID (looked up in the game's own plugins at build time, never by FormID).
PIECES = [
    ("ARMO", "ArmorEbonyHelmet"), ("ARMO", "ArmorEbonyCuirass"), ("ARMO", "ArmorEbonyGauntlets"),
    ("ARMO", "ArmorEbonyBoots"), ("ARMO", "ArmorEbonyShield"),
    ("WEAP", "EbonyDagger"), ("WEAP", "EbonySword"), ("WEAP", "EbonyWarAxe"), ("WEAP", "EbonyMace"),
    ("WEAP", "EbonyGreatsword"), ("WEAP", "EbonyBattleaxe"), ("WEAP", "EbonyWarhammer"), ("WEAP", "EbonyBow"),
    ("AMMO", "EbonyArrow"),
]

TYPES = (b"ARMO", b"ARMA", b"WEAP", b"AMMO", b"PROJ", b"STAT", b"COBJ")
GROUP_ORDER = (b"ARMO", b"STAT", b"WEAP", b"AMMO", b"COBJ", b"PROJ", b"ARMA")     # the engine's top-group order
# the subrecords that hold a model PATH, per record type (in ARMO, MODL is the addon FormID; in ARMA, a race)
MODEL_SUBS = {b"ARMO": (b"MOD2", b"MOD4"), b"ARMA": (b"MOD2", b"MOD3", b"MOD4", b"MOD5"),
              b"WEAP": (b"MODL",), b"AMMO": (b"MODL",), b"PROJ": (b"MODL",), b"STAT": (b"MODL",)}
COMPRESSED = arma_esl.COMPRESSED
ESL_FLAG = arma_esl.ESL_FLAG


def fail(msg):
    raise SystemExit("build-standalone-esp: " + msg)


def subrecords(data):
    i, big = 0, None
    while i + 6 <= len(data):
        sig = data[i:i+4]
        size = struct.unpack_from("<H", data, i + 4)[0]
        i += 6
        if sig == b"XXXX":
            big = struct.unpack_from("<I", data, i)[0]
            i += size
            continue
        if big is not None:
            size, big = big, None
        yield sig, data[i:i+size]
        i += size


def sub(sig, data):
    if len(data) > 0xFFFF:
        fail("subrecord %s is %d bytes - too big for this writer" % (sig.decode(), len(data)))
    return sig + struct.pack("<H", len(data)) + data


def zstring(text):
    return text.encode("cp1252") + b"\x00"


def first(body, sig):
    return next((d for s, d in subrecords(body) if s == sig), None)


def edid_of(body):
    d = first(body, b"EDID")
    return d.split(b"\x00")[0].decode("cp1252") if d else ""


# ---------------------------------------------------------------- reading the game's plugins and strings
def read_plugin(path):
    """(masters, localized, {formid: (sig, flags, vcs, ver, body)}) for the record types this script copies"""
    d = open(path, "rb").read()
    if d[:4] != b"TES4":
        fail("%s is not a Skyrim plugin" % path)
    hs = struct.unpack_from("<I", d, 4)[0]
    localized = bool(struct.unpack_from("<I", d, 8)[0] & 0x80)
    masters = [x.split(b"\x00")[0].decode("latin-1") for s, x in subrecords(d[24:24 + hs]) if s == b"MAST"]
    out = {}

    def walk(off, end):
        while off < end:
            t = d[off:off+4]
            n = struct.unpack_from("<I", d, off + 4)[0]
            if t == b"GRUP":
                label, gtype = d[off+8:off+12], struct.unpack_from("<i", d, off + 12)[0]
                if gtype != 0 or label in TYPES:
                    walk(off + 24, off + n)
                off += n
                continue
            flags, fid, vcs, ver = struct.unpack_from("<IIIH", d, off + 8)
            body = d[off+24:off+24+n]
            off += 24 + n
            if t not in TYPES:
                continue
            if flags & COMPRESSED:
                body = zlib.decompress(body[4:])
            out[fid] = (t, flags & ~COMPRESSED, vcs, ver, body)
    walk(24 + hs, len(d))
    return masters, localized, out


def read_strings():
    """{(plugin stem, kind): {id: text}} from the game's Interface archive (kind: strings / dlstrings)"""
    sys.path.insert(0, os.path.join(HERE, "missing_weapons"))
    import bsa
    wanted = ["strings\\%s_%s.%s" % (os.path.splitext(p)[0].lower(), LANGUAGE, k)
              for p in STANDARD for k in ("strings", "dlstrings")]
    raw = bsa.extract(os.path.join(GAME_DATA, "Skyrim - Interface.bsa"), wanted, strict=False)
    tables = {}
    for path, data in raw.items():
        stem, kind = os.path.basename(path).rsplit(".", 1)
        stem = stem[:-len("_" + LANGUAGE)]
        count, size = struct.unpack_from("<II", data, 0)
        base = 8 + 8 * count
        t = {}
        for k in range(count):
            sid, off = struct.unpack_from("<II", data, 8 + 8 * k)
            p = base + off
            if kind == "strings":
                t[sid] = data[p:data.index(b"\x00", p)].decode("utf-8", "replace")
            else:
                n = struct.unpack_from("<I", data, p)[0]
                t[sid] = data[p + 4:p + 4 + n].split(b"\x00")[0].decode("utf-8", "replace")
        tables[(stem, kind)] = t
    return tables


def collect():
    """the winning version of every record of the copied types across the standard plugins"""
    winners = {}
    plugins = []
    for idx, name in enumerate(STANDARD):
        p = arma_esl.plugin_path(name)
        if p is None:
            continue
        masters, localized, recs = read_plugin(p)
        plugins.append((idx, name, masters, localized))
        own = masters + [name]
        for fid, rec in recs.items():
            # key by the STANDARD index of the file that owns the form: HearthFires' and Dragonborn's own forms are
            # 0x02xxxxxx in their files (two masters) but index 3 and 4 here, and must not collide with Dawnguard's.
            # Their record BODIES are not translated - main() refuses any copied record from such a plugin.
            hi = fid >> 24
            owner = own[hi] if hi < len(own) else name
            if owner not in STANDARD:
                continue
            winners[(STANDARD.index(owner) << 24) | (fid & 0xFFFFFF)] = rec + (idx,)
    if not winners:
        fail("no plugin of %s found under %s / %s" % (", ".join(STANDARD), GAME_DATA, DLC_DIR))
    return winners, {idx: (name, masters, localized) for idx, name, masters, localized in plugins}


# ---------------------------------------------------------------- the copy
def standalone_path(value):
    low = value.replace("/", "\\").lower()
    if low.startswith("armor\\ebony\\") or low.startswith("weapons\\ebony\\"):
        return STANDALONE_DIR + value.replace("/", "\\")
    return None


def new_model_path(sig_type, value):
    """ARMA (worn) paths go to the replacer's own worn folder; everything else to the standalone folder"""
    if sig_type == b"ARMA":
        worn = arma_esl.repath(value)
        if worn:
            return worn
    return standalone_path(value)


def main(out_path=None):
    winners, plugins = collect()
    strings = read_strings()
    by_edid = {}
    for fid, (sig, flags, vcs, ver, body, idx) in winners.items():
        by_edid.setdefault((sig, edid_of(body)), fid)

    def text(fid, sig):
        """the text a localized FULL / DESC resolves to, in the strings of the plugin the winning record is from"""
        t, flags, vcs, ver, body, idx = winners[fid]
        d = first(body, sig)
        if d is None:
            return None
        name, masters, localized = plugins[idx]
        if not localized:
            return d.split(b"\x00")[0].decode("cp1252")
        sid = struct.unpack_from("<I", d)[0]
        if sid == 0:
            return ""
        kind = "strings" if sig == b"FULL" else "dlstrings"
        table = strings.get((os.path.splitext(name)[0].lower(), kind))
        if table is None or sid not in table:
            fail("string 0x%X of %s (%s) is not in %s's %s file" % (sid, edid_of(body), sig.decode(), name, kind))
        return table[sid]

    # ---- what is copied: the pieces, their addons, first-person statics, projectiles and recipes
    order = []                               # vanilla FormIDs in output order
    role = {}                                # vanilla fid -> "piece" / "addon" / "static" / "projectile" / "recipe"
    for sig, edid in PIECES:
        fid = by_edid.get((sig.encode(), edid))
        if fid is None:
            fail("no %s '%s' in %s - the game data is not what this script expects" % (sig, edid, ", ".join(STANDARD)))
        order.append(fid); role[fid] = "piece"
    pieces = list(order)
    for fid in pieces:
        t, flags, vcs, ver, body, idx = winners[fid]
        refs = []
        if t == b"ARMO":
            refs = [(struct.unpack_from("<I", d)[0], "addon") for s, d in subrecords(body) if s == b"MODL"]
            if not refs:
                fail("%s has no armour addon" % edid_of(body))
        elif t == b"WEAP":
            w = first(body, b"WNAM")
            if w and struct.unpack_from("<I", w)[0]:
                refs = [(struct.unpack_from("<I", w)[0], "static")]
        elif t == b"AMMO":
            refs = [(struct.unpack_from("<I", first(body, b"DATA"))[0], "projectile")]
        for rfid, r in refs:
            if rfid not in winners:
                fail("%s points at %08X, which is not a %s record in the standard plugins" % (edid_of(body), rfid, r))
            if rfid not in role:
                order.append(rfid); role[rfid] = r
    piece_set = set(pieces)
    for fid in sorted(winners):
        t, flags, vcs, ver, body, idx = winners[fid]
        if t == b"COBJ":
            c = first(body, b"CNAM")
            if c and struct.unpack_from("<I", c)[0] in piece_set:
                order.append(fid); role[fid] = "recipe"

    # ---- masters: the standard prefix up to the highest source plugin; the invariant asserted, not assumed
    highest = max(winners[f][5] for f in order)
    masters_out = STANDARD[:highest + 1]
    for f in order:
        idx = winners[f][5]
        name, masters, localized = plugins[idx]
        if [m.lower() for m in masters] != [m.lower() for m in STANDARD[:idx]]:
            fail("%s's master list is %s, not %s - a record from it would need FormID translation"
                 % (name, masters, STANDARD[:idx]))
        if (f >> 24) > idx:
            fail("%08X from %s has an index beyond its own plugin" % (f, name))

    # ---- new FormIDs (ESL range, file index after the masters)
    prefix = len(masters_out) << 24
    new_id = {f: prefix | (0x800 + k) for k, f in enumerate(order)}
    if 0x800 + len(order) > 0xFFF:
        fail("%d records do not fit in a light plugin" % len(order))

    # ---- rewrite every copied record
    groups = {g: bytearray() for g in GROUP_ORDER}
    report = []
    names = {}
    for f in order:
        t, flags, vcs, ver, body, idx = winners[f]
        old_edid = edid_of(body)
        name = None
        if first(body, b"FULL") is not None:
            vname = text(f, b"FULL")
            if role[f] == "piece":
                if not vname.startswith(NAME_FROM):
                    fail("%s is named '%s' - expected vanilla's 'Ebony <piece>'" % (old_edid, vname))
                name = NAME_TO + vname[len(NAME_FROM):]
            else:
                name = NAME_TO + vname[len(NAME_FROM):] if vname.startswith(NAME_FROM) else vname
        names[f] = name
        moved = []
        out = bytearray()
        slots = arma_esl.SLOT_OVERRIDE.get(f) if t == b"ARMA" else None
        for s, d in subrecords(body):
            if s == b"EDID":
                out += sub(s, zstring(EDID_PREFIX + old_edid))
            elif s == b"FULL":
                out += sub(s, zstring(name))
            elif s == b"DESC":
                out += sub(s, zstring(text(f, b"DESC")))
            elif s in MODEL_SUBS.get(t, ()):
                v = d.split(b"\x00")[0].decode("latin-1")
                nv = new_model_path(t, v) if v.lower().endswith(".nif") else None
                if v.lower().endswith(".nif") and nv is None:
                    fail("%s's %s is '%s', which this mod does not ship a model for - the copy would look vanilla"
                         % (old_edid, s.decode(), v))
                if nv:
                    moved.append(nv)
                    out += sub(s, zstring(nv))
                else:
                    out += sub(s, d)
            elif t == b"ARMO" and s == b"MODL":
                out += sub(s, struct.pack("<I", new_id[struct.unpack_from("<I", d)[0]]))
            elif t == b"WEAP" and s == b"WNAM" and struct.unpack_from("<I", d)[0] in new_id:
                out += sub(s, struct.pack("<I", new_id[struct.unpack_from("<I", d)[0]]))
            elif t == b"AMMO" and s == b"DATA":
                out += sub(s, struct.pack("<I", new_id[struct.unpack_from("<I", d)[0]]) + d[4:])
            elif t == b"COBJ" and s == b"CNAM":
                out += sub(s, struct.pack("<I", new_id[struct.unpack_from("<I", d)[0]]))
            elif slots is not None and s in (b"BODT", b"BOD2"):
                dd = bytearray(d)
                struct.pack_into("<I", dd, 0, slots)
                out += sub(s, bytes(dd))
            else:
                out += sub(s, d)
        if role[f] != "recipe" and t in MODEL_SUBS and not moved:
            fail("%s names no model this mod ships - nothing about the copy would be ours" % old_edid)
        # the record's own form version and VCS word are carried through (build-arma-esl.py: stamping a fixed
        # version shifts every subrecord after a BODT)
        groups[t] += t + struct.pack("<IIIIHH", len(out), flags, new_id[f], vcs, ver, 0) + bytes(out)
        report.append((new_id[f], t.decode(), EDID_PREFIX + old_edid, name or "", f, plugins[idx][0], moved))

    # ---- emit
    data = b""
    n_groups = 0
    for g in GROUP_ORDER:
        if groups[g]:
            data += b"GRUP" + struct.pack("<I", len(groups[g]) + 24) + g + struct.pack("<iii", 0, 0, 0) + bytes(groups[g])
            n_groups += 1
    hdr = b""
    hdr += sub(b"HEDR", struct.pack("<fiI", 1.7, len(order) + n_groups, 0x800 + len(order)))
    hdr += sub(b"CNAM", zstring(AUTHOR))
    hdr += sub(b"SNAM", zstring(DESCRIPTION))
    for m in masters_out:
        hdr += sub(b"MAST", zstring(m)) + sub(b"DATA", struct.pack("<Q", 0))
    header = b"TES4" + struct.pack("<IIIII", len(hdr), ESL_FLAG, 0, 0, 44) + hdr

    if out_path is None:
        out_path = os.path.join(REPO, "plugin", PLUGIN_NAME)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "wb") as fh:
        fh.write(header + data)

    print("wrote %s" % out_path)
    print("  masters ............... %s" % ", ".join(masters_out))
    print("  new records ........... %d (no overrides)" % len(order))
    for nid, t, edid, name, src, plugin, moved in report:
        print("      %08X  %s  %-46s %-28s from %08X (%s)" % (nid, t, edid, name, src, plugin))
    return out_path


# ---------------------------------------------------------------- verify against a built package
def model_paths(path):
    """every model path the built plugin names: [(EditorID, sig, path)]"""
    masters, localized, recs = read_plugin(path)
    out = []
    for fid, (t, flags, vcs, ver, body) in recs.items():
        for s, d in subrecords(body):
            if s in MODEL_SUBS.get(t, ()):
                v = d.split(b"\x00")[0].decode("latin-1")
                if v.lower().endswith(".nif"):
                    out.append((edid_of(body), s.decode(), v))
    return out


def verify(package, plugin=None, standalone_sources=None, shared_sources=None):
    """every model the standalone plugin names must reach the player's meshes folder through the standalone install:
    meshes\\NordicEbony\\standalone\\<p> from the vanilla-path folders the FOMOD remaps (standalone_sources), and
    meshes\\NordicEbony\\m|f\\<p> from the always-installed core (shared_sources). Returns the count checked."""
    plugin = plugin or os.path.join(package, "05 Plugin - Standalone", PLUGIN_NAME)
    standalone_sources = standalone_sources or ["04 Ground models and weapons"]
    shared_sources = shared_sources or ["00 Core"]
    missing, n = [], 0
    for edid, s, v in model_paths(plugin):
        n += 1
        low = v.replace("/", "\\")
        if low.lower().startswith(STANDALONE_DIR.lower()):
            rel, roots = low[len(STANDALONE_DIR):], standalone_sources
        else:
            rel, roots = low, shared_sources
        if not any(arma_esl_ci(os.path.join(package, r, "meshes"), rel) for r in roots):
            missing.append("%s %s %s" % (edid, s, v))
    if missing:
        raise SystemExit("build-standalone-esp: the standalone plugin names models the standalone install does not "
                         "ship:\n  " + "\n  ".join(missing))
    return n


def arma_esl_ci(root, rel):
    cur = root
    for part in rel.replace("\\", "/").split("/"):
        if not os.path.isdir(cur):
            return None
        m = next((e for e in os.listdir(cur) if e.lower() == part.lower()), None)
        if m is None:
            return None
        cur = os.path.join(cur, m)
    return cur if os.path.isfile(cur) else None


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--verify":
        print("verified %d model paths" % verify(sys.argv[2]))
    else:
        main(sys.argv[1] if len(sys.argv) > 1 else None)
