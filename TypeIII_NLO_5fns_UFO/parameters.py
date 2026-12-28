# This file was automatically created by FeynRules 2.3.49
# Mathematica version: 13.1.0 for Mac OS X ARM (64-bit) (June 16, 2022)
# Date: Mon 28 Dec 2026 13:12:19



from object_library import all_parameters, Parameter


from function_library import complexconjugate, re, im, csc, sec, acsc, asec, cot

# This is a default parameter object representing 0.
ZERO = Parameter(name = 'ZERO',
                 nature = 'internal',
                 type = 'real',
                 value = '0.0',
                 texname = '0')

# This is a default parameter object representing the renormalization scale (MU_R).
MU_R = Parameter(name = 'MU_R',
                 nature = 'external',
                 type = 'real',
                 value = 91.188,
                 texname = '\\text{\\mu_r}',
                 lhablock = 'LOOP',
                 lhacode = [1])

# User-defined parameters.
dmsq21 = Parameter(name = 'dmsq21',
                   nature = 'external',
                   type = 'real',
                   value = 7.39e-23,
                   texname = '\\text{$\\Delta $m}_{21}^2',
                   lhablock = 'MNU',
                   lhacode = [ 2 ])

dmsq31 = Parameter(name = 'dmsq31',
                   nature = 'external',
                   type = 'real',
                   value = 2.5e-21,
                   texname = '\\text{$\\Delta $m}_{31}^2',
                   lhablock = 'MNU',
                   lhacode = [ 3 ])

th12 = Parameter(name = 'th12',
                 nature = 'external',
                 type = 'real',
                 value = 0.59,
                 texname = '\\theta _{12}',
                 lhablock = 'PMNS',
                 lhacode = [ 1 ])

th23 = Parameter(name = 'th23',
                 nature = 'external',
                 type = 'real',
                 value = 0.87,
                 texname = '\\theta _{23}',
                 lhablock = 'PMNS',
                 lhacode = [ 2 ])

th13 = Parameter(name = 'th13',
                 nature = 'external',
                 type = 'real',
                 value = 0.15,
                 texname = '\\theta _{13}',
                 lhablock = 'PMNS',
                 lhacode = [ 3 ])

delCP = Parameter(name = 'delCP',
                  nature = 'external',
                  type = 'real',
                  value = 0.,
                  texname = '\\delta _{\\text{CP}}',
                  lhablock = 'PMNS',
                  lhacode = [ 4 ])

phiM1 = Parameter(name = 'phiM1',
                  nature = 'external',
                  type = 'real',
                  value = 0.,
                  texname = '\\phi _1',
                  lhablock = 'PMNS',
                  lhacode = [ 5 ])

phiM2 = Parameter(name = 'phiM2',
                  nature = 'external',
                  type = 'real',
                  value = 0.,
                  texname = '\\phi _2',
                  lhablock = 'PMNS',
                  lhacode = [ 6 ])

aEWM1 = Parameter(name = 'aEWM1',
                  nature = 'external',
                  type = 'real',
                  value = 127.9,
                  texname = '\\text{aEWM1}',
                  lhablock = 'SMINPUTS',
                  lhacode = [ 1 ])

Gf = Parameter(name = 'Gf',
               nature = 'external',
               type = 'real',
               value = 0.0000116637,
               texname = 'G_f',
               lhablock = 'SMINPUTS',
               lhacode = [ 2 ])

aS = Parameter(name = 'aS',
               nature = 'external',
               type = 'real',
               value = 0.1184,
               texname = '\\alpha _s',
               lhablock = 'SMINPUTS',
               lhacode = [ 3 ])

ySigma1 = Parameter(name = 'ySigma1',
                    nature = 'external',
                    type = 'real',
                    value = 0.01,
                    texname = '\\text{ySigma1}',
                    lhablock = 'YSIGMA',
                    lhacode = [ 1 ])

ySigma2 = Parameter(name = 'ySigma2',
                    nature = 'external',
                    type = 'real',
                    value = 0.02,
                    texname = '\\text{ySigma2}',
                    lhablock = 'YSIGMA',
                    lhacode = [ 2 ])

ySigma3 = Parameter(name = 'ySigma3',
                    nature = 'external',
                    type = 'real',
                    value = 0.03,
                    texname = '\\text{ySigma3}',
                    lhablock = 'YSIGMA',
                    lhacode = [ 3 ])

ymt = Parameter(name = 'ymt',
                nature = 'external',
                type = 'real',
                value = 172,
                texname = '\\text{ymt}',
                lhablock = 'YUKAWA',
                lhacode = [ 6 ])

