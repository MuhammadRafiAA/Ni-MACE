# Dataset Statistics

**Status:** statistics calculated from EXTXYZ files only

| Split | N | Energy/atom mean | Energy/atom std | Force component RMS | Mean |F| | Mean Fmax | Max Fmax |
|---|---:|---:|---:|---:|---:|---:|---:|
| main | 96 | -5.097823 | 0.372290 | 0.461830 | 0.348028 | 0.309663 | 4.918299 |
| train | 53 | -5.002121 | 0.414825 | 0.552295 | 0.450865 | 0.375122 | 4.918299 |
| valid | 7 | -5.713974 | 0.105959 | 0.000000 | 0.000000 | 0.000000 | 0.000001 |
| test | 36 | -5.118910 | 0.162261 | 0.336635 | 0.241345 | 0.273504 | 3.030190 |

## Distribution findings

**CALCULATED:** Train contains 14 near-zero-force configurations; validation contains 6 of 7; test contains 0.
**CALCULATED:** Validation force distribution is degenerate near zero compared with slab test forces.
**INTERPRETATION:** The train and test Fmax ranges are broad, while validation cannot select a model for slab force accuracy.

## Outliers

### train
- mp-1094136-0-13: Fmax=4.918299 eV/Å, E/atom=-4.407405 eV
- mp-1094136-0-14: Fmax=2.512771 eV/Å, E/atom=-4.696103 eV
- mp-1094136-0-12: Fmax=1.883013 eV/Å, E/atom=-4.766250 eV
- mp-1094136-0-15: Fmax=1.256759 eV/Å, E/atom=-4.821371 eV
- mp-1094136-0-11: Fmax=1.088885 eV/Å, E/atom=-4.735589 eV
### valid
- mp-906274-0-0: Fmax=0.000001 eV/Å, E/atom=-5.725136 eV
- mp-1056594-0-0: Fmax=0.000000 eV/Å, E/atom=-5.777508 eV
- mp-1056486-0-2: Fmax=0.000000 eV/Å, E/atom=-5.781074 eV
- mp-1056486-0-0: Fmax=0.000000 eV/Å, E/atom=-5.780438 eV
- mp-1056486-1-1: Fmax=0.000000 eV/Å, E/atom=-5.685111 eV
### test
- mp-1097879-1-0: Fmax=3.030190 eV/Å, E/atom=-4.632925 eV
- mp-1097879-1-1: Fmax=1.320615 eV/Å, E/atom=-4.321367 eV
- mp-1014111-1-1: Fmax=0.927520 eV/Å, E/atom=-5.008655 eV
- mp-1014111-1-2: Fmax=0.532096 eV/Å, E/atom=-5.109626 eV
- mp-1014111-1-7: Fmax=0.491196 eV/Å, E/atom=-5.159763 eV
