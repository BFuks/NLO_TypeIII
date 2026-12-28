# Type III seesaw at NLO in QCD

This repository contains the [FeynRules](https://github.com/FeynRules/FeynRules)
implementation of the effective Type III seesaw model described in
[Ajjath et al., Phys. Rev. D 107 (2023) 075011](https://doi.org/10.1103/PhysRevD.107.075011).
It retains one fermion triplet with zero hypercharge. The charged Dirac lepton
and neutral Majorana lepton share the mass parameter `MSigma`.

## Load the model

In a fresh Mathematica kernel, adjust the two paths below and load the
reduced Standard Model before the Type III lepton sector.

```mathematica
$FeynRulesPath = "/path/to/FeynRules";
FR$Parallel = False;
Get[FileNameJoin[{$FeynRulesPath, "FeynRules.m"}]];

SetDirectory["/path/to/NLO_TypeIII"];
LoadModel["sm_reduced.fr", "type_iii.fr"];
LoadRestriction["DiagonalCKM.rst", "Massless_5f.rst"];
```

[`type_iii.fr`](type_iii.fr) defines the Lagrangian `LTypeIII` as a list of
five terms. The optional [CKM](DiagonalCKM.rst) and [five-flavour](Massless_5f.rst)
restrictions set the CKM matrix to the identity and neglect the masses and
SM Yukawa couplings of the five light quarks, the electron and the muon.
They retain the top and tau masses and leave the neutrino sector unchanged.

## Model parameters

| Quantity | FeynRules symbol | Les Houches input |
| --- | --- | --- |
| Common triplet mass in GeV | `MSigma` | `MASS 9000017` |
| Electron, muon and tau triplet Yukawas | `ySigma[1]`, `ySigma[2]`, `ySigma[3]` | `YSIGMA 1`, `2`, `3` |
| Charged and neutral widths in GeV | `WSigM`, `WSig0` | `DECAY 9000017`, `DECAY 9000018` |
| Lightest neutrino mass in GeV | `Mv1` | `MASS 12` |
| Neutrino mass-squared differences in GeV² | `dmsq21`, `dmsq31` | `MNU 2`, `3` |
| Mixing angles and CP phases in radians | `th12`, `th23`, `th13`, `delCP`, `phiM1`, `phiM2` | `PMNS 1` through `6` |

The triplet Yukawa couplings are real. The mixing matrices are expanded in
$v y_\Sigma/M_\Sigma$. See [Section II.2 of the paper](https://arxiv.org/pdf/2301.03640)
for the conventions and the light-neutrino inputs.

## Five-flavour UFO

Copy `TypeIII_NLO_5fns_UFO/` into `MG5_aMC/models/`. To generate a pair of
charged triplet leptons at NLO in QCD, run the following commands in
MadGraph5_aMC@NLO.

```text
import model TypeIII_NLO_5fns_UFO
define p = g u c d s b u~ c~ d~ s~ b~
generate p p > sig+ sig- [QCD]
output pp_SigmaPair_NLO
```

The neutral state is `Sig0` (PDG 9000018). Use a five-flavour NLO PDF set.
The NLO calculation requires a UFO with UV counterterms and $R_2$ vertices.

## Leptonic Yukawa correction

This version corrects the signs of both leptonic Yukawa interactions in the
[original implementation](https://cp3.irmp.ucl.ac.be/projects/feynrules/wiki/NLOModels),
including the corresponding Goldstone couplings. At leading order in the
heavy–light mixing, the Higgs and gauge contributions now cancel the terms
that grow with energy in $Z_L Z_L \to \Sigma^-\mu^+$ and $W_L^+ W_L^- \to \Sigma^-\mu^+$.

## Citation

If you use this implementation, please cite A. H. Ajjath, B. Fuks,
H.-S. Shao and Y. Simon, *Precision predictions for exotic lepton production
at the Large Hadron Collider*, [Phys. Rev. D **107**, 075011 (2023)](https://doi.org/10.1103/PhysRevD.107.075011),
[arXiv:2301.03640](https://arxiv.org/abs/2301.03640).

B. Fuks implemented the triplet model. The [reduced Standard Model](sm_reduced.fr)
is by N. Christensen, C. Duhr and B. Fuks. The restriction files follow the
[BFuks/DMSimpt](https://github.com/BFuks/DMSimpt) conventions.
