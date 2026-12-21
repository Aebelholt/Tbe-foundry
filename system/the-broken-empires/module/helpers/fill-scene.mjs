/* Fill the scene, v0.59.0. A table procedure, original to this system: the
 * book supplies the Zone Hazards (Ch.10 pp.151-152) and says who decides
 * them, but not a way for players to suggest what is in a zone.
 *
 *   - The GM posts a prompt card: "what is in these zones?"
 *   - Anyone clicks "Add a feature" (or runs TBE: Fill the Scene) and
 *     proposes a line of description for a zone, optionally suggesting one of
 *     the book's hazards. The proposal is its own public card.
 *   - The GM approves (editing the hazard if they like) or sets it aside.
 *     "It is always the GM who decides what hazard, if any, is applied to a
 *     zone" (p.151), so only the GM's click writes anything.
 *   - Approval adds the line to the Region's features and, if a hazard was
 *     kept, merges it into the Region's hazards: the same flag TBE: Zone
 *     Hazards sets and TBE: Attack reads (rules/zones.mjs owns its meaning).
 *
 * Approve and Set aside are one decision, guarded by the shared-card claim
 * (rules/card-claim.mjs): two GMs clicking at once, or Approve and Set aside
 * together, still decide once. Nothing is claimed until the GM has confirmed
 * the dialog, so cancelling leaves the card open.
 *
 * The pure parts take what they touch; the glue at the bottom is Foundry's.
 */
import { HAZARDS, SCOPE } from "../rules/zones.mjs";

export const FLAG = "fillScene";       // on a card: {kind, sceneId, regionId, ...}
export const FEATURES = "features";    // on a Region: [{text, by, hazard?, damage?}]
export const ACTION = "fill-scene-decide";
export const MAX_TEXT = 200;

export const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
const box = (inner) => '<div class="tbe-fill" style="font-size:13px">' + inner + "</div>";
const hazardLabel = (k, dmg) => (HAZARDS[k] ? HAZARDS[k].label + (k === "damaging" && dmg ? " " + dmg : "") : "");

/** Clean a proposal from a form; returns {ok, proposal} or {ok:false, why}. */
export function readProposal(form, regions) {
  const text = String(form?.text ?? "").trim().replace(/\s+/g, " ").slice(0, MAX_TEXT);
  if (!text) return { ok: false, why: "Write what is there first; nothing was posted." };
  const region = (regions ?? []).find((r) => r.id === form?.regionId);
  if (!region) return { ok: false, why: "Pick a zone; nothing was posted." };
  const hazard = HAZARDS[form?.hazard] ? form.hazard : "";
  return { ok: true, proposal: { kind: "proposal", regionId: region.id, zone: region.name || "a zone", text, hazard } };
}

/**
 * What approving writes to the Region. Hazards MERGE: an approved feature
 * adds to what the zone already carries and never clears a hazard the GM set
 * in TBE: Zone Hazards. Damaging keeps the larger of the two amounts.
 */
export function planApproval(region, { text, hazard, damage, by }) {
  const raw = region?.flags?.[SCOPE] ?? {};
  const hazards = { ...(raw.hazards ?? {}) };
  const feature = { text: String(text), by: String(by ?? "") };
  if (HAZARDS[hazard]) {
    feature.hazard = hazard;
    if (hazard === "damaging") {
      const n = Math.round(Number(damage));
      if (!(n > 0)) return { ok: false, why: "A Damaging zone needs its damage (p.152 suggests 1-30)." };
      hazards.damaging = Math.max(n, typeof hazards.damaging === "number" ? hazards.damaging : 0);
      feature.damage = n;
    } else hazards[hazard] = true;
  }
  const features = [...(Array.isArray(raw[FEATURES]) ? raw[FEATURES] : []), feature];
  const update = { ["flags." + SCOPE + "." + FEATURES]: features };
  if (feature.hazard) update["flags." + SCOPE + ".hazards"] = hazards;
  return { ok: true, update, feature };
}

/** The features a Region carries, for display. */
export const featuresOf = (region) => {
  const f = region?.flags?.[SCOPE]?.[FEATURES];
  return Array.isArray(f) ? f : [];
};

const zoneLine = (r) => {
  const f = featuresOf(r);
  return "<li><b>" + esc(r.name || "a zone") + "</b>" +
    (f.length ? ": " + f.map((x) => esc(x.text) + (x.hazard ? " <i>(" + hazardLabel(x.hazard, x.damage) + ")</i>" : "")).join("; ") : "") + "</li>";
};

export function promptHtml(sceneName, regions, ask) {
  return box("<h3>Fill the scene: " + esc(sceneName) + "</h3>" +
    "<p>" + esc(ask || "What is in these zones? Smoke, cover, a sagging floor, a crowd: add one thing you can see.") + "</p>" +
    "<ul>" + regions.map(zoneLine).join("") + "</ul>" +
    '<p><button type="button" data-tbe-fill="propose"><i class="fas fa-plus"></i> Add a feature</button></p>' +
    '<p style="font-size:11px;opacity:.8">The GM decides what hazard, if any, a zone carries (p.151).</p>');
}

