"""Water-report units and chemical reporting bases. Uses decimal arithmetic."""
from decimal import Decimal, InvalidOperation

D = Decimal
MASS = {"N":D("14.007"), "O":D("15.999"), "P":D("30.974")}
BASES = {
    "NO3-N":("nitrate", D(1)), "NO3":("nitrate", (MASS["N"]+3*MASS["O"])/MASS["N"]),
    "NO2-N":("nitrite", D(1)), "NO2":("nitrite", (MASS["N"]+2*MASS["O"])/MASS["N"]),
    "PO4-P":("orthophosphate", D(1)), "PO4":("orthophosphate", (MASS["P"]+4*MASS["O"])/MASS["P"])
}
# Scales are milligrams per litre per unit.
SCALE = {"ug/L":D("0.001"), "µg/L":D("0.001"), "μg/L":D("0.001"), "mg/L":D(1), "g/L":D(1000)}
def number(value):
    try:n=D(str(value))
    except InvalidOperation as e:raise ValueError("Supply a finite nonnegative number") from e
    if not n.is_finite() or n<0:raise ValueError("Supply a finite nonnegative number")
    return n

def convert(value, from_unit, to_unit, *, from_basis=None, to_basis=None, density_kg_l=None):
    """Convert a concentration. ppm(w/w) requires sample density in kg/L."""
    scales=dict(SCALE)
    if "ppm(w/w)" in (from_unit,to_unit):
        if density_kg_l is None or number(density_kg_l)==0:raise ValueError("Positive density required for ppm(w/w)")
        scales["ppm(w/w)"]=number(density_kg_l)
    if from_unit not in scales or to_unit not in scales:raise ValueError("Unknown concentration unit")
    mass=number(value)*scales[from_unit]
    if from_basis is not None or to_basis is not None:
        if from_basis not in BASES or to_basis not in BASES:raise ValueError("Specify both supported reporting bases")
        species,src=BASES[from_basis]
        dest,dst=BASES[to_basis]
        if species!=dest:raise ValueError("Cannot change the measured chemical species")
        mass=mass*dst/src
    return mass/scales[to_unit]

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("value","from_unit","to_unit"):p.add_argument(name)
    p.add_argument("--from-basis",choices=BASES);p.add_argument("--to-basis",choices=BASES)
    p.add_argument("--density-kg-l")
    try:print(convert(**vars(p.parse_args())))
    except ValueError as e:p.error(str(e))
