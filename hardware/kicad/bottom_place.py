"""Fit iteration: USB-C (U3) and the bay header (H1) on the bottom side.
Flipped top/bottom about their own centres, so H1's pins keep their x positions over the bay
pins (pin 1 stays at the same end) and the slot under it stays. Copper is left as it was:
the tracks to H1 (now B.Cu pads) and U3 (mirrored, D+/D- and CC1/CC2 swap places) need
re-routing once the fit is confirmed."""
import pcbnew, sys
B = sys.argv[1]
b = pcbnew.LoadBoard(B)
for r in ('U3', 'H1'):
    f = b.FindFootprintByReference(r)
    if f.IsFlipped(): continue
    f.Flip(f.GetPosition(), pcbnew.FLIP_DIRECTION_TOP_BOTTOM)
pcbnew.SaveBoard(B, b)
