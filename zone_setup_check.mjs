/*
 * zone_setup_check.mjs -- TBE: Hex Zones and TBE: Fill the Scene (v0.59.0).
 *
 * 1. Hex zones, pure: the grid update, token resizes, shape bounds, the
 *    point test, and hexesInside against a brute-force sweep (mutation:
 *    testing against the bounding box rather than the shape).
 * 2. Snapping as a SEQUENCE: snap, snap again, restore. The drawing is saved
 *    once and survives a second snap (mutation: saving every time replaces
 *    the drawing with the previous snap, so restore cannot get it back).
 * 3. Hex Zones glue against a stub scene: GM only, grid written, tokens
 *    resized, Regions snapped, a zone made from selected tokens.
 * 4. Fill the scene, pure: proposals are cleaned, approval MERGES hazards
 *    (mutation: replacing them wipes a hazard the GM set in Zone Hazards).
 * 5. Fill the scene glue: a player's proposal is a public card; only a GM
 *    decides; a cancelled dialog claims nothing; two GMs approving in the
 *    same tick write once, through the real card-claim arbiter (mutation: no
 *    guard writes twice).
 * 6. The built macros are in the pack and say so when the system is missing.
 *
 * The hex grid here is a stub (flat-top, odd columns). In Foundry the
 * geometry is the canvas's own grid; table-smoke.mjs probes that API.
 */
import { readFileSync } from "node:fs";
import * as H from "./system/the-broken-empires/module/helpers/hex-zones.mjs";
import * as F from "./system/the-broken-empires/module/helpers/fill-scene.mjs";
import { makeArbiter } from "./system/the-broken-empires/module/rules/card-claim.mjs";

let pass = 0, fail = 0;
const check = (cond, label, extra) => {
  if (cond) { pass++; console.log("  PASS  " + label); }
  else { fail++; console.log("  FAIL  " + label + (extra !== undefined ? "  <- " + JSON.stringify(extra).slice(0, 300) : "")); }
};
const SCOPE = H.SCOPE;
const tick = () => new Promise((r) => setTimeout(r, 0));

/* Flat-top hexes, odd columns shoved down: size = width corner to corner. */
function hexGrid(size, type = 4) {
  const w = size, h = (Math.sqrt(3) / 2) * size, colStep = 0.75 * w;
  const center = ({ i, j }) => ({ x: j * colStep + w / 2, y: i * h + h / 2 + (j % 2 !== 0 ? h / 2 : 0) });
  return {
    type, size,
    getCenterPoint: center,
    getOffset(p) {
      const j0 = Math.floor(p.x / colStep);
      let best = null, bd = Infinity;
      for (let j = j0 - 1; j <= j0 + 1; j++) {
        const i0 = Math.floor((p.y - (j % 2 !== 0 ? h / 2 : 0)) / h);
        for (let i = i0 - 1; i <= i0 + 1; i++) {
          const c = center({ i, j }), d = Math.hypot(c.x - p.x, c.y - p.y);
          if (d < bd) { bd = d; best = { i, j }; }
        }
      }
      return best;
    },
    getVertices(o) {
      const c = center(o);
      return [0, 60, 120, 180, 240, 300].map((a) => ({ x: c.x + (w / 2) * Math.cos((a * Math.PI) / 180), y: c.y + (w / 2) * Math.sin((a * Math.PI) / 180) }));
    }
  };
}

