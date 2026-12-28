# Hole-and-pin fit test. Fill in these notes after printing.
# Filament:          
# Preset:            
# Nozzle:            
# Layer height:      
# Orientation:       plate flat (holes vertical), pin upright or flat (note which)
# Calibration date:  
from build123d import *
from ocp_vscode import show

PLATE_L = 60
PLATE_W = 30
PLATE_T = 6
HOLE_DIAMETERS = [5.00, 5.15, 5.30, 5.45, 5.60]
PIN_D = 5.0
PIN_L = 20
FIT_CLEARANCE = None  # to be filled in after the print
LABEL_DEPTH = 0.4  # engraved text depth
TOL = 0.01

pitch = PLATE_L / len(HOLE_DIAMETERS)
xs = [-PLATE_L / 2 + pitch * (i + 0.5) for i in range(len(HOLE_DIAMETERS))]

with BuildPart() as plate_bp:
    Box(PLATE_L, PLATE_W, PLATE_T)
    # Through-holes along the long (X) axis, cut along Z.
    for x, d in zip(xs, HOLE_DIAMETERS):
        with Locations((x, 0, 0)):
            Hole(radius=d / 2)
    # Engrave each diameter on the top face, beside its hole.
    for x, d in zip(xs, HOLE_DIAMETERS):
        with BuildSketch(Plane.XY.offset(PLATE_T / 2)):
            with Locations((x, -PLATE_W / 4 - 2)):
                Text(f"{d:.2f}", font_size=3.5)
        extrude(amount=-LABEL_DEPTH, mode=Mode.SUBTRACT)
plate = plate_bp.part

with BuildPart() as pin_bp:
    Cylinder(PIN_D / 2, PIN_L)
pin = pin_bp.part

parts = {"plate": (plate, (PLATE_L, PLATE_W, PLATE_T)),
         "pin": (pin, (PIN_D, PIN_D, PIN_L))}

for name, (part, expected) in parts.items():
    bb = part.bounding_box()
    size = (bb.size.X, bb.size.Y, bb.size.Z)
    print(f"{name}: bbox {size[0]:.3f} x {size[1]:.3f} x {size[2]:.3f} mm, "
          f"volume {part.volume:.3f} mm^3")
    for got, want, axis in zip(size, expected, "XYZ"):
        assert abs(got - want) <= TOL, f"{name} {axis}: {got:.3f} != {want}"

show(plate, pin)

for name, (part, _) in parts.items():
    mesher = Mesher()
    mesher.add_shape(part)
    mesher.write(f"{name}.3mf")
    export_step(part, f"{name}.step")
