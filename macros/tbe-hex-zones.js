/* TBE: Hex Zones — one hex is one zone (v0.59.0). GM only.
 *
 * Sets this scene's grid to hexes with a distance of 1 and the unit "zone",
 * so the ruler counts zones. Optionally shrinks the scene's tokens so several
 * share a hex, snaps the scene's Regions to whole hexes (every hex whose
 * centre is inside; the drawing is kept and can be put back), and makes a new
 * zone from the hexes under the selected tokens. Scene set-up only: nothing
 * here changes a roll. The logic lives in module/helpers/hex-zones.mjs.
 */
const H = game.thebrokenempires?.hexZones;
if (!H?.open) {
  ui.notifications?.warn("TBE: Hex Zones needs The Broken Empires system v0.59.0 or later.");
} else {
  const said = await H.open();
  if (said) ui.notifications?.info(said);
}
