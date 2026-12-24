"""TBE resolution engine: d100 roll-under, SL, criticals, opposed rolls,
hit location, AP, Wound Die + Toughness, impairment, Shock, Death Threshold.

Sources (page refs are the TBE core book, quoted verbatim in the Foundry
bundle's data/core_rules.json; code paths mirror module/rules/resolution.mjs,
module/rules/combat.mjs and macros/tbe-attack.js):
  p.15  roll-under          p.18  SL, crits, 01-05 / 99-00
  p.19-20 opposed rolls     p.163 Pierce Armor, Choose Location
  p.171 DoS + Dmg - AP      p.172-174 Wound Die, impairment, Shock, Dying
  Shield rules (TBE core HTML, Combat): shield AP applies to every incoming
  attack unless bypassed; Piercing never reduces it; the weapon-specific
  Circumvent Shield maneuver bypasses it entirely for that hit (cost = the
  weapon's CS column).
  Holtzman shield (Dune setting rule): ranged attacks never harm a covered
  location; a melee hit harms it only with Circumvent Shield (the slow blade).
"""
from dataclasses import dataclass, field
from itertools import combinations

LOCATIONS = ["Body", "R Arm", "L Arm", "R Leg", "L Leg", "Head"]

# Detailed location, read off the second die (the defender's ones die).
DETAIL = {
    "Body": [(1, 5, "Chest"), (6, 8, "Stomach"), (9, 10, "Groin")],
    "Arm": [(1, 2, "Shoulder"), (3, 4, "Bicep"), (5, 5, "Elbow"), (6, 8, "Forearm"), (9, 10, "Hand")],
    "Leg": [(1, 2, "Hip"), (3, 6, "Thigh"), (7, 7, "Knee"), (8, 9, "Shin"), (10, 10, "Foot")],
    "Head": [(1, 2, "Skull"), (3, 4, "Eye"), (5, 6, "Face"), (7, 7, "Nose"), (8, 9, "Ear"), (10, 10, "Neck")],
}


# ------------------------------------------------------------------ d100
@dataclass
class Roll:
    roll: int
    skill: int
    success: bool
    crit: bool
    crit_fail: bool
    sl: int


def is_doubles(r):
    return r == 100 or (r < 100 and r % 11 == 0)