ymtau = Parameter(name = 'ymtau',
                  nature = 'external',
                  type = 'real',
                  value = 1.777,
                  texname = '\\text{ymtau}',
                  lhablock = 'YUKAWA',
                  lhacode = [ 15 ])

MZ = Parameter(name = 'MZ',
               nature = 'external',
               type = 'real',
               value = 91.1876,
               texname = '\\text{MZ}',
               lhablock = 'MASS',
               lhacode = [ 23 ])

MT = Parameter(name = 'MT',
               nature = 'external',
               type = 'real',
               value = 172,
               texname = '\\text{MT}',
               lhablock = 'MASS',
               lhacode = [ 6 ])

MH = Parameter(name = 'MH',
               nature = 'external',
               type = 'real',
               value = 125,
               texname = '\\text{MH}',
               lhablock = 'MASS',
               lhacode = [ 25 ])

Mv1 = Parameter(name = 'Mv1',
                nature = 'external',
                type = 'real',
                value = 5.e-11,
                texname = '\\text{Mv1}',
                lhablock = 'MASS',
                lhacode = [ 12 ])

MTA = Parameter(name = 'MTA',
                nature = 'external',
                type = 'real',
                value = 1.777,
                texname = '\\text{MTA}',
                lhablock = 'MASS',
                lhacode = [ 15 ])

MSigma = Parameter(name = 'MSigma',
                   nature = 'external',
                   type = 'real',
                   value = 100.,
                   texname = '\\text{MSigma}',
                   lhablock = 'MASS',
                   lhacode = [ 9000017 ])

WZ = Parameter(name = 'WZ',
               nature = 'external',
               type = 'real',
               value = 2.4952,
               texname = '\\text{WZ}',
               lhablock = 'DECAY',
               lhacode = [ 23 ])

WW = Parameter(name = 'WW',
               nature = 'external',
               type = 'real',
               value = 2.085,
               texname = '\\text{WW}',
               lhablock = 'DECAY',
               lhacode = [ 24 ])

WT = Parameter(name = 'WT',
               nature = 'external',
               type = 'real',
               value = 1.50833649,
               texname = '\\text{WT}',
               lhablock = 'DECAY',
               lhacode = [ 6 ])

WH = Parameter(name = 'WH',
               nature = 'external',
               type = 'real',
               value = 0.00407,
               texname = '\\text{WH}',
               lhablock = 'DECAY',
               lhacode = [ 25 ])

WSig0 = Parameter(name = 'WSig0',
                  nature = 'external',
                  type = 'real',
                  value = 1.1,
                  texname = '\\text{WSig0}',
                  lhablock = 'DECAY',
                  lhacode = [ 9000018 ])

WSigM = Parameter(name = 'WSigM',
                  nature = 'external',
                  type = 'real',
                  value = 1.2,
                  texname = '\\text{WSigM}',
                  lhablock = 'DECAY',
                  lhacode = [ 9000017 ])

Mv2 = Parameter(name = 'Mv2',
                nature = 'internal',
                type = 'real',
                value = 'cmath.sqrt(dmsq21 + Mv1**2)',
                texname = 'm_{\\text{$\\nu $2}}')

Mv3 = Parameter(name = 'Mv3',
                nature = 'internal',
                type = 'real',
                value = 'cmath.sqrt(dmsq31 + Mv1**2)',
                texname = 'm_{\\text{$\\nu $3}}')

PMNS1x1 = Parameter(name = 'PMNS1x1',
                    nature = 'internal',
                    type = 'complex',
                    value = 'cmath.cos(th12)*cmath.cos(th13)',
                    texname = '\\text{PMNS1x1}')

PMNS1x2 = Parameter(name = 'PMNS1x2',
                    nature = 'internal',
                    type = 'complex',
                    value = 'cmath.cos(th13)*cmath.exp((complex(0,1)*phiM1)/2.)*cmath.sin(th12)',
                    texname = '\\text{PMNS1x2}')

PMNS1x3 = Parameter(name = 'PMNS1x3',
                    nature = 'internal',
                    type = 'complex',
                    value = 'cmath.exp(complex(0,1)*(-delCP + phiM2/2.))*cmath.sin(th13)',
                    texname = '\\text{PMNS1x3}')

PMNS2x1 = Parameter(name = 'PMNS2x1',
                    nature = 'internal',
                    type = 'complex',
                    value = '-(cmath.cos(th23)*cmath.sin(th12)) - cmath.cos(th12)*cmath.exp(delCP*complex(0,1))*cmath.sin(th13)*cmath.sin(th23)',
                    texname = '\\text{PMNS2x1}')