export function proposalHtml(p, who) {
  return box("<p><b>" + esc(who) + "</b> adds to <b>" + esc(p.zone) + "</b>:</p>" +
    "<blockquote>" + esc(p.text) + "</blockquote>" +
    (p.hazard ? "<p>Suggests: <b>" + hazardLabel(p.hazard) + "</b> <span style='font-size:11px;opacity:.8'>" +
      esc(HAZARDS[p.hazard].quote) + " (p." + HAZARDS[p.hazard].page + ")</span></p>" : "<p>Description only, no hazard.</p>") +
    '<div data-tbe-gm-only style="display:flex;gap:4px">' +
    '<button type="button" data-tbe-fill="approve"><i class="fas fa-check"></i> Approve</button>' +
    '<button type="button" data-tbe-fill="reject"><i class="fas fa-times"></i> Set aside</button></div>');
}

export function decidedHtml(p, who, { approved, feature, gm }) {
  return box("<p><b>" + esc(who) + "</b> added to <b>" + esc(p.zone) + "</b>:</p>" +
    "<blockquote>" + esc(feature?.text ?? p.text) + "</blockquote>" +
    (approved
      ? "<p><i class='fas fa-check'></i> In the scene" + (feature?.hazard ? ", as <b>" + hazardLabel(feature.hazard, feature.damage) + "</b>" : "") +
        " (" + esc(gm) + ").</p>"
      : "<p><i class='fas fa-times'></i> Set aside (" + esc(gm) + ").</p>"));
}

function hazardOptions(selected) {
  return '<option value="">No hazard, description only</option>' + Object.entries(HAZARDS).map(([k, h]) =>
    '<option value="' + k + '"' + (k === selected ? " selected" : "") + ' title="' + esc(h.quote) + '">' + h.label + "</option>").join("");
}

export function proposeForm(regions, preselect) {
  return '<form style="font-size:13px">' +
    '<label>Zone <select name="regionId" style="width:100%">' + regions.map((r) =>
      '<option value="' + esc(r.id) + '"' + (r.id === preselect ? " selected" : "") + ">" + esc(r.name || "a zone") + "</option>").join("") + "</select></label>" +
    '<label>What is there <input type="text" name="text" maxlength="' + MAX_TEXT + '" style="width:100%" placeholder="Smoke rolls off the burning cart"></label>' +
    '<label>Suggest a hazard <select name="hazard" style="width:100%">' + hazardOptions("") + "</select></label>" +
    '<p style="font-size:11px;opacity:.8">Everyone sees your suggestion. The GM decides whether it becomes a hazard (p.151).</p></form>';
}

export function approveForm(p) {
  return '<form style="font-size:13px"><p><b>' + esc(p.zone) + "</b></p>" +
    '<label>Feature <input type="text" name="text" maxlength="' + MAX_TEXT + '" style="width:100%" value="' + esc(p.text) + '"></label>' +
    '<label>Hazard <select name="hazard" style="width:100%">' + hazardOptions(p.hazard) + "</select></label>" +
    '<label>Damage, if Damaging <input type="number" name="damage" min="1" max="99" style="width:60px"></label> ' +
    '<span style="font-size:11px;opacity:.8">typically 1-30, Hazard Lethality Guidance Table p.152</span></form>';
}

/** The Region whose area holds a point, so a player's own zone is preselected. */
export function zoneAt(regions, point, inside) {
  if (!point) return null;
  return (regions ?? []).find((r) => inside(r, point)) ?? null;
}

/* ---- Foundry glue -------------------------------------------------------- */

async function ask(title, content, okLabel) {
  const DV2 = foundry.applications?.api?.DialogV2;
  if (DV2) return DV2.prompt({ window: { title }, content, rejectClose: false,
    ok: { label: okLabel, callback: (ev, btn) => Object.fromEntries(new FormData(btn.form)) } });
  return new Promise((resolve) => new Dialog({ title, content, close: () => resolve(null),
    buttons: { ok: { label: okLabel, callback: (html) => resolve(Object.fromEntries(new FormData((html[0] ?? html).querySelector("form")))) } },
    default: "ok" }).render(true));
}
const say = (m, level = "info") => ui.notifications?.[level]?.(m);
const sceneOf = (id) => (id ? game.scenes?.get(id) : null) ?? canvas?.scene ?? null;
const regionsOf = (scene) => Array.from(scene?.regions ?? []);