def resolve(r, skill, rules):
    """One d100 roll (1-100, 100 reads '00') against a modified skill."""
    lo, hi = rules["auto_success_max"], rules["auto_fail_min"]
    doubles = is_doubles(r)
    if r >= hi:
        success = False
    elif skill <= 0:
        success = r <= lo
    else:
        success = r <= lo or r <= skill

    crit = crit_fail = False
    if success:
        crit = (r == lo) if skill <= 0 else (doubles or r == skill)
    elif skill < 100:
        crit_fail = doubles and r > skill

    sl = 0
    if success:
        sl = max(1, (r % 100) // 10)       # tens die, 0 counts as 1
        if crit:
            sl += rules["crit_bonus_sl"]
        if skill > 100:
            sl += max(1, ((skill - 100) % 100) // 10)
    return Roll(r, skill, success, crit, crit_fail, sl)


def d100(rng):
    return rng.randint(1, 100)


def opposed_attack(atk, dfn):
    """Attack vs defence. dfn None = undefended. Returns (attacker_wins, dos).

    Cascade as TBE: Attack applies it: more SL wins; SL tied -> critical beats
    non-critical, then higher die roll, then higher modified skill (0 DoS).
    """
    if not atk.success:
        return False, 0
    if dfn is None or not dfn.success:
        return True, atk.sl
    if atk.sl != dfn.sl:
        return atk.sl > dfn.sl, max(0, atk.sl - dfn.sl)
    if atk.crit != dfn.crit:
        return atk.crit, 0
    if atk.roll != dfn.roll:
        return atk.roll > dfn.roll, 0
    return atk.skill >= dfn.skill, 0


# ------------------------------------------------------------------ location
def general_location(ones):
    """Attacker's ones die: 1-5 Body, 6 R Arm, 7 L Arm, 8 R Leg, 9 L Leg, 0 Head."""
    d = 10 if ones == 0 else ones
    return "Body" if d <= 5 else {6: "R Arm", 7: "L Arm", 8: "R Leg", 9: "L Leg", 10: "Head"}[d]


def detail_location(loc, ones):
    d = 10 if ones == 0 else ones
    key = "Arm" if "Arm" in loc else "Leg" if "Leg" in loc else loc
    return next(name for a, b, name in DETAIL[key] if a <= d <= b)


# ------------------------------------------------------------------ target state
@dataclass
class Target:
    toughness: int
    death_threshold: int
    endurance: int
    worn_ap: dict                 # location -> AP from worn armor (before weapon mods)
    resolve_vs_shock: bool = False
    wp: dict = field(default_factory=lambda: {l: 0 for l in LOCATIONS})
    imp: dict = field(default_factory=lambda: {l: 0 for l in LOCATIONS})
    total_wp: int = 0
    shock: bool = False
    unconscious: bool = False
    dead: bool = False
    arm_useless: bool = False
    weapon_arm_useless: bool = False   # the right arm; the blade goes to the off-hand at -20 (p.167)
    dropped: bool = False         # the blade is on the floor
    stunned: bool = False
    prone: bool = False
    resolve_spent: bool = False
    shield_ap: int = 0            # TBE shield: AP vs every attack unless circumvented
    wound_die: int = 0            # 0 = the rules' Wound Die; 20 = Solo Constitution (p.483)
    holtzman: tuple = ()          # locations covered by a Holtzman field (all six = full shield)

    @property
    def lethality_level(self):
        return -(-self.death_threshold // 3)

    @property
    def dying(self):
        return self.shock and self.total_wp > self.lethality_level


def effective_ap(target, loc, weapon, keys, pierce_maneuver, rules):
    """AP at a location after the 4e armor modifier and any Pierce Armor."""
    worn = target.worn_ap.get(loc, 0)
    mod = weapon["armor_mod"]
    if mod > 0 and (worn > 0 or keys["plus_mod_hits_unarmored"]):
        worn += mod * keys["ap_per_plus"]
    pierce = weapon.get("pierce", -mod * keys["pierce_per_minus"] if mod < 0 else 0)
    if pierce_maneuver and worn >= rules["pierce_armor_min_ap"]:
        pierce = pierce + rules["pierce_armor_value"] if keys["pierce_stacks"] else max(pierce, rules["pierce_armor_value"])
    return max(0, worn - pierce)   # Piercing only bypasses worn armor


def circumvent_cost(target, weapon, keys):
    """Circumvent Shield SL: the weapon's CS, plus keys.holtzman_cs_surcharge
    when the target wears a Holtzman field."""
    return weapon["cs_cost"] + (keys.get("holtzman_cs_surcharge", 0) if target.holtzman else 0)


def hit_wp(target, loc, weapon, dos, pierce, circumvent, keys, rules):
    """WP one hit deals at loc, with shields. Holtzman: ranged never harms a
    covered location; melee, or a slow pellet (weapon.slow), harms it only with
    Circumvent Shield."""
    if loc in target.holtzman and not ((weapon.get("melee") or weapon.get("slow")) and circumvent):
        return 0
    if loc in target.holtzman and keys.get("slow_blade_finds_gap"):
        return wound_wp(weapon["dmg"], dos, 0, keys)
    ap = effective_ap(target, loc, weapon, keys, pierce, rules)
    if not circumvent:
        ap += target.shield_ap
    return wound_wp(weapon["dmg"], dos, ap, keys)


def wound_wp(dmg, dos, ap, keys):
    """WP from one hit. keys.armor_dos_mode sets how DoS meets armor (ap > 0):
      linear  - Dmg + DoS - AP (TBE as written)
      stepped - Dmg + step*floor(DoS/step) - AP (4e: each extra success = +1 x3)
      gate    - stopped unless DoS >= ceil(AP / armor_mult), then linear
    Unarmored locations are always linear."""
    mode = keys["armor_dos_mode"]
    if ap > 0 and mode == "stepped":
        step = keys["armor_dos_step"]
        dos = step * (dos // step)
    elif ap > 0 and mode == "gate" and dos < -(-ap // keys["armor_mult"]):
        return 0
    return max(0, dmg + dos - ap)


def apply_wound(target, loc, wp, rng, rules):
    """Mark WP, roll Wound Die + Toughness, resolve impairment and Shock.
    Returns True if this wound impaired the location."""
    if wp <= 0:
        return False
    target.wp[loc] += wp
    target.total_wp += wp
    if target.total_wp > target.death_threshold:      # exceeding it kills, reaching it doesn't (p.174)
        target.dead = True

    die = target.wound_die or rules["wound_die"]
    face = rng.randint(1, die)
    impaired = face != die and face + target.toughness <= target.wp[loc]
    if not impaired:
        return False

    target.imp[loc] += 1
    shock = unconscious = False
    odd = face % 2 == 1
    if target.imp[loc] >= 2:
        shock = True
        unconscious = loc == "Head"
    elif loc == "Body":
        shock = not resolve(d100(rng), target.endurance, rules).success
    elif "Arm" in loc:
        target.dropped |= loc == "R Arm"
        if not odd:
            target.arm_useless = True
            target.weapon_arm_useless |= loc == "R Arm"
    elif "Leg" in loc:
        if odd:
            target.prone = True           # even: hobbled, no run/charge
    elif loc == "Head":
        if odd:
            target.stunned = True
        else:
            shock = unconscious = True

    if shock and target.resolve_vs_shock and not target.resolve_spent:
        target.resolve_spent = True
        shock = unconscious = False
    if shock:
        target.shock = True
        target.prone = True
        target.unconscious = target.unconscious or unconscious
    return True


def incapacitated(target, rule):
    return ((rule["dead"] and target.dead)
            or (rule["shock"] and (target.shock or target.unconscious))
            or (rule["arm_useless"] and target.arm_useless)
            or (rule["stunned"] and target.stunned)
            or (rule["prone"] and target.prone))


# ------------------------------------------------------------------ one attack
def choose_maneuvers(rolled_loc, atk, dos, target, weapon, cfg):
    """Pick the legal maneuver set that maximises the wound.
    Returns (location, pierce_maneuver, circumvent_shield)."""
    rules, keys, tac = cfg["tbe"], cfg["keys"], cfg["tactics"]
    allowed = rules["maneuvers_crit"] if atk.crit else rules["maneuvers_normal"]
    options = []
    if tac["use_choose_location"] and atk.sl >= weapon["cl_cost"]:
        options.append("cl")
    if tac["use_pierce_armor"] and atk.sl >= rules["pierce_armor_sl"]:
        options.append("pa")
    shielded = target.shield_ap > 0 or bool(target.holtzman)
    if (tac.get("use_circumvent_shield", True) and shielded and weapon.get("cs_cost") is not None
            and atk.sl >= circumvent_cost(target, weapon, keys)):
        options.append("cs")

    pref = tac["location_preference"]
    best = None
    for n in range(0, min(allowed, len(options)) + 1):
        for combo in combinations(options, n):
            locs = pref if "cl" in combo else [rolled_loc]
            for loc in locs:
                wp = hit_wp(target, loc, weapon, dos, "pa" in combo, "cs" in combo, keys, rules)
                # more WP first, then fewer maneuvers, then location preference
                score = (wp, -n, -pref.index(loc) if loc in pref else -99)
                if best is None or score > best[0]:
                    best = (score, loc, "pa" in combo, "cs" in combo)
    return best[1], best[2], best[3]


def attack(target, weapon, skill, dodge, cfg, rng):
    """One attack action. Returns dict of what happened."""
    rules, keys = cfg["tbe"], cfg["keys"]
    a = resolve(d100(rng), skill, rules)
    d = resolve(d100(rng), dodge, rules) if cfg["tactics"]["defender_dodges"] else None
    won, dos = opposed_attack(a, d)
    out = {"hit": won, "wounded": False, "impaired": False, "extra_hits": 0, "wp": 0,
           "armored_primary": False, "armored_primary_pen": False}
    if not won:
        return out

    rolled = general_location(a.roll % 10)
    loc, pa, cs = choose_maneuvers(rolled, a, dos, target, weapon, cfg)
    wp = hit_wp(target, loc, weapon, dos, pa, cs, keys, rules)
    out["circumvented"] = cs
    out["shield_blocked"] = wp == 0 and (loc in target.holtzman or target.shield_ap > 0)
    hits = [(loc, wp)]
    if target.worn_ap.get(loc, 0) > 0:
        out["armored_primary"] = True
        out["armored_primary_pen"] = wp > 0

    # Ammo dice: each extra-hit face = another hit at base Dmg, new location.
    n = weapon["ammo_dice"]
    if n and (won or not keys["ammo_extra_hits_need_hit"]):
        extra = sum(rng.randint(1, keys["ammo_die_sides"]) == keys["ammo_extra_hit_face"] for _ in range(n))
        out["extra_hits"] = extra
        for _ in range(extra):
            eloc = general_location(rng.randint(0, 9))
            if keys["extra_hit_location"] == "different":
                while eloc == loc:
                    eloc = general_location(rng.randint(0, 9))
            edos = dos if keys["ammo_extra_hit_adds_dos"] else 0
            ewp = hit_wp(target, eloc, weapon, edos, False, False, keys, rules) if edos else \
                (0 if eloc in target.holtzman else
                 max(0, weapon["dmg"] - effective_ap(target, eloc, weapon, keys, False, rules) - target.shield_ap))
            hits.append((eloc, ewp))

    for hloc, hwp in hits:
        if hwp > 0:
            out["wounded"] = True
            out.setdefault("wound_loc", hloc)
            out["wp"] += hwp
            out["impaired"] |= apply_wound(target, hloc, hwp, rng, rules)
    return out


def blast(target, weapon, dodge, cfg, rng):
    """Blast as a Damaging hazard: Dmg = 4e Blast x mult, reduced by Dodge DoS
    (a standard roll's SL), landing on a rolled general location."""
    rules, keys = cfg["tbe"], cfg["keys"]
    dmg = weapon["blast"] * keys["blast_mult"]
    if keys["blast_dodge_dos_reduces"] and cfg["tactics"]["defender_dodges"]:
        r = resolve(d100(rng), dodge, rules)
        if r.success:
            dmg -= r.sl
    loc = general_location(rng.randint(0, 9))
    wp = max(0, dmg - effective_ap(target, loc, weapon, keys, False, rules))   # shield AP vs hazards: GM discretion, off
    return apply_wound(target, loc, wp, rng, rules), wp
