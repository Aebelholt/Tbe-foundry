/* Hex zones, v0.59.0. Scene set-up, not a rule: nothing here touches a roll.
 *
 * The quick way to run zones on a battle map is the T2k way: one big hex is
 * one zone. Set the grid to hexes, a distance of 1 and the unit "zone", and
 * Foundry's own ruler counts zones. A hazard still needs a Scene Region
 * (rules/zones.mjs reads hazards from Regions), and a Region drawn by hand
 * never lines up with the hexes. So this does three things:
 *
 *   1. sets the scene's grid to hex zones,
 *   2. shrinks the scene's tokens so several share one hex,
 *   3. snaps Regions to whole hexes: every hex whose centre lies inside the
 *      Region becomes one hexagon of it. A GM draws a rough shape round an
 *      area and gets the exact hexes. The drawn shapes are kept on the Region
 *      (flags[SCOPE].drawnShapes) so the snap can be undone.
 * Plus: a new zone from the hexes under the selected tokens.
 *
 * The hex geometry is Foundry's, never ours: getOffset, getCenterPoint and
 * getVertices on the grid the canvas actually draws (V12+). A second
 * implementation of hex maths would drift from what the players see.
 * The pure parts take the grid and the point test as arguments.
 */
export const SCOPE = "the-broken-empires";
export const DRAWN = "drawnShapes";
export const DEFAULT_TOKEN_SCALE = 0.5;

/* Foundry's grid type numbers, stable since V10 (CONST.GRID_TYPES). */
export const HEX_TYPES = [
  { value: 4, label: "Hex columns, flat top (odd)" },
  { value: 5, label: "Hex columns, flat top (even)" },
  { value: 2, label: "Hex rows, pointy top (odd)" },
  { value: 3, label: "Hex rows, pointy top (even)" }
];
export const isHexType = (t) => HEX_TYPES.some((h) => h.value === Number(t));

/** The scene update that makes every hex one zone. */
export function gridChanges({ type, size, units = "zone" }) {
  const t = Number(type), s = Math.round(Number(size));
  if (!isHexType(t)) throw new Error("not a hex grid type: " + type);
  if (!(s >= 50 && s <= 2000)) throw new Error("hex size must be 50-2000 pixels, got " + size);
  return { "grid.type": t, "grid.size": s, "grid.distance": 1, "grid.units": String(units || "zone") };
}

/** Token resizes for a scene, skipping tokens already that size. */
export function tokenResizes(tokens, scale = DEFAULT_TOKEN_SCALE) {
  const s = Number(scale);
  if (!(s > 0 && s <= 1)) throw new Error("token scale must be above 0 and at most 1");
  return (tokens ?? []).filter((t) => t.width !== s || t.height !== s)
    .map((t) => ({ _id: t.id ?? t._id, width: s, height: s }));
}

/** A conservative bounding box of a Region's shape data, or null. */
export function boundsOfShapes(shapes) {
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  const add = (x, y) => { x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y); };
  for (const s of shapes ?? []) {
    if (!s || s.hole) continue;
    if (s.type === "polygon") {
      for (let i = 0; i + 1 < (s.points?.length ?? 0); i += 2) add(s.points[i], s.points[i + 1]);
    } else if (s.type === "rectangle") {
      if (s.rotation) {
        /* Rotation is about the centre; the circumscribed circle holds it. */
        const cx = s.x + s.width / 2, cy = s.y + s.height / 2, r = Math.hypot(s.width, s.height) / 2;
        add(cx - r, cy - r); add(cx + r, cy + r);
      } else { add(s.x, s.y); add(s.x + s.width, s.y + s.height); }
    } else if (s.type === "circle") {
      add(s.x - s.radius, s.y - s.radius); add(s.x + s.radius, s.y + s.radius);
    } else if (s.type === "ellipse") {
      const r = Math.max(s.radiusX, s.radiusY);
      add(s.x - r, s.y - r); add(s.x + r, s.y + r);
    }
  }
  return Number.isFinite(x0) ? { x: x0, y: y0, width: x1 - x0, height: y1 - y0 } : null;
}