PMNS2x2 = Parameter(name = 'PMNS2x2',
                    nature = 'internal',
                    type = 'complex',
                    value = 'cmath.exp((complex(0,1)*phiM1)/2.)*(cmath.cos(th12)*cmath.cos(th23) - cmath.exp(delCP*complex(0,1))*cmath.sin(th12)*cmath.sin(th13)*cmath.sin(th23))',
                    texname = '\\text{PMNS2x2}')

PMNS2x3 = Parameter(name = 'PMNS2x3',
                    nature = 'internal',
                    type = 'complex',
                    value = 'cmath.cos(th13)*cmath.exp((complex(0,1)*phiM2)/2.)*cmath.sin(th23)',
                    texname = '\\text{PMNS2x3}')

PMNS3x1 = Parameter(name = 'PMNS3x1',
                    nature = 'internal',
                    type = 'complex',
                    value = '-(cmath.cos(th12)*cmath.cos(th23)*cmath.exp(delCP*complex(0,1))*cmath.sin(th13)) + cmath.sin(th12)*cmath.sin(th23)',
                    texname = '\\text{PMNS3x1}')

PMNS3x2 = Parameter(name = 'PMNS3x2',
                    nature = 'internal',
                    type = 'complex',
                    value = 'cmath.exp((complex(0,1)*phiM1)/2.)*(-(cmath.cos(th23)*cmath.exp(delCP*complex(0,1))*cmath.sin(th12)*cmath.sin(th13)) - cmath.cos(th12)*cmath.sin(th23))',
                    texname = '\\text{PMNS3x2}')

PMNS3x3 = Parameter(name = 'PMNS3x3',
                    nature = 'internal',
                    type = 'complex',
                    value = 'cmath.cos(th13)*cmath.cos(th23)*cmath.exp((complex(0,1)*phiM2)/2.)',
                    texname = '\\text{PMNS3x3}')

U01x1 = Parameter(name = 'U01x1',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U01x1}')

U01x2 = Parameter(name = 'U01x2',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U01x2}')

U01x3 = Parameter(name = 'U01x3',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U01x3}')

U01x4 = Parameter(name = 'U01x4',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U01x4}')

U02x1 = Parameter(name = 'U02x1',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U02x1}')

U02x2 = Parameter(name = 'U02x2',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U02x2}')

U02x3 = Parameter(name = 'U02x3',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U02x3}')

U02x4 = Parameter(name = 'U02x4',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U02x4}')

U03x1 = Parameter(name = 'U03x1',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U03x1}')

U03x2 = Parameter(name = 'U03x2',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U03x2}')

U03x3 = Parameter(name = 'U03x3',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U03x3}')

U03x4 = Parameter(name = 'U03x4',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U03x4}')

U04x1 = Parameter(name = 'U04x1',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U04x1}')

U04x2 = Parameter(name = 'U04x2',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U04x2}')

U04x3 = Parameter(name = 'U04x3',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U04x3}')