/** GM: post the prompt card. Players: propose straight away. */
export async function open({ insideRegion } = {}) {
  const scene = canvas?.scene;
  if (!scene) return say("Open a scene first.", "warn");
  const regions = regionsOf(scene);
  if (!regions.length) return say("This scene has no zones yet. The GM draws each zone as a Region (TBE: Hex Zones can make them from hexes).", "warn");
  if (!game.user?.isGM) return propose({ sceneId: scene.id, insideRegion });
  const content = '<form style="font-size:13px"><p>Post a card asking the table what is in this scene\'s zones.</p>' +
    regions.map((r, i) => '<label style="display:block"><input type="checkbox" name="z' + i + '" checked> ' + esc(r.name || "a zone") + "</label>").join("") +
    '<label>Question <input type="text" name="ask" style="width:100%" placeholder="What is in these zones?"></label></form>';
  const data = await ask("TBE: Fill the Scene", content, "Post");
  if (!data) return;
  const chosen = regions.filter((r, i) => data["z" + i] === "on");
  if (!chosen.length) return say("No zone was ticked; nothing was posted.", "warn");
  await ChatMessage.create({ content: promptHtml(scene.name, chosen, data.ask), speaker: ChatMessage.getSpeaker({ alias: "GM" }),
    flags: { [SCOPE]: { [FLAG]: { kind: "prompt", sceneId: scene.id, regionIds: chosen.map((r) => r.id) } } } });
}

/** Anyone: propose a feature for one zone, posted as its own card. */
export async function propose({ sceneId, regionIds, insideRegion } = {}) {
  const scene = sceneOf(sceneId);
  const regions = regionsOf(scene).filter((r) => !regionIds || regionIds.includes(r.id));
  if (!regions.length) return say("Those zones are no longer on the scene.", "warn");
  const mine = canvas?.tokens?.controlled?.[0] ?? game.user?.character?.getActiveTokens?.()?.[0] ?? null;
  const here = mine && insideRegion ? zoneAt(regions, mine.center ?? null, insideRegion) : null;
  const data = await ask("Add a feature", proposeForm(regions, here?.id), "Suggest");
  if (!data) return;
  const r = readProposal(data, regions);
  if (!r.ok) return say(r.why, "warn");
  r.proposal.sceneId = scene.id;
  await ChatMessage.create({ content: proposalHtml(r.proposal, game.user.name), speaker: ChatMessage.getSpeaker(),
    flags: { [SCOPE]: { [FLAG]: { ...r.proposal, by: game.user.id } } } });
}

/** GM: approve or set aside a proposal card. Guarded so it happens once. */
export async function decide(message, approve, { claim }) {
  if (!game.user?.isGM) return say("Only the GM decides what a zone carries (p.151). Nothing was changed.", "warn");
  const p = message?.flags?.[SCOPE]?.[FLAG];
  if (p?.kind !== "proposal") return;
  if (p.decided) return say("That suggestion was already decided (" + p.decided + ").", "info");
  const scene = sceneOf(p.sceneId);
  const region = scene?.regions?.get?.(p.regionId) ?? regionsOf(scene).find((r) => r.id === p.regionId);
  const who = game.users?.get(p.by)?.name ?? "A player";
  let plan = null;
  if (approve) {
    if (!region) return say("That zone is no longer on the scene. Nothing was changed.", "warn");
    const data = await ask("Approve: " + (p.zone || "zone"), approveForm(p), "Approve");
    if (!data) return;
    plan = planApproval(region, { text: String(data.text || p.text).trim() || p.text, hazard: data.hazard, damage: data.damage, by: p.by });
    if (!plan.ok) return say(plan.why + " Nothing was changed.", "warn");
  }
  const c = await claim(message.id, ACTION);
  if (!c.ok) return say(c.notice, "warn");
  if (plan) await region.update(plan.update);
  await message.update({ content: decidedHtml(p, who, { approved: !!plan, feature: plan?.feature, gm: game.user.name }),
    ["flags." + SCOPE + "." + FLAG + ".decided"]: plan ? "approved" : "set aside" });
}

/** One delegated listener for every card, chat log and pop-outs alike, plus
 *  hiding the GM's buttons from players. Installed once at ready. */
export function install({ claim, insideRegion, root = globalThis.document }) {
  root?.addEventListener?.("click", async (ev) => {
    const btn = ev.target?.closest?.("[data-tbe-fill]");
    if (!btn) return;
    ev.preventDefault();
    const id = btn.closest("[data-message-id]")?.dataset?.messageId;
    const message = id ? game.messages?.get(id) : null;
    const f = message?.flags?.[SCOPE]?.[FLAG];
    if (!f) return;
    btn.disabled = true;
    try {
      const what = btn.dataset.tbeFill;
      if (what === "propose") await propose({ sceneId: f.sceneId, regionIds: f.regionIds, insideRegion });
      else if (what === "approve" || what === "reject") await decide(message, what === "approve", { claim });
    } catch (err) {
      console.error("TBE | Fill the scene", err);
      say("That did not work: " + (err?.message ?? err), "error");
    } finally { btn.disabled = false; }
  });
  const hide = (msg, html) => {
    if (game.user?.isGM) return;
    const el = html?.[0] ?? html;
    el?.querySelectorAll?.("[data-tbe-gm-only]")?.forEach((n) => n.remove());
  };
  /* V13+ passes an HTMLElement to renderChatMessageHTML; V12 a jQuery object
     to renderChatMessage. Removing twice is harmless. */
  Hooks.on("renderChatMessageHTML", hide);
  Hooks.on("renderChatMessage", hide);
}