const key = (o) => o.i + "," + o.j;

/**
 * Every hex whose centre is inside, as grid offsets {i, j}.
 * @param grid   Foundry grid: getOffset({x,y}), getCenterPoint({i,j})
 * @param bounds {x, y, width, height}
 * @param inside ({x, y}) => boolean
 */
export function hexesInside(grid, bounds, inside) {
  if (!bounds) return [];
  const a = grid.getOffset({ x: bounds.x, y: bounds.y });
  const b = grid.getOffset({ x: bounds.x + bounds.width, y: bounds.y + bounds.height });
  const out = [], seen = new Set();
  for (let i = Math.min(a.i, b.i) - 1; i <= Math.max(a.i, b.i) + 1; i++) {
    for (let j = Math.min(a.j, b.j) - 1; j <= Math.max(a.j, b.j) + 1; j++) {
      const c = grid.getCenterPoint({ i, j });
      const o = grid.getOffset(c);
      if (seen.has(key(o))) continue;
      if (inside(c)) { seen.add(key(o)); out.push({ i: o.i, j: o.j }); }
    }
  }
  return out;
}

/** The hexes under a set of points (token centres), each once. */
export function hexesUnder(grid, points) {
  const out = [], seen = new Set();
  for (const p of points ?? []) {
    const o = grid.getOffset(p);
    if (!seen.has(key(o))) { seen.add(key(o)); out.push({ i: o.i, j: o.j }); }
  }
  return out;
}

/** Region shape data, one hexagon per offset, from Foundry's own vertices. */
export function hexShapes(grid, offsets) {
  return (offsets ?? []).map((o) => {
    const v = grid.getVertices(o);
    if (!Array.isArray(v) || v.length < 6) throw new Error("the grid did not give a hexagon for " + key(o) + "; is the scene a hex grid?");
    return { type: "polygon", hole: false, points: v.flatMap((p) => [Math.round(p.x), Math.round(p.y)]) };
  });
}

/**
 * What snapping one Region would do. Never empties a Region: one with no hex
 * centre inside is left as drawn and reported.
 * @returns {{update: object|null, hexes: number, reason?: string}}
 */
export function planSnap(region, grid, inside) {
  const drawn = region.flags?.[SCOPE]?.[DRAWN] ?? null;
  const source = drawn ?? region.shapes ?? [];
  const plain = (s) => (typeof s?.toObject === "function" ? s.toObject() : JSON.parse(JSON.stringify(s)));
  const hexes = hexesInside(grid, boundsOfShapes(source.map(plain)), inside);
  if (!hexes.length) return { update: null, hexes: 0, reason: "no hex centre is inside it" };
  const update = { shapes: hexShapes(grid, hexes) };
  /* Keep the GM's drawing the first time only, so snapping twice does not
     overwrite the drawing with the previous snap. */
  if (!drawn) update["flags." + SCOPE + "." + DRAWN] = source.map(plain);
  return { update, hexes: hexes.length };
}

/** Undoing a snap: the drawn shapes back, the saved copy removed. */
export function planRestore(region) {
  const drawn = region.flags?.[SCOPE]?.[DRAWN];
  if (!Array.isArray(drawn) || !drawn.length) return null;
  return { shapes: drawn, ["flags." + SCOPE + ".-=" + DRAWN]: null };
}

/* A point test against shape data, used while snapping a Region whose saved
 * drawing (not its current hexes) is the source. Polygons by even-odd,
 * rectangles and ellipses by their own maths; holes subtract. */
