# Type III seesaw at NLO in QCD

This repository contains the [FeynRules](https://github.com/FeynRules/FeynRules)
implementation of the effective Type III seesaw model described in
[Ajjath et al., Phys. Rev. D 107 (2023) 075011](https://doi.org/10.1103/PhysRevD.107.075011).
It retains one fermion triplet with zero hypercharge. The charged Dirac lepton
and neutral Majorana lepton share the mass parameter `MSigma`.

## Load the model

In a fresh Mathematica kernel, set the two paths below to your FeynRules
installation and this repository. Load the reduced Standard Model first.
The second file defines the full lepton sector.

```mathematica
$FeynRulesPath = "/path/to/FeynRules";
FR$Parallel = False;
Get[FileNameJoin[{$FeynRulesPath, "FeynRules.m"}]];

SetDirectory["/path/to/NLO_TypeIII"];
LoadModel["sm_reduced.fr", "type_iii.fr"];
LoadRestriction["DiagonalCKM.rst", "Massless_5f.rst"];
```

[`type_iii.fr`](type_iii.fr) defines the Lagrangian `LTypeIII` as a list of
five terms. To inspect the Yukawa vertices alone, run
`FeynmanRules[LYukawa, FlavorExpand -> True]`.

The optional [CKM](DiagonalCKM.rst) and [five-flavour](Massless_5f.rst)
restrictions set the CKM matrix to the identity and neglect the masses and
Yukawa couplings of the five light quarks, the electron and the muon.
They retain the top and tau masses and leave the neutrino sector unchanged.

## Parameters and particle names

| Quantity | FeynRules symbol | Les Houches input |
| --- | --- | --- |
| Common triplet mass in GeV | `MSigma` | `MASS 9000017` |
| Electron, muon and tau triplet Yukawas | `ySigma[1]`, `ySigma[2]`, `ySigma[3]` | `YSIGMA 1`, `2`, `3` |
| Charged and neutral widths in GeV | `WSigM`, `WSig0` | `DECAY 9000017`, `DECAY 9000018` |
| Lightest neutrino mass in GeV | `Mv1` | `MASS 12` |
| Neutrino mass-squared differences in GeV² | `dmsq21`, `dmsq31` | `MNU 2`, `3` |
| Mixing angles and CP phases in radians | `th12`, `th23`, `th13`, `delCP`, `phiM1`, `phiM2` | `PMNS 1` through `6` |

The triplet Yukawas are real. The mixing matrices use a small-mixing expansion
in $v y_\Sigma/M_\Sigma$. See [Section II.2 of the paper](https://arxiv.org/pdf/2301.03640#page=3)
for the conventions and the light-neutrino inputs.

## Five-flavour UFO

The repository currently contains the corrected model sources. The
regenerated NLO UFO is pending. The original November 2022 export predates
the Yukawa correction described below.

With the regenerated directory `TypeIII_NLO_5fns_UFO/` installed under
`MG5_aMC/models/`, the following MadGraph5_aMC@NLO commands generate
charged-triplet pair production at NLO in QCD.

```text
import model TypeIII_NLO_5fns_UFO
define p = g u c d s b u~ c~ d~ s~ b~
generate p p > sig+ sig- [QCD]
output pp_SigmaPair_NLO
```

The neutral state is `Sig0` (PDG 9000018). The five-flavour scheme requires
a compatible PDF set. A tree-level FeynRules export alone lacks the UV and
rational counterterms needed for the NLO calculation.

## Leptonic Yukawa correction

Relative to the [original FeynRules sources](https://cp3.irmp.ucl.ac.be/projects/feynrules/wiki/NLOModels),
this revision reverses the signs of both lepton terms in `LYukawa`. It keeps
the mass term, mixing matrices and gauge currents fixed. The correction also
applies to the Goldstone interactions.

With only $y_{\Sigma 2}$ nonzero, the leading Feynman rules for
$h\overline{\Sigma^-}\mu$ and $Z\overline{\Sigma^-}\mu$ are

$$
-i y_{\Sigma 2} P_L, \qquad
+i \frac{g}{2c_W} \frac{v y_{\Sigma 2}}{M_\Sigma} \gamma^\mu P_L.
$$

This relative sign cancels the leading energy growth in
$Z_L Z_L \to \Sigma^-\mu^+$ and $W_L^+ W_L^- \to \Sigma^-\mu^+$.
Changing the sign of
`YSIGMA 2` reverses both vertices and leaves their relative sign unchanged.

Run the [vertex check](validation/check_ufo.py) from the repository root with
Python 3.8 or later. It uses only the standard library.

```sh
python3 validation/check_ufo.py /path/to/TypeIII_NLO_5fns_UFO
```

With no argument the script looks for `TypeIII_NLO_5fns_UFO/` in this
repository. It checks the Higgs and Z vertices for both charge assignments,
the tau Yukawa, the Higgs couplings to WW and ZZ, and the neutral Goldstone
vertices when present. It uses a small muon mixing to isolate the leading
terms. The check covers tree-level coefficients and Lorentz structures.
It does not test the NLO counterterms or the full scattering amplitudes.

## Citation

If you use this implementation, please cite A. H. Ajjath, B. Fuks,
H.-S. Shao and Y. Simon, *Precision predictions for exotic lepton production
at the Large Hadron Collider*, [Phys. Rev. D **107**, 075011 (2023)](https://doi.org/10.1103/PhysRevD.107.075011),
[arXiv:2301.03640](https://arxiv.org/abs/2301.03640).

B. Fuks implemented the triplet model. The [reduced Standard Model](sm_reduced.fr)
is by N. Christensen, C. Duhr and B. Fuks. The restriction files follow the
[BFuks/DMSimpt](https://github.com/BFuks/DMSimpt) conventions.