U04x4 = Parameter(name = 'U04x4',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{U04x4}')

U0lp1x1 = Parameter(name = 'U0lp1x1',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{U0lp1x1}')

U0lp1x2 = Parameter(name = 'U0lp1x2',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{U0lp1x2}')

U0lp1x3 = Parameter(name = 'U0lp1x3',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{U0lp1x3}')

U0lp1x4 = Parameter(name = 'U0lp1x4',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{U0lp1x4}')

U0lp2x1 = Parameter(name = 'U0lp2x1',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{U0lp2x1}')

U0lp2x2 = Parameter(name = 'U0lp2x2',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{U0lp2x2}')

U0lp2x3 = Parameter(name = 'U0lp2x3',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{U0lp2x3}')

U0lp2x4 = Parameter(name = 'U0lp2x4',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{U0lp2x4}')

U0lp3x1 = Parameter(name = 'U0lp3x1',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{U0lp3x1}')

U0lp3x2 = Parameter(name = 'U0lp3x2',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{U0lp3x2}')

U0lp3x3 = Parameter(name = 'U0lp3x3',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{U0lp3x3}')

U0lp3x4 = Parameter(name = 'U0lp3x4',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{U0lp3x4}')

UL1x1 = Parameter(name = 'UL1x1',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL1x1}')

UL1x2 = Parameter(name = 'UL1x2',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL1x2}')

UL1x3 = Parameter(name = 'UL1x3',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL1x3}')

UL1x4 = Parameter(name = 'UL1x4',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL1x4}')

UL2x1 = Parameter(name = 'UL2x1',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL2x1}')

UL2x2 = Parameter(name = 'UL2x2',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL2x2}')

UL2x3 = Parameter(name = 'UL2x3',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL2x3}')

UL2x4 = Parameter(name = 'UL2x4',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL2x4}')

UL3x1 = Parameter(name = 'UL3x1',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL3x1}')

UL3x2 = Parameter(name = 'UL3x2',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL3x2}')

UL3x3 = Parameter(name = 'UL3x3',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL3x3}')

UL3x4 = Parameter(name = 'UL3x4',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL3x4}')

UL4x1 = Parameter(name = 'UL4x1',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL4x1}')

UL4x2 = Parameter(name = 'UL4x2',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL4x2}')

UL4x3 = Parameter(name = 'UL4x3',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL4x3}')

UL4x4 = Parameter(name = 'UL4x4',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UL4x4}')

ULlp1x1 = Parameter(name = 'ULlp1x1',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{ULlp1x1}')

ULlp1x2 = Parameter(name = 'ULlp1x2',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{ULlp1x2}')

ULlp1x3 = Parameter(name = 'ULlp1x3',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{ULlp1x3}')

ULlp1x4 = Parameter(name = 'ULlp1x4',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{ULlp1x4}')

ULlp2x1 = Parameter(name = 'ULlp2x1',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{ULlp2x1}')

ULlp2x2 = Parameter(name = 'ULlp2x2',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{ULlp2x2}')

ULlp2x3 = Parameter(name = 'ULlp2x3',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{ULlp2x3}')

ULlp2x4 = Parameter(name = 'ULlp2x4',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{ULlp2x4}')

ULlp3x1 = Parameter(name = 'ULlp3x1',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{ULlp3x1}')

ULlp3x2 = Parameter(name = 'ULlp3x2',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{ULlp3x2}')

ULlp3x3 = Parameter(name = 'ULlp3x3',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{ULlp3x3}')

ULlp3x4 = Parameter(name = 'ULlp3x4',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{ULlp3x4}')

UR1x1 = Parameter(name = 'UR1x1',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR1x1}')

UR1x2 = Parameter(name = 'UR1x2',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR1x2}')

UR1x3 = Parameter(name = 'UR1x3',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR1x3}')

UR1x4 = Parameter(name = 'UR1x4',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR1x4}')

UR2x1 = Parameter(name = 'UR2x1',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR2x1}')

UR2x2 = Parameter(name = 'UR2x2',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR2x2}')

UR2x3 = Parameter(name = 'UR2x3',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR2x3}')

UR2x4 = Parameter(name = 'UR2x4',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR2x4}')

UR3x1 = Parameter(name = 'UR3x1',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR3x1}')

UR3x2 = Parameter(name = 'UR3x2',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR3x2}')

UR3x3 = Parameter(name = 'UR3x3',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR3x3}')

UR3x4 = Parameter(name = 'UR3x4',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR3x4}')

UR4x1 = Parameter(name = 'UR4x1',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR4x1}')

UR4x2 = Parameter(name = 'UR4x2',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR4x2}')

UR4x3 = Parameter(name = 'UR4x3',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR4x3}')

UR4x4 = Parameter(name = 'UR4x4',
                  nature = 'internal',
                  type = 'complex',
                  value = '1',
                  texname = '\\text{UR4x4}')

URlp1x1 = Parameter(name = 'URlp1x1',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{URlp1x1}')

URlp1x2 = Parameter(name = 'URlp1x2',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{URlp1x2}')

URlp1x3 = Parameter(name = 'URlp1x3',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{URlp1x3}')

URlp1x4 = Parameter(name = 'URlp1x4',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{URlp1x4}')

URlp2x1 = Parameter(name = 'URlp2x1',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{URlp2x1}')

URlp2x2 = Parameter(name = 'URlp2x2',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{URlp2x2}')

URlp2x3 = Parameter(name = 'URlp2x3',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{URlp2x3}')

URlp2x4 = Parameter(name = 'URlp2x4',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{URlp2x4}')

URlp3x1 = Parameter(name = 'URlp3x1',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{URlp3x1}')

URlp3x2 = Parameter(name = 'URlp3x2',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{URlp3x2}')

URlp3x3 = Parameter(name = 'URlp3x3',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{URlp3x3}')

URlp3x4 = Parameter(name = 'URlp3x4',
                    nature = 'internal',
                    type = 'real',
                    value = '1',
                    texname = '\\text{URlp3x4}')

aEW = Parameter(name = 'aEW',
                nature = 'internal',
                type = 'real',
                value = '1/aEWM1',
                texname = '\\alpha _{\\text{EW}}')

G = Parameter(name = 'G',
              nature = 'internal',
              type = 'real',
              value = '2*cmath.sqrt(aS)*cmath.sqrt(cmath.pi)',
              texname = 'G')

MW = Parameter(name = 'MW',
               nature = 'internal',
               type = 'real',
               value = 'cmath.sqrt(MZ**2/2. + cmath.sqrt(MZ**4/4. - (aEW*cmath.pi*MZ**2)/(Gf*cmath.sqrt(2))))',
               texname = 'M_W')

ee = Parameter(name = 'ee',
               nature = 'internal',
               type = 'real',
               value = '2*cmath.sqrt(aEW)*cmath.sqrt(cmath.pi)',
               texname = 'e')

sw2 = Parameter(name = 'sw2',
                nature = 'internal',
                type = 'real',
                value = '1 - MW**2/MZ**2',
                texname = '\\text{sw2}')

cw = Parameter(name = 'cw',
               nature = 'internal',
               type = 'real',
               value = 'cmath.sqrt(1 - sw2)',
               texname = 'c_w')

sw = Parameter(name = 'sw',
               nature = 'internal',
               type = 'real',
               value = 'cmath.sqrt(sw2)',
               texname = 's_w')

g1 = Parameter(name = 'g1',
               nature = 'internal',
               type = 'real',
               value = 'ee/cw',
               texname = 'g_1')

gw = Parameter(name = 'gw',
               nature = 'internal',
               type = 'real',
               value = 'ee/sw',
               texname = 'g_w')

vev = Parameter(name = 'vev',
                nature = 'internal',
                type = 'real',
                value = '(2*MW*sw)/ee',
                texname = 'v')

EPS1x1 = Parameter(name = 'EPS1x1',
                   nature = 'internal',
                   type = 'real',
                   value = '(vev**2*ySigma1**2)/(2.*MSigma**2)',
                   texname = '\\text{EPS1x1}')

EPS1x2 = Parameter(name = 'EPS1x2',
                   nature = 'internal',
                   type = 'real',
                   value = '(vev**2*ySigma1*ySigma2)/(2.*MSigma**2)',
                   texname = '\\text{EPS1x2}')

EPS1x3 = Parameter(name = 'EPS1x3',
                   nature = 'internal',
                   type = 'real',
                   value = '(vev**2*ySigma1*ySigma3)/(2.*MSigma**2)',
                   texname = '\\text{EPS1x3}')

EPS2x1 = Parameter(name = 'EPS2x1',
                   nature = 'internal',
                   type = 'real',
                   value = '(vev**2*ySigma1*ySigma2)/(2.*MSigma**2)',
                   texname = '\\text{EPS2x1}')

EPS2x2 = Parameter(name = 'EPS2x2',
                   nature = 'internal',
                   type = 'real',
                   value = '(vev**2*ySigma2**2)/(2.*MSigma**2)',
                   texname = '\\text{EPS2x2}')

EPS2x3 = Parameter(name = 'EPS2x3',
                   nature = 'internal',
                   type = 'real',
                   value = '(vev**2*ySigma2*ySigma3)/(2.*MSigma**2)',
                   texname = '\\text{EPS2x3}')

EPS3x1 = Parameter(name = 'EPS3x1',
                   nature = 'internal',
                   type = 'real',
                   value = '(vev**2*ySigma1*ySigma3)/(2.*MSigma**2)',
                   texname = '\\text{EPS3x1}')

EPS3x2 = Parameter(name = 'EPS3x2',
                   nature = 'internal',
                   type = 'real',
                   value = '(vev**2*ySigma2*ySigma3)/(2.*MSigma**2)',
                   texname = '\\text{EPS3x2}')

EPS3x3 = Parameter(name = 'EPS3x3',
                   nature = 'internal',
                   type = 'real',
                   value = '(vev**2*ySigma3**2)/(2.*MSigma**2)',
                   texname = '\\text{EPS3x3}')

lam = Parameter(name = 'lam',
                nature = 'internal',
                type = 'real',
                value = 'MH**2/(2.*vev**2)',
                texname = '\\text{lam}')

yt = Parameter(name = 'yt',
               nature = 'internal',
               type = 'real',
               value = '(ymt*cmath.sqrt(2))/vev',
               texname = '\\text{yt}')

ytau = Parameter(name = 'ytau',
                 nature = 'internal',
                 type = 'real',
                 value = '(ymtau*cmath.sqrt(2))/vev',
                 texname = '\\text{ytau}')

muH = Parameter(name = 'muH',
                nature = 'internal',
                type = 'real',
                value = 'cmath.sqrt(lam*vev**2)',
                texname = '\\mu')

