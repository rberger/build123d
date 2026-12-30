# Box with sliding lid, fit from fit_test.py (fit test 2026-12-29)
# Filament: Bambu PLA Matte Charcoal | Preset: Matte | Nozzle 0.4 | Layer 0.20
# Orientation: box open side up, lid flat on the bed
# Valid for these settings only. Re-test after changing filament, nozzle, or orientation.
# Note: importing fit_test runs that script (show and exports) as a side effect.
from build123d import *
from ocp_vscode import show
from fit_test import FIT_CLEARANCE_FREE
BOX_L = 60
BOX_W = 40
BOX_H = 25
WALL = 2.4
LID_T = 3
SLOT_DEPTH = 1.5  # mm, groove depth into each long wall
SLOT_W = BOX_W - 2 * WALL + 2 * SLOT_DEPTH  # across Y, measured wall groove to groove
LID_W = SLOT_W - FIT_CLEARANCE_FREE
LID_L = BOX_L - WALL  # stops against the far short wall
with BuildPart() as box_bp:
    Box(BOX_L, BOX_W, BOX_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # Cavity, open top.
    with Locations((0, 0, WALL)):
        Box(BOX_L - 2 * WALL, BOX_W - 2 * WALL, BOX_H, align=(Align.CENTER, Align.CENTER, Align.MIN),
            mode=Mode.SUBTRACT)
    # Slot below the rim, running out through the open short end at -X.
    with Locations((-WALL / 2 , 0, BOX_H - LID_T - 0.0)):
        Box(BOX_L - WALL, SLOT_W, LID_T, align=(Align.CENTER, Align.CENTER, Align.MIN),
            mode=Mode.SUBTRACT)
box = box_bp.part
with BuildPart() as lid_bp:
    Box(LID_L, LID_W, LID_T)
lid = lid_bp.part
for name, part in (("box", box), ("lid", lid)):
    bb = part.bounding_box()
    print(f"{name}: bbox {bb.size.X:.3f} x {bb.size.Y:.3f} x {bb.size.Z:.3f} mm, "
          f"volume {part.volume:.3f} mm^3")
gap = SLOT_W - lid.bounding_box().size.Y
assert abs(gap - 0.30) <= 0.01, f"lid clearance {gap:.3f} != 0.30"
show(box, lid)
for name, part in (("box", box), ("lid", lid)):
    mesher = Mesher()
    mesher.add_shape(part)
    mesher.write(f"{name}.3mf")
    export_step(part, f"{name}.step")