console.log("\n1. Hex zones, pure");
{
  const g = H.gridChanges({ type: 4, size: "200" });
  check(g["grid.type"] === 4 && g["grid.size"] === 200 && g["grid.distance"] === 1 && g["grid.units"] === "zone", "hex columns, 200 px, distance 1, unit zone", g);
  let threw = false; try { H.gridChanges({ type: 1, size: 200 }); } catch (e) { threw = true; }
  check(threw, "a square grid type is refused");
  threw = false; try { H.gridChanges({ type: 2, size: 10 }); } catch (e) { threw = true; }
  check(threw, "a 10 px hex is refused");
  const ups = H.tokenResizes([{ id: "a", width: 1, height: 1 }, { id: "b", width: 0.5, height: 0.5 }]);
  check(ups.length === 1 && ups[0]._id === "a" && ups[0].width === 0.5, "only tokens not already 0.5 are resized", ups);

  const b = H.boundsOfShapes([{ type: "polygon", points: [10, 20, 110, 20, 60, 220] }, { type: "rectangle", x: 0, y: 0, width: 500, height: 500, hole: true }]);
  check(b && b.x === 10 && b.y === 20 && b.width === 100 && b.height === 200, "polygon bounds; a hole does not widen them", b);
  const rb = H.boundsOfShapes([{ type: "rectangle", x: 0, y: 0, width: 100, height: 100, rotation: 45 }]);
  check(rb.width >= 141 && rb.x <= -20, "a rotated rectangle's bounds hold its corners", rb);
  check(H.boundsOfShapes([]) === null, "no shapes, no bounds");

  const tri = [{ type: "polygon", points: [0, 0, 100, 0, 0, 100] }];
  check(H.insideShapes(tri, { x: 10, y: 10 }) && !H.insideShapes(tri, { x: 90, y: 90 }), "polygon point test");
  const holed = [{ type: "rectangle", x: 0, y: 0, width: 100, height: 100 }, { type: "circle", x: 50, y: 50, radius: 10, hole: true }];
  check(H.insideShapes(holed, { x: 5, y: 5 }) && !H.insideShapes(holed, { x: 50, y: 50 }), "a hole subtracts");

  const grid = hexGrid(200);
  const brute = (shapes) => {
    const out = new Set();
    for (let i = -3; i < 20; i++) for (let j = -3; j < 20; j++) if (H.insideShapes(shapes, grid.getCenterPoint({ i, j }))) out.add(i + "," + j);
    return out;
  };
  const shapesList = [
    [{ type: "rectangle", x: 140, y: 80, width: 520, height: 330 }],
    [{ type: "polygon", points: [300, 50, 900, 300, 400, 800] }],
    [{ type: "ellipse", x: 700, y: 700, radiusX: 400, radiusY: 160 }],
    [{ type: "rectangle", x: 150, y: 170, width: 300, height: 20 }]
  ];
  let allEqual = true;
  for (const s of shapesList) {
    const got = new Set(H.hexesInside(grid, H.boundsOfShapes(s), (p) => H.insideShapes(s, p)).map((o) => o.i + "," + o.j));
    const want = brute(s);
    if (got.size !== want.size || [...want].some((k) => !got.has(k))) { allEqual = false; console.log("    differs", [...want].filter((k) => !got.has(k))); }
  }
  check(allEqual, "hexesInside finds exactly the hexes whose centre is inside, for 4 shapes");

  const src = readFileSync("system/the-broken-empires/module/helpers/hex-zones.mjs", "utf8");
  const mut = src.replace("if (inside(c)) { seen.add(key(o));", "if (c.x >= bounds.x && c.x <= bounds.x + bounds.width && c.y >= bounds.y && c.y <= bounds.y + bounds.height) { seen.add(key(o));");
  check(mut !== src, "(sanity) bounding-box mutation applied");
  const M = await import("data:text/javascript," + encodeURIComponent(mut));
  let missed = false;
  for (const s of shapesList) {
    const got = M.hexesInside(grid, M.boundsOfShapes(s), (p) => M.insideShapes(s, p)).length;
    if (got !== brute(s).size) missed = true;
  }
  check(missed, "mutation: testing hexes against the bounding box instead of the shape is caught by the sweep");
}

