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
HARDNESS = {"gpg-US-as-CaCO3": D("64.79891") / D("3.785411784"), "mg/L-as-CaCO3": D(1)}
# Amount per meq/L on each of the three reporting scales.
ALKALINITY = {
    "meq/L-alkalinity": D(1),
    "mg/L-alkalinity-as-CaCO3": D("50.043"),
    "mg/L-HCO3-equivalent": D("61.016"),
}
def number(value):
    try:n=D(str(value))
    except InvalidOperation as e:raise ValueError("Supply a finite nonnegative number") from e
    if not n.is_finite() or n<0:raise ValueError("Supply a finite nonnegative number")
    return n

def convert(value, from_unit, to_unit, *, from_basis=None, to_basis=None, density_kg_l=None):
    """Convert a concentration. ppm(w/w) requires sample density in kg/L."""
    if from_unit in ALKALINITY or to_unit in ALKALINITY:
        if from_unit not in ALKALINITY or to_unit not in ALKALINITY:
            raise ValueError("Use alkalinity reporting units at both ends; hardness is a separate measurement")
        if from_basis is not None or to_basis is not None or density_kg_l is not None:
            raise ValueError("Alkalinity reporting units already specify the basis and volume")
        return number(value) * ALKALINITY[to_unit] / ALKALINITY[from_unit]
    if from_unit in HARDNESS or to_unit in HARDNESS:
        if from_unit not in HARDNESS or to_unit not in HARDNESS or from_basis or to_basis:
            raise ValueError("Hardness requires CaCO3-equivalent units at both ends")
        return number(value) * HARDNESS[from_unit] / HARDNESS[to_unit]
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