export function insideShapes(shapes, p) {
  let hit = false, hole = false;
  for (const s of shapes ?? []) {
    let h = false;
    if (s.type === "polygon") {
      const pts = s.points ?? [];
      for (let a = 0, b = pts.length - 2; a < pts.length; b = a, a += 2) {
        const xa = pts[a], ya = pts[a + 1], xb = pts[b], yb = pts[b + 1];
        if ((ya > p.y) !== (yb > p.y) && p.x < ((xb - xa) * (p.y - ya)) / (yb - ya) + xa) h = !h;
      }
    } else if (s.type === "rectangle") {
      let x = p.x, y = p.y;
      if (s.rotation) {
        const cx = s.x + s.width / 2, cy = s.y + s.height / 2, r = (-s.rotation * Math.PI) / 180;
        const dx = p.x - cx, dy = p.y - cy;
        x = cx + dx * Math.cos(r) - dy * Math.sin(r); y = cy + dx * Math.sin(r) + dy * Math.cos(r);
      }
      h = x >= s.x && x <= s.x + s.width && y >= s.y && y <= s.y + s.height;
    } else if (s.type === "circle") {
      h = Math.hypot(p.x - s.x, p.y - s.y) <= s.radius;
    } else if (s.type === "ellipse") {
      let dx = p.x - s.x, dy = p.y - s.y;
      if (s.rotation) {
        const r = (-s.rotation * Math.PI) / 180;
        [dx, dy] = [dx * Math.cos(r) - dy * Math.sin(r), dx * Math.sin(r) + dy * Math.cos(r)];
      }
      h = (dx * dx) / (s.radiusX * s.radiusX) + (dy * dy) / (s.radiusY * s.radiusY) <= 1;
    }
    if (h) { if (s.hole) hole = true; else hit = true; }
  }
  return hit && !hole;
}

/* ---- Foundry glue -------------------------------------------------------- */

const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
const plainShapes = (r) => (r.flags?.[SCOPE]?.[DRAWN] ?? Array.from(r.shapes ?? []))
  .map((s) => (typeof s?.toObject === "function" ? s.toObject() : s));

/** The grid the canvas draws for this scene, once it matches the scene's data.
 *  After a grid change the canvas redraws asynchronously, so wait for it. */
async function gridFor(scene, wait = 8000) {
  const ready = () => {
    const g = canvas?.grid, d = scene.grid ?? {};
    return canvas?.scene?.id === scene.id && typeof g?.getVertices === "function" &&
      typeof g?.getOffset === "function" && g.type === d.type && g.size === d.size ? g : null;
  };
  if (ready()) return ready();
  await new Promise((resolve) => {
    const id = Hooks.once("canvasReady", () => resolve());
    setTimeout(() => { Hooks.off?.("canvasReady", id); resolve(); }, wait);
  });
  return ready();
}

async function ask(title, content, okLabel) {
  const DV2 = foundry.applications?.api?.DialogV2;
  if (DV2) return DV2.prompt({ window: { title }, content, rejectClose: false,
    ok: { label: okLabel, callback: (ev, btn) => Object.fromEntries(new FormData(btn.form)) } });
  return new Promise((resolve) => new Dialog({ title, content, close: () => resolve(null),
    buttons: { ok: { label: okLabel, callback: (html) => resolve(Object.fromEntries(new FormData((html[0] ?? html).querySelector("form")))) } },
    default: "ok" }).render(true));
}