console.log("\n2. Snapping is a sequence: snap, snap again, restore");
{
  const grid = hexGrid(200);
  const drawn = [{ type: "rectangle", x: 140, y: 80, width: 520, height: 330, hole: false }];
  const region = (mod = H) => {
    const r = { id: "r1", name: "Yard", shapes: JSON.parse(JSON.stringify(drawn)), flags: {},
      apply(u) {
        if (u.shapes) this.shapes = JSON.parse(JSON.stringify(u.shapes));
        for (const [k, v] of Object.entries(u)) {
          if (k === "flags." + SCOPE + "." + mod.DRAWN) { this.flags[SCOPE] = this.flags[SCOPE] || {}; this.flags[SCOPE][mod.DRAWN] = JSON.parse(JSON.stringify(v)); }
          if (k === "flags." + SCOPE + ".-=" + mod.DRAWN) delete this.flags[SCOPE][mod.DRAWN];
        }
      } };
    return r;
  };
  const run = (mod) => {
    const r = region(mod);
    const inside = (p) => mod.insideShapes(r.flags?.[SCOPE]?.[mod.DRAWN] ?? r.shapes, p);
    const p1 = mod.planSnap(r, grid, inside); r.apply(p1.update);
    const after1 = JSON.stringify(r.shapes);
    const p2 = mod.planSnap(r, grid, inside); r.apply(p2.update);
    const after2 = JSON.stringify(r.shapes);
    const rs = mod.planRestore(r); r.apply(rs);
    return { r, p1, after1, after2 };
  };
  const { r, p1, after1, after2 } = run(H);
  check(p1.hexes > 1 && p1.update.shapes.every((s) => s.type === "polygon" && s.points.length === 12), "snap: one 6-corner polygon per hex", p1.hexes);
  check(after1 === after2, "snapping twice gives the same hexes");
  check(JSON.stringify(r.shapes) === JSON.stringify(drawn), "restore puts back the shape as drawn", r.shapes);
  check(!(H.DRAWN in (r.flags[SCOPE] ?? {})), "restore removes the saved copy");
  const empty = { shapes: [{ type: "rectangle", x: 5, y: 5, width: 4, height: 4 }], flags: {} };
  const pe = H.planSnap(empty, grid, (p) => H.insideShapes(empty.shapes, p));
  check(pe.update === null && /no hex centre/.test(pe.reason), "a Region too small for any hex centre is left as drawn, with a reason");

  const src = readFileSync("system/the-broken-empires/module/helpers/hex-zones.mjs", "utf8");
  const mut = src.replace("  if (!drawn) update[", "  update[").replace("const source = drawn ?? region.shapes ?? [];", "const source = region.shapes ?? [];");
  check(mut !== src, "(sanity) save-every-time mutation applied");
  const M = await import("data:text/javascript," + encodeURIComponent(mut));
  const m = run(M);
  check(JSON.stringify(m.r.shapes) !== JSON.stringify(drawn), "mutation: saving on every snap loses the drawing, which restore then cannot bring back");
}

/* ---- stub Foundry for the glue ------------------------------------------- */
const log = [];
const notify = { info: (m) => log.push(["info", m]), warn: (m) => log.push(["warn", m]), error: (m) => log.push(["error", m]) };
const coll = (arr) => Object.assign(arr, { get: (id) => arr.find((x) => x.id === id), contents: arr, size: arr.length });
let dialogAnswers = [];
globalThis.ui = { notifications: notify };
globalThis.foundry = {
  utils: { getProperty: (o, p) => p.split(".").reduce((v, k) => v?.[k], o) },
  applications: { api: { DialogV2: { prompt: async (o) => { log.push(["dialog", o.window.title]); return dialogAnswers.shift() ?? null; } } } }
};
globalThis.Hooks = { once: () => 1, off: () => {}, on: () => {} };
const messages = [];
globalThis.ChatMessage = {
  getSpeaker: (o) => ({ alias: o?.alias ?? "speaker" }),
  create: async (data) => {
    const m = { id: "m" + (messages.length + 1), ...JSON.parse(JSON.stringify(data)), updates: [],
      async update(u) { this.updates.push(u); if (u.content) this.content = u.content;
        const d = u["flags." + SCOPE + "." + F.FLAG + ".decided"]; if (d) this.flags[SCOPE][F.FLAG].decided = d; } };
    messages.push(m); return m;
  }
};

