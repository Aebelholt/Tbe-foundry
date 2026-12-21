/* TBE: Fill the Scene — the table fills the zones in (v0.59.0).
 *
 * GM: posts a card asking what is in the scene's zones. Anyone clicks "Add a
 * feature" on it, or runs this macro, and suggests a line for a zone, with a
 * hazard if they like. The GM approves (editing the hazard) or sets it aside;
 * "It is always the GM who decides what hazard, if any, is applied to a zone"
 * (p.151). Approved hazards land on the same Region flag TBE: Zone Hazards
 * sets and TBE: Attack reads. Original table procedure, not a book rule.
 * The logic lives in the system (module/helpers/fill-scene.mjs).
 */
const F = game.thebrokenempires?.fillScene;
if (!F?.open) {
  ui.notifications?.warn("TBE: Fill the Scene needs The Broken Empires system v0.59.0 or later.");
} else {
  await F.open();
}