/** The dialog. GM only. Returns a one-line summary for the notification. */
export async function open() {
  if (!game.user?.isGM) return "Hex Zones changes the scene, so only a GM can run it.";
  const scene = canvas?.scene;
  if (!scene) return "Open the scene you want to set up first.";
  const g = scene.grid ?? {};
  const hexNow = isHexType(g.type);
  const regions = Array.from(scene.regions ?? []);
  const snapped = regions.filter((r) => planRestore(r));
  const selected = Array.from(canvas.tokens?.controlled ?? []);
  const typeOpts = HEX_TYPES.map((h) => '<option value="' + h.value + '"' +
    ((hexNow ? Number(g.type) === h.value : h.value === 4) ? " selected" : "") + ">" + h.label + "</option>").join("");
  const content = '<form style="font-size:13px">' +
    "<p>One hex is one zone. The ruler then counts zones, and a token's hex is its zone.</p>" +
    '<label>Hexes <select name="type">' + typeOpts + "</select></label><br>" +
    '<label>Hex size <input type="number" name="size" min="50" max="2000" style="width:70px" value="' +
    (hexNow ? g.size : 200) + '"> px</label> ' +
    '<span style="font-size:11px;opacity:.8">match the hexes printed on the map, if it has any</span><br>' +
    '<label>Unit <input type="text" name="units" style="width:80px" value="' + esc(hexNow && g.units ? g.units : "zone") + '"></label> ' +
    '<span style="font-size:11px;opacity:.8">grid distance is set to 1</span>' +
    '<hr><label><input type="checkbox" name="tokens" checked> Shrink this scene\'s ' + (scene.tokens?.size ?? 0) +
    " token(s) to " + DEFAULT_TOKEN_SCALE + " so several share a hex (hold Shift while dragging to place them off-centre)</label><br>" +
    '<label><input type="checkbox" name="snap"' + (regions.length ? " checked" : " disabled") + "> Snap this scene's " +
    regions.length + " Region(s) to whole hexes</label>" +
    (snapped.length ? '<br><label><input type="checkbox" name="restore"> Undo the snap on ' + snapped.length +
      " Region(s): put back the shapes as drawn</label>" : "") +
    (selected.length ? '<hr><label><input type="checkbox" name="fromTokens"> New zone from the hexes under the ' +
      selected.length + ' selected token(s), named <input type="text" name="zoneName" style="width:140px" value="New zone"></label>' : "") +
    "</form>";
  const data = await ask("TBE: Hex Zones — " + (scene.name || "scene"), content, "Apply");
  if (!data) return null;
  const said = [];

  let changes;
  try { changes = gridChanges({ type: data.type, size: data.size, units: data.units }); }
  catch (err) { return "Nothing changed: " + err.message + "."; }
  const differs = Object.entries(changes).some(([k, v]) => foundry.utils.getProperty(scene, k) !== v);
  if (differs) { await scene.update(changes); said.push("grid set to hex zones of " + changes["grid.size"] + " px"); }

  if (data.tokens === "on") {
    const ups = tokenResizes(Array.from(scene.tokens ?? []));
    if (ups.length) { await scene.updateEmbeddedDocuments("Token", ups); said.push(ups.length + " token(s) resized"); }
  }

  if (data.restore === "on") {
    let n = 0;
    for (const r of regions) { const u = planRestore(r); if (u) { await r.update(u); n++; } }
    said.push(n + " Region(s) put back as drawn");
  } else if (data.snap === "on" || data.fromTokens === "on") {
    const grid = await gridFor(scene);
    if (!grid) {
      said.push("the canvas had not redrawn the new grid yet, so no Region was snapped: run Hex Zones again");
    } else {
      if (data.snap === "on") {
        const skipped = [];
        let n = 0;
        for (const r of regions) {
          const plan = planSnap(r, grid, (p) => insideShapes(plainShapes(r), p));
          if (plan.update) { await r.update(plan.update); n++; } else skipped.push((r.name || "a Region") + " (" + plan.reason + ")");
        }
        said.push(n + " Region(s) snapped to hexes" + (skipped.length ? "; left as drawn: " + skipped.join(", ") : ""));
      }
      if (data.fromTokens === "on" && selected.length) {
        const hexes = hexesUnder(grid, selected.map((t) => t.center ?? { x: t.x, y: t.y }));
        const [made] = await scene.createEmbeddedDocuments("Region", [{
          name: String(data.zoneName || "New zone").slice(0, 60), shapes: hexShapes(grid, hexes) }]);
        if (made) said.push('zone "' + made.name + '" made from ' + hexes.length + " hex(es)");
      }
    }
  }
  return said.length ? "TBE Hex Zones: " + said.join("; ") + "." : "TBE Hex Zones: nothing needed changing.";
}