function mkRegion(id, name, flags = {}) {
  return { id, name, shapes: [{ type: "rectangle", x: 140, y: 80, width: 520, height: 330 }], flags: JSON.parse(JSON.stringify(flags)), updates: [],
    async update(u) {
      this.updates.push(u);
      for (const [k, v] of Object.entries(u)) {
        if (k === "shapes") this.shapes = v;
        else if (k.startsWith("flags." + SCOPE + ".")) { this.flags[SCOPE] = this.flags[SCOPE] || {}; this.flags[SCOPE][k.split(".").pop()] = JSON.parse(JSON.stringify(v)); }
      }
      await tick();
    } };
}

console.log("\n3. Hex Zones glue");
{
  const regions = coll([mkRegion("r1", "Yard"), mkRegion("r2", "Speck")]);
  regions[1].shapes = [{ type: "rectangle", x: 5, y: 5, width: 4, height: 4 }];
  const tokens = coll([{ id: "t1", width: 1, height: 1 }, { id: "t2", width: 1, height: 1 }]);
  const scene = { id: "s1", name: "Ambush", grid: { type: 1, size: 100, distance: 5, units: "ft" }, regions, tokens, updates: [], embedded: [],
    async update(u) { this.updates.push(u); for (const [k, v] of Object.entries(u)) this.grid[k.split(".")[1]] = v;
      canvas.grid = Object.assign(hexGrid(this.grid.size, this.grid.type)); },
    async updateEmbeddedDocuments(type, ups) { this.embedded.push([type, ups]); return ups; },
    async createEmbeddedDocuments(type, data) { this.embedded.push(["create:" + type, data]); return data.map((d) => ({ ...d, id: "new" })); } };
  globalThis.canvas = { scene, grid: { type: 1, size: 100 }, tokens: { controlled: [{ center: { x: 100, y: 87 } }, { center: { x: 110, y: 90 } }, { center: { x: 400, y: 260 } }] } };
  globalThis.game = { user: { isGM: false } };
  const refused = await H.open();
  check(/only a GM/.test(refused) && !scene.updates.length, "a player is told it is a GM tool and nothing changes", refused);

  game.user.isGM = true;
  dialogAnswers = [{ type: "4", size: "200", units: "zone", tokens: "on", snap: "on", fromTokens: "on", zoneName: "Ditch" }];
  const said = await H.open();
  check(scene.grid.type === 4 && scene.grid.size === 200 && scene.grid.distance === 1 && scene.grid.units === "zone", "the scene grid is hex zones", scene.grid);
  const resized = scene.embedded.find((e) => e[0] === "Token");
  check(resized && resized[1].length === 2 && resized[1].every((u) => u.width === 0.5), "both tokens shrunk to 0.5");
  check(regions[0].shapes.length > 1 && regions[0].shapes.every((s) => s.type === "polygon"), "the Yard is snapped to hexes");
  check(regions[1].updates.length === 0 && /Speck \(no hex centre/.test(said), "the tiny Region is left as drawn and named", said);
  const made = scene.embedded.find((e) => e[0] === "create:Region");
  check(made && made[1][0].name === "Ditch" && made[1][0].shapes.length === 2, "a zone from the hexes under 3 tokens (two share a hex): 2 hexes", made?.[1]?.[0]?.shapes?.length);
  check(/grid set to hex zones of 200 px/.test(said), "the summary says what changed", said);

  dialogAnswers = [{ type: "4", size: "200", units: "zone", restore: "on" }];
  const said2 = await H.open();
  check(regions[0].shapes.length === 1 && regions[0].shapes[0].type === "rectangle", "undo puts the drawing back", regions[0].shapes);
  check(scene.updates.length === 1 && /1 Region\(s\) put back/.test(said2), "an unchanged grid is not written again", said2);

  dialogAnswers = [{ type: "1", size: "200", units: "zone" }];
  const bad = await H.open();
  check(/Nothing changed/.test(bad) && scene.grid.type === 4, "a square type from a tampered form is refused, nothing changed", bad);
}

console.log("\n4. Fill the scene, pure");
{
  const regions = [{ id: "r1", name: "Yard" }];
  check(!F.readProposal({ text: "  ", regionId: "r1" }, regions).ok, "an empty line is refused");
  check(!F.readProposal({ text: "x", regionId: "zz" }, regions).ok, "an unknown zone is refused");
  const p = F.readProposal({ text: "  Smoke   from the cart ", regionId: "r1", hazard: "bogus" }, regions);
  check(p.ok && p.proposal.text === "Smoke from the cart" && p.proposal.hazard === "", "text is tidied and an unknown hazard is dropped", p);
  check(F.readProposal({ text: "x".repeat(500), regionId: "r1" }, regions).proposal.text.length === F.MAX_TEXT, "text is capped");

  const region = { flags: { [SCOPE]: { hazards: { confined: true, damaging: 12 }, features: [{ text: "old", by: "u0" }] } } };
  const a = F.planApproval(region, { text: "Smoke", hazard: "obscured", by: "u1" });
  const hz = a.update["flags." + SCOPE + ".hazards"];
  check(a.ok && hz.obscured === true && hz.confined === true && hz.damaging === 12, "approval adds Obscured and keeps Confined and Damaging 12", hz);
  check(a.update["flags." + SCOPE + ".features"].length === 2, "the feature is appended to the zone's list");
  const d = F.planApproval(region, { text: "Embers", hazard: "damaging", damage: "5", by: "u1" });
  check(d.update["flags." + SCOPE + ".hazards"].damaging === 12, "a smaller Damaging amount does not lower the zone's 12");
  check(!F.planApproval(region, { text: "Embers", hazard: "damaging", by: "u1" }).ok, "Damaging without an amount is refused");
  const n = F.planApproval(region, { text: "A shrine", hazard: "", by: "u1" });
  check(n.ok && !("flags." + SCOPE + ".hazards" in n.update), "a description-only feature does not touch hazards");
  check(!/<script/.test(F.proposalHtml({ zone: "<b>", text: "<script>x</script>", hazard: "" }, "<i>")), "card text is escaped");
  check(/data-tbe-gm-only/.test(F.proposalHtml({ zone: "Y", text: "t", hazard: "" }, "P")), "the Approve buttons are marked GM-only");

  const src = readFileSync("system/the-broken-empires/module/helpers/fill-scene.mjs", "utf8");
  const mut = src.replace("const hazards = { ...(raw.hazards ?? {}) };", "const hazards = {};");
  check(mut !== src, "(sanity) replace-not-merge mutation applied");
  const M = await import("data:text/javascript," + encodeURIComponent(mut.replace('from "../rules/zones.mjs"',
    'from "' + new URL("./system/the-broken-empires/module/rules/zones.mjs", import.meta.url).href + '"')));
  const ma = M.planApproval(region, { text: "Smoke", hazard: "obscured", by: "u1" });
  check(!ma.update["flags." + SCOPE + ".hazards"].confined, "mutation: replacing hazards wipes the GM's Confined, which the merge assertion rejects");
}

console.log("\n5. Fill the scene glue");
{
  const yard = mkRegion("r1", "Yard", { [SCOPE]: { hazards: { confined: true } } });
  const scene = { id: "s1", name: "Ambush", regions: coll([yard]) };
  globalThis.canvas = { scene, tokens: { controlled: [{ center: { x: 300, y: 200 } }] } };
  globalThis.game = { user: { isGM: false, id: "P1", name: "Ana" }, users: { get: (id) => ({ name: id === "P1" ? "Ana" : "GM" }) },
    scenes: { get: (id) => (id === "s1" ? scene : null) }, messages: { get: (id) => messages.find((m) => m.id === id) } };
  const inside = (r, p) => H.insideShapes(r.shapes, p);

  dialogAnswers = [{ regionId: "r1", text: "Smoke from the cart", hazard: "obscured" }];
  log.length = 0;
  await F.open({ insideRegion: inside });
  const card = messages.at(-1);
  const pf = card?.flags?.[SCOPE]?.[F.FLAG];
  check(pf?.kind === "proposal" && pf.by === "P1" && pf.regionId === "r1" && pf.sceneId === "s1", "a player's open() goes straight to a proposal card", pf);
  check(!card.whisper && /Smoke from the cart/.test(card.content), "the proposal is public");

  const claims = new Map();
  const arbiter = makeArbiter({ readClaim: (id, a) => claims.get(id + a) ?? null, writeClaim: async (id, a, c) => { await tick(); claims.set(id + a, c); } });
  const claim = (id, a) => arbiter(id, a, game.user.id).then((r) => ({ ...r, notice: r.ok ? null : "Already done." }));

  log.length = 0;
  await F.decide(card, true, { claim });
  check(!yard.updates.length && log.some((l) => l[0] === "warn" && /Only the GM/.test(l[1])), "a player's Approve is a sentence, and nothing is written");

  game.user = { isGM: true, id: "GM1", name: "GM" };
  dialogAnswers = [null];
  await F.decide(card, true, { claim });
  check(!yard.updates.length && !claims.size, "a cancelled approval dialog claims nothing and writes nothing");

  dialogAnswers = [{ text: "Smoke from the cart", hazard: "obscured" }, { text: "Smoke from the cart", hazard: "obscured" }];
  await Promise.all([F.decide(card, true, { claim }), F.decide(card, true, { claim })]);
  check(yard.updates.length === 1, "two approvals in the same tick write the zone once", yard.updates.length);
  check(yard.flags[SCOPE].hazards.obscured === true && yard.flags[SCOPE].hazards.confined === true, "the zone carries Obscured and keeps Confined", yard.flags[SCOPE].hazards);
  check(F.featuresOf(yard).length === 1 && F.featuresOf(yard)[0].by === "P1", "the feature is credited to the player");
  check(/In the scene, as <b>Obscured/.test(card.content) && !/data-tbe-fill="approve"/.test(card.content), "the card now says it is in the scene, with no buttons left");
  log.length = 0;
  await F.decide(card, false, { claim });
  check(yard.updates.length === 1 && log.some((l) => /already decided/.test(l[1])), "a late Set aside on a decided card changes nothing");

  dialogAnswers = [{ regionId: "r1", text: "A crowd", hazard: "" }];
  await F.propose({ sceneId: "s1" });
  const card2 = messages.at(-1);
  await Promise.all([F.decide(card2, false, { claim }), F.decide(card2, false, { claim })]);
  check(yard.updates.length === 1 && /Set aside/.test(card2.content), "Set aside writes nothing to the zone and says so");

  /* Mutation: no guard. Two approvals both write. */
  const free = async () => ({ ok: true });
  const yard2 = mkRegion("r9", "Field");
  scene.regions.push(yard2);
  dialogAnswers = [{ regionId: "r9", text: "Mud", hazard: "rough" }];
  await F.propose({ sceneId: "s1" });
  const card3 = messages.at(-1);
  dialogAnswers = [{ text: "Mud", hazard: "rough" }, { text: "Mud", hazard: "rough" }];
  await Promise.all([F.decide(card3, true, { claim: free }), F.decide(card3, true, { claim: free })]);
  check(yard2.updates.length === 2, "mutation: without the claim, two approvals write twice (what section 5 rejects)");

  dialogAnswers = [{ z0: "on", z1: "on", ask: "" }];
  await F.open({ insideRegion: inside });
  const prompt = messages.at(-1);
  check(prompt.flags[SCOPE][F.FLAG].kind === "prompt" && /data-tbe-fill="propose"/.test(prompt.content) && /Smoke from the cart/.test(prompt.content),
    "the GM's prompt card has Add a feature and lists the zone's features so far");
  globalThis.canvas = { scene: { id: "s2", regions: coll([]) } };
  log.length = 0;
  await F.open({ insideRegion: inside });
  check(log.some((l) => l[0] === "warn" && /no zones yet/.test(l[1])), "a scene with no Regions says how to make them");
}

console.log("\n5b. The card listener and the GM-only buttons");
{
  let handler = null;
  const hooks = {};
  globalThis.Hooks = { once: () => 1, off: () => {}, on: (n, f) => { hooks[n] = f; } };
  F.install({ claim: async () => ({ ok: true }), insideRegion: () => false, root: { addEventListener: (t, f) => { if (t === "click") handler = f; } } });
  check(typeof handler === "function" && hooks.renderChatMessageHTML && hooks.renderChatMessage, "one click listener, and both render hooks (V12 and V13+)");
  const scene = { id: "s1", name: "Ambush", regions: coll([mkRegion("r1", "Yard")]) };
  globalThis.canvas = { scene, tokens: { controlled: [] } };
  const prompt = await ChatMessage.create({ content: "", flags: { [SCOPE]: { [F.FLAG]: { kind: "prompt", sceneId: "s1", regionIds: ["r1"] } } } });
  globalThis.game = { user: { isGM: false, id: "P2", name: "Bo" }, users: { get: () => ({ name: "Bo" }) },
    scenes: { get: () => scene }, messages: { get: (id) => messages.find((m) => m.id === id) } };
  const btn = { dataset: { tbeFill: "propose" }, disabled: false, closest: () => ({ dataset: { messageId: prompt.id } }) };
  dialogAnswers = [{ regionId: "r1", text: "Broken glass", hazard: "rough" }];
  const before = messages.length;
  await handler({ target: { closest: () => btn }, preventDefault() {} });
  check(messages.length === before + 1 && messages.at(-1).flags[SCOPE][F.FLAG].text === "Broken glass" && !btn.disabled,
    "a player's click on Add a feature posts their proposal, and the button is enabled again");
  const removed = [];
  const el = { querySelectorAll: (sel) => (sel === "[data-tbe-gm-only]" ? [{ remove: () => removed.push(1) }] : []) };
  hooks.renderChatMessageHTML({}, el);
  hooks.renderChatMessage({}, [el]);
  check(removed.length === 2, "a player's client removes the GM-only buttons, for an element and for jQuery");
  game.user.isGM = true;
  removed.length = 0;
  hooks.renderChatMessageHTML({}, el);
  check(removed.length === 0, "the GM keeps them");
}

console.log("\n6. The built macros");
{
  const docs = JSON.parse(readFileSync("data/solo_docs.json", "utf8"));
  const AF = Object.getPrototypeOf(async function () {}).constructor;
  for (const name of ["TBE: Hex Zones", "TBE: Fill the Scene"]) {
    const cmd = docs.macros.find((m) => m.name === name)?.command;
    check(!!cmd, name + " is in the macro pack");
    if (!cmd) continue;
    const warned = [];
    const fn = new AF("canvas", "game", "foundry", "ui", "ChatMessage", "Roll", "CONFIG", "speaker", "actor", "token", "character", "scope", "event", "{" + cmd + "\n}");
    await fn({}, { user: { isGM: true }, settings: { get: () => "publicroll" } }, globalThis.foundry, { notifications: { warn: (m) => warned.push(m), info: () => {} } }, {}, class {}, {});
    check(warned.some((m) => /v0\.59\.0/.test(m)), name + " without the system says what it needs");
  }
}

console.log("\n" + pass + " passed, " + fail + " failed");
process.exit(fail ? 1 : 0);
