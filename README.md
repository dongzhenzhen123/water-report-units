# Water report units

Convert mass concentrations between µg/L, mg/L, g/L and mass-fraction ppm. Convert nitrate as nitrogen to nitrate, nitrite as nitrogen to nitrite, and orthophosphate as phosphorus to orthophosphate. Works offline with Python 3.8+.

```sh
python water_units.py 14.007 mg/L mg/L --from-basis NO3-N --to-basis NO3
python water_units.py 2 'ppm(w/w)' mg/L --density-kg-l 1.025
python test_units.py
```

The first example gives 62.004 mg/L nitrate at the precision of the inputs. For nitrate, multiply the concentration as N by (14.007 + 3 × 15.999) / 14.007. Reverse the ratio to recover the concentration as N. Nitrite contains two oxygen atoms. Orthophosphate contains one phosphorus atom and four oxygen atoms. Fixed conventional atomic weights make the test vectors reproducible. [CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm)

Mass-fraction ppm means mg/kg. Multiply mg/kg by measured density in kg/L to get mg/L. Use the lab report's reporting basis and round only when presenting a result. Detection-limit strings such as `<0.1` require separate treatment. Total nitrogen, total phosphorus and health-limit interpretations fall outside the supported analytes.

For hardness already reported as calcium carbonate equivalents, run `python water_units.py 10 gpg-US-as-CaCO3 mg/L-as-CaCO3`. Ten grains per US gallon gives about 171.18 mg/L as CaCO3. The conversion uses 64.79891 mg per grain and 3.785411784 L per US liquid gallon. [Interactive hardness calculator](https://waterhabitsguide.com/resources/practical-guides/us-grains-per-gallon-water-hardness-calculator.html)

Read an annotated water report example in [Water Habits Guide](https://waterhabitsguide.com/resources/practical-guides/nitrate-as-nitrogen-conversion.html). Use the [interactive orthophosphate converter](https://waterhabitsguide.com/resources/practical-guides/orthophosphate-as-p-to-po4-calculator.html) to check the phosphorus example. The JSON vectors include reference calculations and rejected inputs. MIT licensed.
