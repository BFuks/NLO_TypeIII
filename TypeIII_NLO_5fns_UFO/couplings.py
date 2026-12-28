# This file was automatically created by FeynRules 2.3.49
# Mathematica version: 13.1.0 for Mac OS X ARM (64-bit) (June 16, 2022)
# Date: Mon 28 Dec 2026 13:12:20


from object_library import all_couplings, Coupling

from function_library import complexconjugate, re, im, csc, sec, acsc, asec, cot



GC_1 = Coupling(name = 'GC_1',
                value = '-0.3333333333333333*(ee*complex(0,1))',
                order = {'QED':1})

GC_10 = Coupling(name = 'GC_10',
                 value = '-G',
                 order = {'QCD':1})

GC_100 = Coupling(name = 'GC_100',
                  value = '-0.25*(ee**2*complex(0,1)*vev)/sw**2',
                  order = {'QED':1})

GC_101 = Coupling(name = 'GC_101',
                  value = '(ee**2*complex(0,1)*vev)/(2.*sw**2)',
                  order = {'QED':1})

GC_102 = Coupling(name = 'GC_102',
                  value = '(ee**2*vev)/(4.*sw**2)',
                  order = {'QED':1})

GC_103 = Coupling(name = 'GC_103',
                  value = '-0.5*(ee**2*vev)/sw',
                  order = {'QED':1})

GC_104 = Coupling(name = 'GC_104',
                  value = '(ee**2*vev)/(2.*sw)',
                  order = {'QED':1})

GC_105 = Coupling(name = 'GC_105',
                  value = '-0.25*(ee**2*vev)/cw - (cw*ee**2*vev)/(4.*sw**2)',
                  order = {'QED':1})

GC_106 = Coupling(name = 'GC_106',
                  value = '(ee**2*vev)/(4.*cw) - (cw*ee**2*vev)/(4.*sw**2)',
                  order = {'QED':1})

GC_107 = Coupling(name = 'GC_107',
                  value = '-0.25*(ee**2*vev)/cw + (cw*ee**2*vev)/(4.*sw**2)',
                  order = {'QED':1})

GC_108 = Coupling(name = 'GC_108',
                  value = '(ee**2*vev)/(4.*cw) + (cw*ee**2*vev)/(4.*sw**2)',
                  order = {'QED':1})

GC_109 = Coupling(name = 'GC_109',
                  value = '-0.5*(ee**2*complex(0,1)*vev) - (cw**2*ee**2*complex(0,1)*vev)/(4.*sw**2) - (ee**2*complex(0,1)*sw**2*vev)/(4.*cw**2)',
                  order = {'QED':1})

GC_11 = Coupling(name = 'GC_11',
                 value = 'complex(0,1)*G',
                 order = {'QCD':1})

GC_110 = Coupling(name = 'GC_110',
                  value = 'ee**2*complex(0,1)*vev + (cw**2*ee**2*complex(0,1)*vev)/(2.*sw**2) + (ee**2*complex(0,1)*sw**2*vev)/(2.*cw**2)',
                  order = {'QED':1})

GC_111 = Coupling(name = 'GC_111',
                  value = '-0.5*(ee*complex(0,1)*vev*ySigma1)/(MSigma*sw)',
                  order = {'QED':1})

GC_112 = Coupling(name = 'GC_112',
                  value = '(cw*ee*complex(0,1)*vev*ySigma1)/(2.*MSigma*sw) + (ee*complex(0,1)*sw*vev*ySigma1)/(2.*cw*MSigma)',
                  order = {'QED':1})

GC_113 = Coupling(name = 'GC_113',
                  value = '-0.5*(ee*complex(0,1)*vev*ySigma2)/(MSigma*sw)',
                  order = {'QED':1})

GC_114 = Coupling(name = 'GC_114',
                  value = '(cw*ee*complex(0,1)*vev*ySigma2)/(2.*MSigma*sw) + (ee*complex(0,1)*sw*vev*ySigma2)/(2.*cw*MSigma)',
                  order = {'QED':1})

GC_115 = Coupling(name = 'GC_115',
                  value = '-((MTA*ySigma3)/MSigma)',
                  order = {'QED':1})

GC_116 = Coupling(name = 'GC_116',
                  value = '-((complex(0,1)*MTA*ySigma3)/MSigma)',
                  order = {'QED':1})

GC_117 = Coupling(name = 'GC_117',
                  value = '(MTA*ySigma3)/MSigma',
                  order = {'QED':1})

GC_118 = Coupling(name = 'GC_118',
                  value = '(MTA**2*PMNS3x1*ySigma3*cmath.sqrt(2))/MSigma**2',
                  order = {'QED':1})

GC_119 = Coupling(name = 'GC_119',
                  value = '(MTA**2*PMNS3x2*ySigma3*cmath.sqrt(2))/MSigma**2',
                  order = {'QED':1})

GC_12 = Coupling(name = 'GC_12',
                 value = 'complex(0,1)*G**2',
                 order = {'QCD':2})

GC_120 = Coupling(name = 'GC_120',
                  value = '(MTA**2*PMNS3x3*ySigma3*cmath.sqrt(2))/MSigma**2',
                  order = {'QED':1})

GC_121 = Coupling(name = 'GC_121',
                  value = '-0.5*(ee*complex(0,1)*vev*ySigma3)/(MSigma*sw)',
                  order = {'QED':1})

GC_122 = Coupling(name = 'GC_122',
                  value = '-((ee*complex(0,1)*MTA*vev*ySigma3)/(MSigma**2*sw))',
                  order = {'QED':1})

GC_123 = Coupling(name = 'GC_123',
                  value = 'ySigma1 - EPS1x1*ySigma1 - EPS1x2*ySigma2 - EPS1x3*ySigma3',
                  order = {'QED':1})

GC_124 = Coupling(name = 'GC_124',
                  value = 'ySigma1 + (EPS1x1*ySigma1)/2. + (3*EPS2x2*ySigma1)/2. + (3*EPS3x3*ySigma1)/2. - EPS1x2*ySigma2 - EPS1x3*ySigma3',
                  order = {'QED':1})

GC_125 = Coupling(name = 'GC_125',
                  value = '-(complex(0,1)*ySigma1) + EPS1x1*complex(0,1)*ySigma1 + EPS1x2*complex(0,1)*ySigma2 + EPS1x3*complex(0,1)*ySigma3',
                  order = {'QED':1})

GC_126 = Coupling(name = 'GC_126',
                  value = '-ySigma1 + EPS1x1*ySigma1 + EPS1x2*ySigma2 + EPS1x3*ySigma3',
                  order = {'QED':1})

GC_127 = Coupling(name = 'GC_127',
                  value = '-ySigma1 - (EPS1x1*ySigma1)/2. - (3*EPS2x2*ySigma1)/2. - (3*EPS3x3*ySigma1)/2. + EPS1x2*ySigma2 + EPS1x3*ySigma3',
                  order = {'QED':1})

GC_128 = Coupling(name = 'GC_128',
                  value = '-(EPS1x2*ySigma1) + ySigma2 - EPS2x2*ySigma2 - EPS2x3*ySigma3',
                  order = {'QED':1})

GC_129 = Coupling(name = 'GC_129',
                  value = '-(EPS1x2*ySigma1) + ySigma2 + (3*EPS1x1*ySigma2)/2. + (EPS2x2*ySigma2)/2. + (3*EPS3x3*ySigma2)/2. - EPS2x3*ySigma3',
                  order = {'QED':1})

GC_13 = Coupling(name = 'GC_13',
                 value = '-2*complex(0,1)*lam',
                 order = {'QED':2})

GC_130 = Coupling(name = 'GC_130',
                  value = 'EPS1x2*complex(0,1)*ySigma1 - complex(0,1)*ySigma2 + EPS2x2*complex(0,1)*ySigma2 + EPS2x3*complex(0,1)*ySigma3',
                  order = {'QED':1})

GC_131 = Coupling(name = 'GC_131',
                  value = 'EPS1x2*ySigma1 - ySigma2 + EPS2x2*ySigma2 + EPS2x3*ySigma3',
                  order = {'QED':1})

GC_132 = Coupling(name = 'GC_132',
                  value = 'EPS1x2*ySigma1 - ySigma2 - (3*EPS1x1*ySigma2)/2. - (EPS2x2*ySigma2)/2. - (3*EPS3x3*ySigma2)/2. + EPS2x3*ySigma3',
                  order = {'QED':1})

GC_133 = Coupling(name = 'GC_133',
                  value = 'EPS1x3*ySigma1 + EPS2x3*ySigma2 - ySigma3 - (3*EPS1x1*ySigma3)/2. - (3*EPS2x2*ySigma3)/2. - (EPS3x3*ySigma3)/2.',
                  order = {'QED':1})

GC_134 = Coupling(name = 'GC_134',
                  value = '-(EPS1x3*ySigma1) - EPS2x3*ySigma2 + ySigma3 + (3*EPS1x1*ySigma3)/2. + (3*EPS2x2*ySigma3)/2. + (EPS3x3*ySigma3)/2.',
                  order = {'QED':1})

GC_135 = Coupling(name = 'GC_135',
                  value = '-(EPS1x3*ySigma1) - EPS2x3*ySigma2 + ySigma3 - EPS3x3*ySigma3 - (MTA**2*ySigma3)/MSigma**2',
                  order = {'QED':1})

GC_136 = Coupling(name = 'GC_136',
                  value = 'EPS1x3*complex(0,1)*ySigma1 + EPS2x3*complex(0,1)*ySigma2 - complex(0,1)*ySigma3 + EPS3x3*complex(0,1)*ySigma3 - (complex(0,1)*MTA**2*ySigma3)/MSigma**2',
                  order = {'QED':1})

GC_137 = Coupling(name = 'GC_137',
                  value = 'EPS1x3*ySigma1 + EPS2x3*ySigma2 - ySigma3 + EPS3x3*ySigma3 + (MTA**2*ySigma3)/MSigma**2',
                  order = {'QED':1})

GC_138 = Coupling(name = 'GC_138',
                  value = '-((EPS1x1*PMNS1x1*ySigma1)/cmath.sqrt(2)) - (EPS1x2*PMNS2x1*ySigma1)/cmath.sqrt(2) - (EPS1x3*PMNS3x1*ySigma1)/cmath.sqrt(2) - (EPS1x2*PMNS1x1*ySigma2)/cmath.sqrt(2) - (EPS2x2*PMNS2x1*ySigma2)/cmath.sqrt(2) - (EPS2x3*PMNS3x1*ySigma2)/cmath.sqrt(2) - (EPS1x3*PMNS1x1*ySigma3)/cmath.sqrt(2) - (EPS2x3*PMNS2x1*ySigma3)/cmath.sqrt(2) - (EPS3x3*PMNS3x1*ySigma3)/cmath.sqrt(2) + PMNS1x1*ySigma1*cmath.sqrt(2) + PMNS2x1*ySigma2*cmath.sqrt(2) + PMNS3x1*ySigma3*cmath.sqrt(2)',
                  order = {'QED':1})

GC_139 = Coupling(name = 'GC_139',
                  value = '(PMNS1x1*ySigma1)/cmath.sqrt(2) - (3*EPS2x2*PMNS1x1*ySigma1)/(2.*cmath.sqrt(2)) - (3*EPS3x3*PMNS1x1*ySigma1)/(2.*cmath.sqrt(2)) - (EPS1x2*PMNS2x1*ySigma1)/(2.*cmath.sqrt(2)) - (EPS1x3*PMNS3x1*ySigma1)/(2.*cmath.sqrt(2)) - (EPS1x2*PMNS1x1*ySigma2)/(2.*cmath.sqrt(2)) + (PMNS2x1*ySigma2)/cmath.sqrt(2) - (3*EPS1x1*PMNS2x1*ySigma2)/(2.*cmath.sqrt(2)) - (3*EPS3x3*PMNS2x1*ySigma2)/(2.*cmath.sqrt(2)) - (EPS2x3*PMNS3x1*ySigma2)/(2.*cmath.sqrt(2)) - (EPS1x3*PMNS1x1*ySigma3)/(2.*cmath.sqrt(2)) - (EPS2x3*PMNS2x1*ySigma3)/(2.*cmath.sqrt(2)) + (PMNS3x1*ySigma3)/cmath.sqrt(2) - (3*EPS1x1*PMNS3x1*ySigma3)/(2.*cmath.sqrt(2)) - (3*EPS2x2*PMNS3x1*ySigma3)/(2.*cmath.sqrt(2)) - EPS1x1*PMNS1x1*ySigma1*cmath.sqrt(2) - EPS2x2*PMNS2x1*ySigma2*cmath.sqrt(2) - EPS3x3*PMNS3x1*ySigma3*cmath.sqrt(2)',
                  order = {'QED':1})

GC_14 = Coupling(name = 'GC_14',
                 value = '-4*complex(0,1)*lam',
                 order = {'QED':2})

GC_140 = Coupling(name = 'GC_140',
                  value = '-((complex(0,1)*PMNS1x1*ySigma1)/cmath.sqrt(2)) + (3*EPS2x2*complex(0,1)*PMNS1x1*ySigma1)/(2.*cmath.sqrt(2)) + (3*EPS3x3*complex(0,1)*PMNS1x1*ySigma1)/(2.*cmath.sqrt(2)) + (EPS1x2*complex(0,1)*PMNS2x1*ySigma1)/(2.*cmath.sqrt(2)) + (EPS1x3*complex(0,1)*PMNS3x1*ySigma1)/(2.*cmath.sqrt(2)) + (EPS1x2*complex(0,1)*PMNS1x1*ySigma2)/(2.*cmath.sqrt(2)) - (complex(0,1)*PMNS2x1*ySigma2)/cmath.sqrt(2) + (3*EPS1x1*complex(0,1)*PMNS2x1*ySigma2)/(2.*cmath.sqrt(2)) + (3*EPS3x3*complex(0,1)*PMNS2x1*ySigma2)/(2.*cmath.sqrt(2)) + (EPS2x3*complex(0,1)*PMNS3x1*ySigma2)/(2.*cmath.sqrt(2)) + (EPS1x3*complex(0,1)*PMNS1x1*ySigma3)/(2.*cmath.sqrt(2)) + (EPS2x3*complex(0,1)*PMNS2x1*ySigma3)/(2.*cmath.sqrt(2)) - (complex(0,1)*PMNS3x1*ySigma3)/cmath.sqrt(2) + (3*EPS1x1*complex(0,1)*PMNS3x1*ySigma3)/(2.*cmath.sqrt(2)) + (3*EPS2x2*complex(0,1)*PMNS3x1*ySigma3)/(2.*cmath.sqrt(2)) + EPS1x1*complex(0,1)*PMNS1x1*ySigma1*cmath.sqrt(2) + EPS2x2*complex(0,1)*PMNS2x1*ySigma2*cmath.sqrt(2) + EPS3x3*complex(0,1)*PMNS3x1*ySigma3*cmath.sqrt(2)',
                  order = {'QED':1})

GC_141 = Coupling(name = 'GC_141',
                  value = '-((EPS1x1*PMNS1x2*ySigma1)/cmath.sqrt(2)) - (EPS1x2*PMNS2x2*ySigma1)/cmath.sqrt(2) - (EPS1x3*PMNS3x2*ySigma1)/cmath.sqrt(2) - (EPS1x2*PMNS1x2*ySigma2)/cmath.sqrt(2) - (EPS2x2*PMNS2x2*ySigma2)/cmath.sqrt(2) - (EPS2x3*PMNS3x2*ySigma2)/cmath.sqrt(2) - (EPS1x3*PMNS1x2*ySigma3)/cmath.sqrt(2) - (EPS2x3*PMNS2x2*ySigma3)/cmath.sqrt(2) - (EPS3x3*PMNS3x2*ySigma3)/cmath.sqrt(2) + PMNS1x2*ySigma1*cmath.sqrt(2) + PMNS2x2*ySigma2*cmath.sqrt(2) + PMNS3x2*ySigma3*cmath.sqrt(2)',
                  order = {'QED':1})

GC_142 = Coupling(name = 'GC_142',
                  value = '(PMNS1x2*ySigma1)/cmath.sqrt(2) - (3*EPS2x2*PMNS1x2*ySigma1)/(2.*cmath.sqrt(2)) - (3*EPS3x3*PMNS1x2*ySigma1)/(2.*cmath.sqrt(2)) - (EPS1x2*PMNS2x2*ySigma1)/(2.*cmath.sqrt(2)) - (EPS1x3*PMNS3x2*ySigma1)/(2.*cmath.sqrt(2)) - (EPS1x2*PMNS1x2*ySigma2)/(2.*cmath.sqrt(2)) + (PMNS2x2*ySigma2)/cmath.sqrt(2) - (3*EPS1x1*PMNS2x2*ySigma2)/(2.*cmath.sqrt(2)) - (3*EPS3x3*PMNS2x2*ySigma2)/(2.*cmath.sqrt(2)) - (EPS2x3*PMNS3x2*ySigma2)/(2.*cmath.sqrt(2)) - (EPS1x3*PMNS1x2*ySigma3)/(2.*cmath.sqrt(2)) - (EPS2x3*PMNS2x2*ySigma3)/(2.*cmath.sqrt(2)) + (PMNS3x2*ySigma3)/cmath.sqrt(2) - (3*EPS1x1*PMNS3x2*ySigma3)/(2.*cmath.sqrt(2)) - (3*EPS2x2*PMNS3x2*ySigma3)/(2.*cmath.sqrt(2)) - EPS1x1*PMNS1x2*ySigma1*cmath.sqrt(2) - EPS2x2*PMNS2x2*ySigma2*cmath.sqrt(2) - EPS3x3*PMNS3x2*ySigma3*cmath.sqrt(2)',
                  order = {'QED':1})

GC_143 = Coupling(name = 'GC_143',
                  value = '-((complex(0,1)*PMNS1x2*ySigma1)/cmath.sqrt(2)) + (3*EPS2x2*complex(0,1)*PMNS1x2*ySigma1)/(2.*cmath.sqrt(2)) + (3*EPS3x3*complex(0,1)*PMNS1x2*ySigma1)/(2.*cmath.sqrt(2)) + (EPS1x2*complex(0,1)*PMNS2x2*ySigma1)/(2.*cmath.sqrt(2)) + (EPS1x3*complex(0,1)*PMNS3x2*ySigma1)/(2.*cmath.sqrt(2)) + (EPS1x2*complex(0,1)*PMNS1x2*ySigma2)/(2.*cmath.sqrt(2)) - (complex(0,1)*PMNS2x2*ySigma2)/cmath.sqrt(2) + (3*EPS1x1*complex(0,1)*PMNS2x2*ySigma2)/(2.*cmath.sqrt(2)) + (3*EPS3x3*complex(0,1)*PMNS2x2*ySigma2)/(2.*cmath.sqrt(2)) + (EPS2x3*complex(0,1)*PMNS3x2*ySigma2)/(2.*cmath.sqrt(2)) + (EPS1x3*complex(0,1)*PMNS1x2*ySigma3)/(2.*cmath.sqrt(2)) + (EPS2x3*complex(0,1)*PMNS2x2*ySigma3)/(2.*cmath.sqrt(2)) - (complex(0,1)*PMNS3x2*ySigma3)/cmath.sqrt(2) + (3*EPS1x1*complex(0,1)*PMNS3x2*ySigma3)/(2.*cmath.sqrt(2)) + (3*EPS2x2*complex(0,1)*PMNS3x2*ySigma3)/(2.*cmath.sqrt(2)) + EPS1x1*complex(0,1)*PMNS1x2*ySigma1*cmath.sqrt(2) + EPS2x2*complex(0,1)*PMNS2x2*ySigma2*cmath.sqrt(2) + EPS3x3*complex(0,1)*PMNS3x2*ySigma3*cmath.sqrt(2)',
                  order = {'QED':1})

GC_144 = Coupling(name = 'GC_144',
                  value = '-((EPS1x1*PMNS1x3*ySigma1)/cmath.sqrt(2)) - (EPS1x2*PMNS2x3*ySigma1)/cmath.sqrt(2) - (EPS1x3*PMNS3x3*ySigma1)/cmath.sqrt(2) - (EPS1x2*PMNS1x3*ySigma2)/cmath.sqrt(2) - (EPS2x2*PMNS2x3*ySigma2)/cmath.sqrt(2) - (EPS2x3*PMNS3x3*ySigma2)/cmath.sqrt(2) - (EPS1x3*PMNS1x3*ySigma3)/cmath.sqrt(2) - (EPS2x3*PMNS2x3*ySigma3)/cmath.sqrt(2) - (EPS3x3*PMNS3x3*ySigma3)/cmath.sqrt(2) + PMNS1x3*ySigma1*cmath.sqrt(2) + PMNS2x3*ySigma2*cmath.sqrt(2) + PMNS3x3*ySigma3*cmath.sqrt(2)',
                  order = {'QED':1})

GC_145 = Coupling(name = 'GC_145',
                  value = '(PMNS1x3*ySigma1)/cmath.sqrt(2) - (3*EPS2x2*PMNS1x3*ySigma1)/(2.*cmath.sqrt(2)) - (3*EPS3x3*PMNS1x3*ySigma1)/(2.*cmath.sqrt(2)) - (EPS1x2*PMNS2x3*ySigma1)/(2.*cmath.sqrt(2)) - (EPS1x3*PMNS3x3*ySigma1)/(2.*cmath.sqrt(2)) - (EPS1x2*PMNS1x3*ySigma2)/(2.*cmath.sqrt(2)) + (PMNS2x3*ySigma2)/cmath.sqrt(2) - (3*EPS1x1*PMNS2x3*ySigma2)/(2.*cmath.sqrt(2)) - (3*EPS3x3*PMNS2x3*ySigma2)/(2.*cmath.sqrt(2)) - (EPS2x3*PMNS3x3*ySigma2)/(2.*cmath.sqrt(2)) - (EPS1x3*PMNS1x3*ySigma3)/(2.*cmath.sqrt(2)) - (EPS2x3*PMNS2x3*ySigma3)/(2.*cmath.sqrt(2)) + (PMNS3x3*ySigma3)/cmath.sqrt(2) - (3*EPS1x1*PMNS3x3*ySigma3)/(2.*cmath.sqrt(2)) - (3*EPS2x2*PMNS3x3*ySigma3)/(2.*cmath.sqrt(2)) - EPS1x1*PMNS1x3*ySigma1*cmath.sqrt(2) - EPS2x2*PMNS2x3*ySigma2*cmath.sqrt(2) - EPS3x3*PMNS3x3*ySigma3*cmath.sqrt(2)',
                  order = {'QED':1})

GC_146 = Coupling(name = 'GC_146',
                  value = '-((complex(0,1)*PMNS1x3*ySigma1)/cmath.sqrt(2)) + (3*EPS2x2*complex(0,1)*PMNS1x3*ySigma1)/(2.*cmath.sqrt(2)) + (3*EPS3x3*complex(0,1)*PMNS1x3*ySigma1)/(2.*cmath.sqrt(2)) + (EPS1x2*complex(0,1)*PMNS2x3*ySigma1)/(2.*cmath.sqrt(2)) + (EPS1x3*complex(0,1)*PMNS3x3*ySigma1)/(2.*cmath.sqrt(2)) + (EPS1x2*complex(0,1)*PMNS1x3*ySigma2)/(2.*cmath.sqrt(2)) - (complex(0,1)*PMNS2x3*ySigma2)/cmath.sqrt(2) + (3*EPS1x1*complex(0,1)*PMNS2x3*ySigma2)/(2.*cmath.sqrt(2)) + (3*EPS3x3*complex(0,1)*PMNS2x3*ySigma2)/(2.*cmath.sqrt(2)) + (EPS2x3*complex(0,1)*PMNS3x3*ySigma2)/(2.*cmath.sqrt(2)) + (EPS1x3*complex(0,1)*PMNS1x3*ySigma3)/(2.*cmath.sqrt(2)) + (EPS2x3*complex(0,1)*PMNS2x3*ySigma3)/(2.*cmath.sqrt(2)) - (complex(0,1)*PMNS3x3*ySigma3)/cmath.sqrt(2) + (3*EPS1x1*complex(0,1)*PMNS3x3*ySigma3)/(2.*cmath.sqrt(2)) + (3*EPS2x2*complex(0,1)*PMNS3x3*ySigma3)/(2.*cmath.sqrt(2)) + EPS1x1*complex(0,1)*PMNS1x3*ySigma1*cmath.sqrt(2) + EPS2x2*complex(0,1)*PMNS2x3*ySigma2*cmath.sqrt(2) + EPS3x3*complex(0,1)*PMNS3x3*ySigma3*cmath.sqrt(2)',
                  order = {'QED':1})

GC_147 = Coupling(name = 'GC_147',
                  value = '-((ee*complex(0,1)*PMNS1x1*vev*ySigma1)/(MSigma*sw*cmath.sqrt(2))) - (ee*complex(0,1)*PMNS2x1*vev*ySigma2)/(MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*PMNS3x1*vev*ySigma3)/(MSigma*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_148 = Coupling(name = 'GC_148',
                  value = '-((ee*complex(0,1)*PMNS1x2*vev*ySigma1)/(MSigma*sw*cmath.sqrt(2))) - (ee*complex(0,1)*PMNS2x2*vev*ySigma2)/(MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*PMNS3x2*vev*ySigma3)/(MSigma*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_149 = Coupling(name = 'GC_149',
                  value = '-((ee*complex(0,1)*PMNS1x3*vev*ySigma1)/(MSigma*sw*cmath.sqrt(2))) - (ee*complex(0,1)*PMNS2x3*vev*ySigma2)/(MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*PMNS3x3*vev*ySigma3)/(MSigma*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_15 = Coupling(name = 'GC_15',
                 value = '-6*complex(0,1)*lam',
                 order = {'QED':2})

GC_150 = Coupling(name = 'GC_150',
                  value = '(cw*ee*complex(0,1)*vev*ySigma3)/(2.*MSigma*sw) + (ee*complex(0,1)*sw*vev*ySigma3)/(2.*cw*MSigma)',
                  order = {'QED':1})

GC_151 = Coupling(name = 'GC_151',
                  value = '(cw*ee*complex(0,1)*MTA*vev*ySigma3)/(MSigma**2*sw) + (ee*complex(0,1)*MTA*sw*vev*ySigma3)/(cw*MSigma**2)',
                  order = {'QED':1})

GC_152 = Coupling(name = 'GC_152',
                  value = '(cw*ee*complex(0,1)*PMNS1x1*vev*ySigma1)/(2.*MSigma*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS1x1*sw*vev*ySigma1)/(2.*cw*MSigma*cmath.sqrt(2)) + (cw*ee*complex(0,1)*PMNS2x1*vev*ySigma2)/(2.*MSigma*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS2x1*sw*vev*ySigma2)/(2.*cw*MSigma*cmath.sqrt(2)) + (cw*ee*complex(0,1)*PMNS3x1*vev*ySigma3)/(2.*MSigma*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS3x1*sw*vev*ySigma3)/(2.*cw*MSigma*cmath.sqrt(2))',
                  order = {'QED':1})

GC_153 = Coupling(name = 'GC_153',
                  value = '(cw*ee*complex(0,1)*PMNS1x2*vev*ySigma1)/(2.*MSigma*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS1x2*sw*vev*ySigma1)/(2.*cw*MSigma*cmath.sqrt(2)) + (cw*ee*complex(0,1)*PMNS2x2*vev*ySigma2)/(2.*MSigma*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS2x2*sw*vev*ySigma2)/(2.*cw*MSigma*cmath.sqrt(2)) + (cw*ee*complex(0,1)*PMNS3x2*vev*ySigma3)/(2.*MSigma*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS3x2*sw*vev*ySigma3)/(2.*cw*MSigma*cmath.sqrt(2))',
                  order = {'QED':1})

GC_154 = Coupling(name = 'GC_154',
                  value = '(cw*ee*complex(0,1)*PMNS1x3*vev*ySigma1)/(2.*MSigma*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS1x3*sw*vev*ySigma1)/(2.*cw*MSigma*cmath.sqrt(2)) + (cw*ee*complex(0,1)*PMNS2x3*vev*ySigma2)/(2.*MSigma*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS2x3*sw*vev*ySigma2)/(2.*cw*MSigma*cmath.sqrt(2)) + (cw*ee*complex(0,1)*PMNS3x3*vev*ySigma3)/(2.*MSigma*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS3x3*sw*vev*ySigma3)/(2.*cw*MSigma*cmath.sqrt(2))',
                  order = {'QED':1})

GC_155 = Coupling(name = 'GC_155',
                  value = '-yt',
                  order = {'QED':1})

GC_156 = Coupling(name = 'GC_156',
                  value = 'yt',
                  order = {'QED':1})

GC_157 = Coupling(name = 'GC_157',
                  value = '-((complex(0,1)*yt)/cmath.sqrt(2))',
                  order = {'QED':1})

GC_158 = Coupling(name = 'GC_158',
                  value = 'yt/cmath.sqrt(2)',
                  order = {'QED':1})

GC_159 = Coupling(name = 'GC_159',
                  value = '-((MTA**2*ySigma3*complexconjugate(PMNS3x1)*cmath.sqrt(2))/MSigma**2)',
                  order = {'QED':1})

GC_16 = Coupling(name = 'GC_16',
                 value = '(ee*complex(0,1))/sw - (ee*EPS1x1*complex(0,1))/(2.*sw) - (ee*EPS2x2*complex(0,1))/(2.*sw) - (ee*EPS3x3*complex(0,1))/(2.*sw)',
                 order = {'QED':1})

GC_160 = Coupling(name = 'GC_160',
                  value = '(ee*complex(0,1)*complexconjugate(PMNS1x1))/(sw*cmath.sqrt(2)) + (ee*EPS1x1*complex(0,1)*complexconjugate(PMNS1x1))/(2.*sw*cmath.sqrt(2)) + (ee*EPS1x2*complex(0,1)*complexconjugate(PMNS2x1))/(2.*sw*cmath.sqrt(2)) + (ee*EPS1x3*complex(0,1)*complexconjugate(PMNS3x1))/(2.*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_161 = Coupling(name = 'GC_161',
                  value = '(ee*EPS1x2*complex(0,1)*complexconjugate(PMNS1x1))/(2.*sw*cmath.sqrt(2)) + (ee*complex(0,1)*complexconjugate(PMNS2x1))/(sw*cmath.sqrt(2)) + (ee*EPS2x2*complex(0,1)*complexconjugate(PMNS2x1))/(2.*sw*cmath.sqrt(2)) + (ee*EPS2x3*complex(0,1)*complexconjugate(PMNS3x1))/(2.*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_162 = Coupling(name = 'GC_162',
                  value = '(ee*EPS1x3*complex(0,1)*complexconjugate(PMNS1x1))/(2.*sw*cmath.sqrt(2)) + (ee*EPS2x3*complex(0,1)*complexconjugate(PMNS2x1))/(2.*sw*cmath.sqrt(2)) + (ee*complex(0,1)*complexconjugate(PMNS3x1))/(sw*cmath.sqrt(2)) + (ee*EPS3x3*complex(0,1)*complexconjugate(PMNS3x1))/(2.*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_163 = Coupling(name = 'GC_163',
                  value = '-0.5*(cw*ee*complex(0,1)*PMNS1x1*complexconjugate(PMNS1x1))/sw + (cw*ee*EPS1x1*complex(0,1)*PMNS1x1*complexconjugate(PMNS1x1))/(2.*sw) + (cw*ee*EPS1x2*complex(0,1)*PMNS2x1*complexconjugate(PMNS1x1))/(2.*sw) + (cw*ee*EPS1x3*complex(0,1)*PMNS3x1*complexconjugate(PMNS1x1))/(2.*sw) - (ee*complex(0,1)*PMNS1x1*sw*complexconjugate(PMNS1x1))/(2.*cw) + (ee*EPS1x1*complex(0,1)*PMNS1x1*sw*complexconjugate(PMNS1x1))/(2.*cw) + (ee*EPS1x2*complex(0,1)*PMNS2x1*sw*complexconjugate(PMNS1x1))/(2.*cw) + (ee*EPS1x3*complex(0,1)*PMNS3x1*sw*complexconjugate(PMNS1x1))/(2.*cw) + (cw*ee*EPS1x2*complex(0,1)*PMNS1x1*complexconjugate(PMNS2x1))/(2.*sw) - (cw*ee*complex(0,1)*PMNS2x1*complexconjugate(PMNS2x1))/(2.*sw) + (cw*ee*EPS2x2*complex(0,1)*PMNS2x1*complexconjugate(PMNS2x1))/(2.*sw) + (cw*ee*EPS2x3*complex(0,1)*PMNS3x1*complexconjugate(PMNS2x1))/(2.*sw) + (ee*EPS1x2*complex(0,1)*PMNS1x1*sw*complexconjugate(PMNS2x1))/(2.*cw) - (ee*complex(0,1)*PMNS2x1*sw*complexconjugate(PMNS2x1))/(2.*cw) + (ee*EPS2x2*complex(0,1)*PMNS2x1*sw*complexconjugate(PMNS2x1))/(2.*cw) + (ee*EPS2x3*complex(0,1)*PMNS3x1*sw*complexconjugate(PMNS2x1))/(2.*cw) + (cw*ee*EPS1x3*complex(0,1)*PMNS1x1*complexconjugate(PMNS3x1))/(2.*sw) + (cw*ee*EPS2x3*complex(0,1)*PMNS2x1*complexconjugate(PMNS3x1))/(2.*sw) - (cw*ee*complex(0,1)*PMNS3x1*complexconjugate(PMNS3x1))/(2.*sw) + (cw*ee*EPS3x3*complex(0,1)*PMNS3x1*complexconjugate(PMNS3x1))/(2.*sw) + (ee*EPS1x3*complex(0,1)*PMNS1x1*sw*complexconjugate(PMNS3x1))/(2.*cw) + (ee*EPS2x3*complex(0,1)*PMNS2x1*sw*complexconjugate(PMNS3x1))/(2.*cw) - (ee*complex(0,1)*PMNS3x1*sw*complexconjugate(PMNS3x1))/(2.*cw) + (ee*EPS3x3*complex(0,1)*PMNS3x1*sw*complexconjugate(PMNS3x1))/(2.*cw)',
                  order = {'QED':1})

GC_164 = Coupling(name = 'GC_164',
                  value = '(cw*ee*complex(0,1)*PMNS1x2*complexconjugate(PMNS1x1))/(2.*sw) - (cw*ee*EPS1x1*complex(0,1)*PMNS1x2*complexconjugate(PMNS1x1))/(2.*sw) - (cw*ee*EPS1x2*complex(0,1)*PMNS2x2*complexconjugate(PMNS1x1))/(2.*sw) - (cw*ee*EPS1x3*complex(0,1)*PMNS3x2*complexconjugate(PMNS1x1))/(2.*sw) + (ee*complex(0,1)*PMNS1x2*sw*complexconjugate(PMNS1x1))/(2.*cw) - (ee*EPS1x1*complex(0,1)*PMNS1x2*sw*complexconjugate(PMNS1x1))/(2.*cw) - (ee*EPS1x2*complex(0,1)*PMNS2x2*sw*complexconjugate(PMNS1x1))/(2.*cw) - (ee*EPS1x3*complex(0,1)*PMNS3x2*sw*complexconjugate(PMNS1x1))/(2.*cw) - (cw*ee*EPS1x2*complex(0,1)*PMNS1x2*complexconjugate(PMNS2x1))/(2.*sw) + (cw*ee*complex(0,1)*PMNS2x2*complexconjugate(PMNS2x1))/(2.*sw) - (cw*ee*EPS2x2*complex(0,1)*PMNS2x2*complexconjugate(PMNS2x1))/(2.*sw) - (cw*ee*EPS2x3*complex(0,1)*PMNS3x2*complexconjugate(PMNS2x1))/(2.*sw) - (ee*EPS1x2*complex(0,1)*PMNS1x2*sw*complexconjugate(PMNS2x1))/(2.*cw) + (ee*complex(0,1)*PMNS2x2*sw*complexconjugate(PMNS2x1))/(2.*cw) - (ee*EPS2x2*complex(0,1)*PMNS2x2*sw*complexconjugate(PMNS2x1))/(2.*cw) - (ee*EPS2x3*complex(0,1)*PMNS3x2*sw*complexconjugate(PMNS2x1))/(2.*cw) - (cw*ee*EPS1x3*complex(0,1)*PMNS1x2*complexconjugate(PMNS3x1))/(2.*sw) - (cw*ee*EPS2x3*complex(0,1)*PMNS2x2*complexconjugate(PMNS3x1))/(2.*sw) + (cw*ee*complex(0,1)*PMNS3x2*complexconjugate(PMNS3x1))/(2.*sw) - (cw*ee*EPS3x3*complex(0,1)*PMNS3x2*complexconjugate(PMNS3x1))/(2.*sw) - (ee*EPS1x3*complex(0,1)*PMNS1x2*sw*complexconjugate(PMNS3x1))/(2.*cw) - (ee*EPS2x3*complex(0,1)*PMNS2x2*sw*complexconjugate(PMNS3x1))/(2.*cw) + (ee*complex(0,1)*PMNS3x2*sw*complexconjugate(PMNS3x1))/(2.*cw) - (ee*EPS3x3*complex(0,1)*PMNS3x2*sw*complexconjugate(PMNS3x1))/(2.*cw)',
                  order = {'QED':1})

GC_165 = Coupling(name = 'GC_165',
                  value = '(cw*ee*complex(0,1)*PMNS1x3*complexconjugate(PMNS1x1))/(2.*sw) - (cw*ee*EPS1x1*complex(0,1)*PMNS1x3*complexconjugate(PMNS1x1))/(2.*sw) - (cw*ee*EPS1x2*complex(0,1)*PMNS2x3*complexconjugate(PMNS1x1))/(2.*sw) - (cw*ee*EPS1x3*complex(0,1)*PMNS3x3*complexconjugate(PMNS1x1))/(2.*sw) + (ee*complex(0,1)*PMNS1x3*sw*complexconjugate(PMNS1x1))/(2.*cw) - (ee*EPS1x1*complex(0,1)*PMNS1x3*sw*complexconjugate(PMNS1x1))/(2.*cw) - (ee*EPS1x2*complex(0,1)*PMNS2x3*sw*complexconjugate(PMNS1x1))/(2.*cw) - (ee*EPS1x3*complex(0,1)*PMNS3x3*sw*complexconjugate(PMNS1x1))/(2.*cw) - (cw*ee*EPS1x2*complex(0,1)*PMNS1x3*complexconjugate(PMNS2x1))/(2.*sw) + (cw*ee*complex(0,1)*PMNS2x3*complexconjugate(PMNS2x1))/(2.*sw) - (cw*ee*EPS2x2*complex(0,1)*PMNS2x3*complexconjugate(PMNS2x1))/(2.*sw) - (cw*ee*EPS2x3*complex(0,1)*PMNS3x3*complexconjugate(PMNS2x1))/(2.*sw) - (ee*EPS1x2*complex(0,1)*PMNS1x3*sw*complexconjugate(PMNS2x1))/(2.*cw) + (ee*complex(0,1)*PMNS2x3*sw*complexconjugate(PMNS2x1))/(2.*cw) - (ee*EPS2x2*complex(0,1)*PMNS2x3*sw*complexconjugate(PMNS2x1))/(2.*cw) - (ee*EPS2x3*complex(0,1)*PMNS3x3*sw*complexconjugate(PMNS2x1))/(2.*cw) - (cw*ee*EPS1x3*complex(0,1)*PMNS1x3*complexconjugate(PMNS3x1))/(2.*sw) - (cw*ee*EPS2x3*complex(0,1)*PMNS2x3*complexconjugate(PMNS3x1))/(2.*sw) + (cw*ee*complex(0,1)*PMNS3x3*complexconjugate(PMNS3x1))/(2.*sw) - (cw*ee*EPS3x3*complex(0,1)*PMNS3x3*complexconjugate(PMNS3x1))/(2.*sw) - (ee*EPS1x3*complex(0,1)*PMNS1x3*sw*complexconjugate(PMNS3x1))/(2.*cw) - (ee*EPS2x3*complex(0,1)*PMNS2x3*sw*complexconjugate(PMNS3x1))/(2.*cw) + (ee*complex(0,1)*PMNS3x3*sw*complexconjugate(PMNS3x1))/(2.*cw) - (ee*EPS3x3*complex(0,1)*PMNS3x3*sw*complexconjugate(PMNS3x1))/(2.*cw)',
                  order = {'QED':1})

GC_166 = Coupling(name = 'GC_166',
                  value = '(EPS1x1*MSigma*complexconjugate(PMNS1x1)*cmath.sqrt(2))/vev + (EPS1x2*MSigma*complexconjugate(PMNS2x1)*cmath.sqrt(2))/vev + (EPS1x3*MSigma*complexconjugate(PMNS3x1)*cmath.sqrt(2))/vev',
                  order = {'QED':1})

GC_167 = Coupling(name = 'GC_167',
                  value = '(EPS1x2*MSigma*complexconjugate(PMNS1x1)*cmath.sqrt(2))/vev + (EPS2x2*MSigma*complexconjugate(PMNS2x1)*cmath.sqrt(2))/vev + (EPS2x3*MSigma*complexconjugate(PMNS3x1)*cmath.sqrt(2))/vev',
                  order = {'QED':1})

GC_168 = Coupling(name = 'GC_168',
                  value = '(EPS1x3*MSigma*complexconjugate(PMNS1x1)*cmath.sqrt(2))/vev + (EPS2x3*MSigma*complexconjugate(PMNS2x1)*cmath.sqrt(2))/vev + (EPS3x3*MSigma*complexconjugate(PMNS3x1)*cmath.sqrt(2))/vev',
                  order = {'QED':1})

GC_169 = Coupling(name = 'GC_169',
                  value = '(EPS1x3*MTA*complexconjugate(PMNS1x1))/(vev*cmath.sqrt(2)) + (EPS2x3*MTA*complexconjugate(PMNS2x1))/(vev*cmath.sqrt(2)) + (EPS3x3*MTA*complexconjugate(PMNS3x1))/(vev*cmath.sqrt(2)) - (MTA*complexconjugate(PMNS3x1)*cmath.sqrt(2))/vev',
                  order = {'QED':1})

GC_17 = Coupling(name = 'GC_17',
                 value = '(ee*complex(0,1)*PMNS1x1)/(sw*cmath.sqrt(2)) + (ee*EPS1x1*complex(0,1)*PMNS1x1)/(2.*sw*cmath.sqrt(2)) + (ee*EPS1x2*complex(0,1)*PMNS2x1)/(2.*sw*cmath.sqrt(2)) + (ee*EPS1x3*complex(0,1)*PMNS3x1)/(2.*sw*cmath.sqrt(2))',
                 order = {'QED':1})

GC_170 = Coupling(name = 'GC_170',
                  value = '(EPS1x1*ySigma1*complexconjugate(PMNS1x1))/cmath.sqrt(2) + (EPS1x2*ySigma2*complexconjugate(PMNS1x1))/cmath.sqrt(2) + (EPS1x3*ySigma3*complexconjugate(PMNS1x1))/cmath.sqrt(2) + (EPS1x2*ySigma1*complexconjugate(PMNS2x1))/cmath.sqrt(2) + (EPS2x2*ySigma2*complexconjugate(PMNS2x1))/cmath.sqrt(2) + (EPS2x3*ySigma3*complexconjugate(PMNS2x1))/cmath.sqrt(2) + (EPS1x3*ySigma1*complexconjugate(PMNS3x1))/cmath.sqrt(2) + (EPS2x3*ySigma2*complexconjugate(PMNS3x1))/cmath.sqrt(2) + (EPS3x3*ySigma3*complexconjugate(PMNS3x1))/cmath.sqrt(2) - ySigma1*complexconjugate(PMNS1x1)*cmath.sqrt(2) - ySigma2*complexconjugate(PMNS2x1)*cmath.sqrt(2) - ySigma3*complexconjugate(PMNS3x1)*cmath.sqrt(2)',
                  order = {'QED':1})

GC_171 = Coupling(name = 'GC_171',
                  value = '-((complex(0,1)*ySigma1*complexconjugate(PMNS1x1))/cmath.sqrt(2)) + (3*EPS2x2*complex(0,1)*ySigma1*complexconjugate(PMNS1x1))/(2.*cmath.sqrt(2)) + (3*EPS3x3*complex(0,1)*ySigma1*complexconjugate(PMNS1x1))/(2.*cmath.sqrt(2)) + (EPS1x2*complex(0,1)*ySigma2*complexconjugate(PMNS1x1))/(2.*cmath.sqrt(2)) + (EPS1x3*complex(0,1)*ySigma3*complexconjugate(PMNS1x1))/(2.*cmath.sqrt(2)) + (EPS1x2*complex(0,1)*ySigma1*complexconjugate(PMNS2x1))/(2.*cmath.sqrt(2)) - (complex(0,1)*ySigma2*complexconjugate(PMNS2x1))/cmath.sqrt(2) + (3*EPS1x1*complex(0,1)*ySigma2*complexconjugate(PMNS2x1))/(2.*cmath.sqrt(2)) + (3*EPS3x3*complex(0,1)*ySigma2*complexconjugate(PMNS2x1))/(2.*cmath.sqrt(2)) + (EPS2x3*complex(0,1)*ySigma3*complexconjugate(PMNS2x1))/(2.*cmath.sqrt(2)) + (EPS1x3*complex(0,1)*ySigma1*complexconjugate(PMNS3x1))/(2.*cmath.sqrt(2)) + (EPS2x3*complex(0,1)*ySigma2*complexconjugate(PMNS3x1))/(2.*cmath.sqrt(2)) - (complex(0,1)*ySigma3*complexconjugate(PMNS3x1))/cmath.sqrt(2) + (3*EPS1x1*complex(0,1)*ySigma3*complexconjugate(PMNS3x1))/(2.*cmath.sqrt(2)) + (3*EPS2x2*complex(0,1)*ySigma3*complexconjugate(PMNS3x1))/(2.*cmath.sqrt(2)) + EPS1x1*complex(0,1)*ySigma1*complexconjugate(PMNS1x1)*cmath.sqrt(2) + EPS2x2*complex(0,1)*ySigma2*complexconjugate(PMNS2x1)*cmath.sqrt(2) + EPS3x3*complex(0,1)*ySigma3*complexconjugate(PMNS3x1)*cmath.sqrt(2)',
                  order = {'QED':1})

GC_172 = Coupling(name = 'GC_172',
                  value = '-((ySigma1*complexconjugate(PMNS1x1))/cmath.sqrt(2)) + (3*EPS2x2*ySigma1*complexconjugate(PMNS1x1))/(2.*cmath.sqrt(2)) + (3*EPS3x3*ySigma1*complexconjugate(PMNS1x1))/(2.*cmath.sqrt(2)) + (EPS1x2*ySigma2*complexconjugate(PMNS1x1))/(2.*cmath.sqrt(2)) + (EPS1x3*ySigma3*complexconjugate(PMNS1x1))/(2.*cmath.sqrt(2)) + (EPS1x2*ySigma1*complexconjugate(PMNS2x1))/(2.*cmath.sqrt(2)) - (ySigma2*complexconjugate(PMNS2x1))/cmath.sqrt(2) + (3*EPS1x1*ySigma2*complexconjugate(PMNS2x1))/(2.*cmath.sqrt(2)) + (3*EPS3x3*ySigma2*complexconjugate(PMNS2x1))/(2.*cmath.sqrt(2)) + (EPS2x3*ySigma3*complexconjugate(PMNS2x1))/(2.*cmath.sqrt(2)) + (EPS1x3*ySigma1*complexconjugate(PMNS3x1))/(2.*cmath.sqrt(2)) + (EPS2x3*ySigma2*complexconjugate(PMNS3x1))/(2.*cmath.sqrt(2)) - (ySigma3*complexconjugate(PMNS3x1))/cmath.sqrt(2) + (3*EPS1x1*ySigma3*complexconjugate(PMNS3x1))/(2.*cmath.sqrt(2)) + (3*EPS2x2*ySigma3*complexconjugate(PMNS3x1))/(2.*cmath.sqrt(2)) + EPS1x1*ySigma1*complexconjugate(PMNS1x1)*cmath.sqrt(2) + EPS2x2*ySigma2*complexconjugate(PMNS2x1)*cmath.sqrt(2) + EPS3x3*ySigma3*complexconjugate(PMNS3x1)*cmath.sqrt(2)',
                  order = {'QED':1})

GC_173 = Coupling(name = 'GC_173',
                  value = '-((ee*complex(0,1)*vev*ySigma1*complexconjugate(PMNS1x1))/(MSigma*sw*cmath.sqrt(2))) - (ee*complex(0,1)*vev*ySigma2*complexconjugate(PMNS2x1))/(MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*vev*ySigma3*complexconjugate(PMNS3x1))/(MSigma*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_174 = Coupling(name = 'GC_174',
                  value = '-0.5*(cw*ee*complex(0,1)*vev*ySigma1*complexconjugate(PMNS1x1))/(MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*sw*vev*ySigma1*complexconjugate(PMNS1x1))/(2.*cw*MSigma*cmath.sqrt(2)) - (cw*ee*complex(0,1)*vev*ySigma2*complexconjugate(PMNS2x1))/(2.*MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*sw*vev*ySigma2*complexconjugate(PMNS2x1))/(2.*cw*MSigma*cmath.sqrt(2)) - (cw*ee*complex(0,1)*vev*ySigma3*complexconjugate(PMNS3x1))/(2.*MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*sw*vev*ySigma3*complexconjugate(PMNS3x1))/(2.*cw*MSigma*cmath.sqrt(2))',
                  order = {'QED':1})

GC_175 = Coupling(name = 'GC_175',
                  value = '(2*EPS1x1*complex(0,1)*MSigma*complexconjugate(PMNS1x1)**2)/vev + (4*EPS1x2*complex(0,1)*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS2x1))/vev + (2*EPS2x2*complex(0,1)*MSigma*complexconjugate(PMNS2x1)**2)/vev + (4*EPS1x3*complex(0,1)*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS3x1))/vev + (4*EPS2x3*complex(0,1)*MSigma*complexconjugate(PMNS2x1)*complexconjugate(PMNS3x1))/vev + (2*EPS3x3*complex(0,1)*MSigma*complexconjugate(PMNS3x1)**2)/vev',
                  order = {'QED':1})

GC_176 = Coupling(name = 'GC_176',
                  value = '(2*EPS1x1*MSigma*complexconjugate(PMNS1x1)**2)/vev + (4*EPS1x2*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS2x1))/vev + (2*EPS2x2*MSigma*complexconjugate(PMNS2x1)**2)/vev + (4*EPS1x3*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS3x1))/vev + (4*EPS2x3*MSigma*complexconjugate(PMNS2x1)*complexconjugate(PMNS3x1))/vev + (2*EPS3x3*MSigma*complexconjugate(PMNS3x1)**2)/vev',
                  order = {'QED':1})

GC_177 = Coupling(name = 'GC_177',
                  value = '-((MTA**2*ySigma3*complexconjugate(PMNS3x2)*cmath.sqrt(2))/MSigma**2)',
                  order = {'QED':1})

GC_178 = Coupling(name = 'GC_178',
                  value = '(ee*complex(0,1)*complexconjugate(PMNS1x2))/(sw*cmath.sqrt(2)) + (ee*EPS1x1*complex(0,1)*complexconjugate(PMNS1x2))/(2.*sw*cmath.sqrt(2)) + (ee*EPS1x2*complex(0,1)*complexconjugate(PMNS2x2))/(2.*sw*cmath.sqrt(2)) + (ee*EPS1x3*complex(0,1)*complexconjugate(PMNS3x2))/(2.*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_179 = Coupling(name = 'GC_179',
                  value = '(ee*EPS1x2*complex(0,1)*complexconjugate(PMNS1x2))/(2.*sw*cmath.sqrt(2)) + (ee*complex(0,1)*complexconjugate(PMNS2x2))/(sw*cmath.sqrt(2)) + (ee*EPS2x2*complex(0,1)*complexconjugate(PMNS2x2))/(2.*sw*cmath.sqrt(2)) + (ee*EPS2x3*complex(0,1)*complexconjugate(PMNS3x2))/(2.*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_18 = Coupling(name = 'GC_18',
                 value = '(ee*EPS1x2*complex(0,1)*PMNS1x1)/(2.*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS2x1)/(sw*cmath.sqrt(2)) + (ee*EPS2x2*complex(0,1)*PMNS2x1)/(2.*sw*cmath.sqrt(2)) + (ee*EPS2x3*complex(0,1)*PMNS3x1)/(2.*sw*cmath.sqrt(2))',
                 order = {'QED':1})

GC_180 = Coupling(name = 'GC_180',
                  value = '(ee*EPS1x3*complex(0,1)*complexconjugate(PMNS1x2))/(2.*sw*cmath.sqrt(2)) + (ee*EPS2x3*complex(0,1)*complexconjugate(PMNS2x2))/(2.*sw*cmath.sqrt(2)) + (ee*complex(0,1)*complexconjugate(PMNS3x2))/(sw*cmath.sqrt(2)) + (ee*EPS3x3*complex(0,1)*complexconjugate(PMNS3x2))/(2.*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_181 = Coupling(name = 'GC_181',
                  value = '-0.5*(cw*ee*complex(0,1)*PMNS1x1*complexconjugate(PMNS1x2))/sw + (cw*ee*EPS1x1*complex(0,1)*PMNS1x1*complexconjugate(PMNS1x2))/(2.*sw) + (cw*ee*EPS1x2*complex(0,1)*PMNS2x1*complexconjugate(PMNS1x2))/(2.*sw) + (cw*ee*EPS1x3*complex(0,1)*PMNS3x1*complexconjugate(PMNS1x2))/(2.*sw) - (ee*complex(0,1)*PMNS1x1*sw*complexconjugate(PMNS1x2))/(2.*cw) + (ee*EPS1x1*complex(0,1)*PMNS1x1*sw*complexconjugate(PMNS1x2))/(2.*cw) + (ee*EPS1x2*complex(0,1)*PMNS2x1*sw*complexconjugate(PMNS1x2))/(2.*cw) + (ee*EPS1x3*complex(0,1)*PMNS3x1*sw*complexconjugate(PMNS1x2))/(2.*cw) + (cw*ee*EPS1x2*complex(0,1)*PMNS1x1*complexconjugate(PMNS2x2))/(2.*sw) - (cw*ee*complex(0,1)*PMNS2x1*complexconjugate(PMNS2x2))/(2.*sw) + (cw*ee*EPS2x2*complex(0,1)*PMNS2x1*complexconjugate(PMNS2x2))/(2.*sw) + (cw*ee*EPS2x3*complex(0,1)*PMNS3x1*complexconjugate(PMNS2x2))/(2.*sw) + (ee*EPS1x2*complex(0,1)*PMNS1x1*sw*complexconjugate(PMNS2x2))/(2.*cw) - (ee*complex(0,1)*PMNS2x1*sw*complexconjugate(PMNS2x2))/(2.*cw) + (ee*EPS2x2*complex(0,1)*PMNS2x1*sw*complexconjugate(PMNS2x2))/(2.*cw) + (ee*EPS2x3*complex(0,1)*PMNS3x1*sw*complexconjugate(PMNS2x2))/(2.*cw) + (cw*ee*EPS1x3*complex(0,1)*PMNS1x1*complexconjugate(PMNS3x2))/(2.*sw) + (cw*ee*EPS2x3*complex(0,1)*PMNS2x1*complexconjugate(PMNS3x2))/(2.*sw) - (cw*ee*complex(0,1)*PMNS3x1*complexconjugate(PMNS3x2))/(2.*sw) + (cw*ee*EPS3x3*complex(0,1)*PMNS3x1*complexconjugate(PMNS3x2))/(2.*sw) + (ee*EPS1x3*complex(0,1)*PMNS1x1*sw*complexconjugate(PMNS3x2))/(2.*cw) + (ee*EPS2x3*complex(0,1)*PMNS2x1*sw*complexconjugate(PMNS3x2))/(2.*cw) - (ee*complex(0,1)*PMNS3x1*sw*complexconjugate(PMNS3x2))/(2.*cw) + (ee*EPS3x3*complex(0,1)*PMNS3x1*sw*complexconjugate(PMNS3x2))/(2.*cw)',
                  order = {'QED':1})

GC_182 = Coupling(name = 'GC_182',
                  value = '-0.5*(cw*ee*complex(0,1)*PMNS1x2*complexconjugate(PMNS1x2))/sw + (cw*ee*EPS1x1*complex(0,1)*PMNS1x2*complexconjugate(PMNS1x2))/(2.*sw) + (cw*ee*EPS1x2*complex(0,1)*PMNS2x2*complexconjugate(PMNS1x2))/(2.*sw) + (cw*ee*EPS1x3*complex(0,1)*PMNS3x2*complexconjugate(PMNS1x2))/(2.*sw) - (ee*complex(0,1)*PMNS1x2*sw*complexconjugate(PMNS1x2))/(2.*cw) + (ee*EPS1x1*complex(0,1)*PMNS1x2*sw*complexconjugate(PMNS1x2))/(2.*cw) + (ee*EPS1x2*complex(0,1)*PMNS2x2*sw*complexconjugate(PMNS1x2))/(2.*cw) + (ee*EPS1x3*complex(0,1)*PMNS3x2*sw*complexconjugate(PMNS1x2))/(2.*cw) + (cw*ee*EPS1x2*complex(0,1)*PMNS1x2*complexconjugate(PMNS2x2))/(2.*sw) - (cw*ee*complex(0,1)*PMNS2x2*complexconjugate(PMNS2x2))/(2.*sw) + (cw*ee*EPS2x2*complex(0,1)*PMNS2x2*complexconjugate(PMNS2x2))/(2.*sw) + (cw*ee*EPS2x3*complex(0,1)*PMNS3x2*complexconjugate(PMNS2x2))/(2.*sw) + (ee*EPS1x2*complex(0,1)*PMNS1x2*sw*complexconjugate(PMNS2x2))/(2.*cw) - (ee*complex(0,1)*PMNS2x2*sw*complexconjugate(PMNS2x2))/(2.*cw) + (ee*EPS2x2*complex(0,1)*PMNS2x2*sw*complexconjugate(PMNS2x2))/(2.*cw) + (ee*EPS2x3*complex(0,1)*PMNS3x2*sw*complexconjugate(PMNS2x2))/(2.*cw) + (cw*ee*EPS1x3*complex(0,1)*PMNS1x2*complexconjugate(PMNS3x2))/(2.*sw) + (cw*ee*EPS2x3*complex(0,1)*PMNS2x2*complexconjugate(PMNS3x2))/(2.*sw) - (cw*ee*complex(0,1)*PMNS3x2*complexconjugate(PMNS3x2))/(2.*sw) + (cw*ee*EPS3x3*complex(0,1)*PMNS3x2*complexconjugate(PMNS3x2))/(2.*sw) + (ee*EPS1x3*complex(0,1)*PMNS1x2*sw*complexconjugate(PMNS3x2))/(2.*cw) + (ee*EPS2x3*complex(0,1)*PMNS2x2*sw*complexconjugate(PMNS3x2))/(2.*cw) - (ee*complex(0,1)*PMNS3x2*sw*complexconjugate(PMNS3x2))/(2.*cw) + (ee*EPS3x3*complex(0,1)*PMNS3x2*sw*complexconjugate(PMNS3x2))/(2.*cw)',
                  order = {'QED':1})

GC_183 = Coupling(name = 'GC_183',
                  value = '(cw*ee*complex(0,1)*PMNS1x3*complexconjugate(PMNS1x2))/(2.*sw) - (cw*ee*EPS1x1*complex(0,1)*PMNS1x3*complexconjugate(PMNS1x2))/(2.*sw) - (cw*ee*EPS1x2*complex(0,1)*PMNS2x3*complexconjugate(PMNS1x2))/(2.*sw) - (cw*ee*EPS1x3*complex(0,1)*PMNS3x3*complexconjugate(PMNS1x2))/(2.*sw) + (ee*complex(0,1)*PMNS1x3*sw*complexconjugate(PMNS1x2))/(2.*cw) - (ee*EPS1x1*complex(0,1)*PMNS1x3*sw*complexconjugate(PMNS1x2))/(2.*cw) - (ee*EPS1x2*complex(0,1)*PMNS2x3*sw*complexconjugate(PMNS1x2))/(2.*cw) - (ee*EPS1x3*complex(0,1)*PMNS3x3*sw*complexconjugate(PMNS1x2))/(2.*cw) - (cw*ee*EPS1x2*complex(0,1)*PMNS1x3*complexconjugate(PMNS2x2))/(2.*sw) + (cw*ee*complex(0,1)*PMNS2x3*complexconjugate(PMNS2x2))/(2.*sw) - (cw*ee*EPS2x2*complex(0,1)*PMNS2x3*complexconjugate(PMNS2x2))/(2.*sw) - (cw*ee*EPS2x3*complex(0,1)*PMNS3x3*complexconjugate(PMNS2x2))/(2.*sw) - (ee*EPS1x2*complex(0,1)*PMNS1x3*sw*complexconjugate(PMNS2x2))/(2.*cw) + (ee*complex(0,1)*PMNS2x3*sw*complexconjugate(PMNS2x2))/(2.*cw) - (ee*EPS2x2*complex(0,1)*PMNS2x3*sw*complexconjugate(PMNS2x2))/(2.*cw) - (ee*EPS2x3*complex(0,1)*PMNS3x3*sw*complexconjugate(PMNS2x2))/(2.*cw) - (cw*ee*EPS1x3*complex(0,1)*PMNS1x3*complexconjugate(PMNS3x2))/(2.*sw) - (cw*ee*EPS2x3*complex(0,1)*PMNS2x3*complexconjugate(PMNS3x2))/(2.*sw) + (cw*ee*complex(0,1)*PMNS3x3*complexconjugate(PMNS3x2))/(2.*sw) - (cw*ee*EPS3x3*complex(0,1)*PMNS3x3*complexconjugate(PMNS3x2))/(2.*sw) - (ee*EPS1x3*complex(0,1)*PMNS1x3*sw*complexconjugate(PMNS3x2))/(2.*cw) - (ee*EPS2x3*complex(0,1)*PMNS2x3*sw*complexconjugate(PMNS3x2))/(2.*cw) + (ee*complex(0,1)*PMNS3x3*sw*complexconjugate(PMNS3x2))/(2.*cw) - (ee*EPS3x3*complex(0,1)*PMNS3x3*sw*complexconjugate(PMNS3x2))/(2.*cw)',
                  order = {'QED':1})

GC_184 = Coupling(name = 'GC_184',
                  value = '(EPS1x1*MSigma*complexconjugate(PMNS1x2)*cmath.sqrt(2))/vev + (EPS1x2*MSigma*complexconjugate(PMNS2x2)*cmath.sqrt(2))/vev + (EPS1x3*MSigma*complexconjugate(PMNS3x2)*cmath.sqrt(2))/vev',
                  order = {'QED':1})

GC_185 = Coupling(name = 'GC_185',
                  value = '(EPS1x2*MSigma*complexconjugate(PMNS1x2)*cmath.sqrt(2))/vev + (EPS2x2*MSigma*complexconjugate(PMNS2x2)*cmath.sqrt(2))/vev + (EPS2x3*MSigma*complexconjugate(PMNS3x2)*cmath.sqrt(2))/vev',
                  order = {'QED':1})

GC_186 = Coupling(name = 'GC_186',
                  value = '(EPS1x3*MSigma*complexconjugate(PMNS1x2)*cmath.sqrt(2))/vev + (EPS2x3*MSigma*complexconjugate(PMNS2x2)*cmath.sqrt(2))/vev + (EPS3x3*MSigma*complexconjugate(PMNS3x2)*cmath.sqrt(2))/vev',
                  order = {'QED':1})

GC_187 = Coupling(name = 'GC_187',
                  value = '(EPS1x3*MTA*complexconjugate(PMNS1x2))/(vev*cmath.sqrt(2)) + (EPS2x3*MTA*complexconjugate(PMNS2x2))/(vev*cmath.sqrt(2)) + (EPS3x3*MTA*complexconjugate(PMNS3x2))/(vev*cmath.sqrt(2)) - (MTA*complexconjugate(PMNS3x2)*cmath.sqrt(2))/vev',
                  order = {'QED':1})

GC_188 = Coupling(name = 'GC_188',
                  value = '(EPS1x1*ySigma1*complexconjugate(PMNS1x2))/cmath.sqrt(2) + (EPS1x2*ySigma2*complexconjugate(PMNS1x2))/cmath.sqrt(2) + (EPS1x3*ySigma3*complexconjugate(PMNS1x2))/cmath.sqrt(2) + (EPS1x2*ySigma1*complexconjugate(PMNS2x2))/cmath.sqrt(2) + (EPS2x2*ySigma2*complexconjugate(PMNS2x2))/cmath.sqrt(2) + (EPS2x3*ySigma3*complexconjugate(PMNS2x2))/cmath.sqrt(2) + (EPS1x3*ySigma1*complexconjugate(PMNS3x2))/cmath.sqrt(2) + (EPS2x3*ySigma2*complexconjugate(PMNS3x2))/cmath.sqrt(2) + (EPS3x3*ySigma3*complexconjugate(PMNS3x2))/cmath.sqrt(2) - ySigma1*complexconjugate(PMNS1x2)*cmath.sqrt(2) - ySigma2*complexconjugate(PMNS2x2)*cmath.sqrt(2) - ySigma3*complexconjugate(PMNS3x2)*cmath.sqrt(2)',
                  order = {'QED':1})

GC_189 = Coupling(name = 'GC_189',
                  value = '-((complex(0,1)*ySigma1*complexconjugate(PMNS1x2))/cmath.sqrt(2)) + (3*EPS2x2*complex(0,1)*ySigma1*complexconjugate(PMNS1x2))/(2.*cmath.sqrt(2)) + (3*EPS3x3*complex(0,1)*ySigma1*complexconjugate(PMNS1x2))/(2.*cmath.sqrt(2)) + (EPS1x2*complex(0,1)*ySigma2*complexconjugate(PMNS1x2))/(2.*cmath.sqrt(2)) + (EPS1x3*complex(0,1)*ySigma3*complexconjugate(PMNS1x2))/(2.*cmath.sqrt(2)) + (EPS1x2*complex(0,1)*ySigma1*complexconjugate(PMNS2x2))/(2.*cmath.sqrt(2)) - (complex(0,1)*ySigma2*complexconjugate(PMNS2x2))/cmath.sqrt(2) + (3*EPS1x1*complex(0,1)*ySigma2*complexconjugate(PMNS2x2))/(2.*cmath.sqrt(2)) + (3*EPS3x3*complex(0,1)*ySigma2*complexconjugate(PMNS2x2))/(2.*cmath.sqrt(2)) + (EPS2x3*complex(0,1)*ySigma3*complexconjugate(PMNS2x2))/(2.*cmath.sqrt(2)) + (EPS1x3*complex(0,1)*ySigma1*complexconjugate(PMNS3x2))/(2.*cmath.sqrt(2)) + (EPS2x3*complex(0,1)*ySigma2*complexconjugate(PMNS3x2))/(2.*cmath.sqrt(2)) - (complex(0,1)*ySigma3*complexconjugate(PMNS3x2))/cmath.sqrt(2) + (3*EPS1x1*complex(0,1)*ySigma3*complexconjugate(PMNS3x2))/(2.*cmath.sqrt(2)) + (3*EPS2x2*complex(0,1)*ySigma3*complexconjugate(PMNS3x2))/(2.*cmath.sqrt(2)) + EPS1x1*complex(0,1)*ySigma1*complexconjugate(PMNS1x2)*cmath.sqrt(2) + EPS2x2*complex(0,1)*ySigma2*complexconjugate(PMNS2x2)*cmath.sqrt(2) + EPS3x3*complex(0,1)*ySigma3*complexconjugate(PMNS3x2)*cmath.sqrt(2)',
                  order = {'QED':1})

GC_19 = Coupling(name = 'GC_19',
                 value = '(ee*EPS1x3*complex(0,1)*PMNS1x1)/(2.*sw*cmath.sqrt(2)) + (ee*EPS2x3*complex(0,1)*PMNS2x1)/(2.*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS3x1)/(sw*cmath.sqrt(2)) + (ee*EPS3x3*complex(0,1)*PMNS3x1)/(2.*sw*cmath.sqrt(2))',
                 order = {'QED':1})

GC_190 = Coupling(name = 'GC_190',
                  value = '-((ySigma1*complexconjugate(PMNS1x2))/cmath.sqrt(2)) + (3*EPS2x2*ySigma1*complexconjugate(PMNS1x2))/(2.*cmath.sqrt(2)) + (3*EPS3x3*ySigma1*complexconjugate(PMNS1x2))/(2.*cmath.sqrt(2)) + (EPS1x2*ySigma2*complexconjugate(PMNS1x2))/(2.*cmath.sqrt(2)) + (EPS1x3*ySigma3*complexconjugate(PMNS1x2))/(2.*cmath.sqrt(2)) + (EPS1x2*ySigma1*complexconjugate(PMNS2x2))/(2.*cmath.sqrt(2)) - (ySigma2*complexconjugate(PMNS2x2))/cmath.sqrt(2) + (3*EPS1x1*ySigma2*complexconjugate(PMNS2x2))/(2.*cmath.sqrt(2)) + (3*EPS3x3*ySigma2*complexconjugate(PMNS2x2))/(2.*cmath.sqrt(2)) + (EPS2x3*ySigma3*complexconjugate(PMNS2x2))/(2.*cmath.sqrt(2)) + (EPS1x3*ySigma1*complexconjugate(PMNS3x2))/(2.*cmath.sqrt(2)) + (EPS2x3*ySigma2*complexconjugate(PMNS3x2))/(2.*cmath.sqrt(2)) - (ySigma3*complexconjugate(PMNS3x2))/cmath.sqrt(2) + (3*EPS1x1*ySigma3*complexconjugate(PMNS3x2))/(2.*cmath.sqrt(2)) + (3*EPS2x2*ySigma3*complexconjugate(PMNS3x2))/(2.*cmath.sqrt(2)) + EPS1x1*ySigma1*complexconjugate(PMNS1x2)*cmath.sqrt(2) + EPS2x2*ySigma2*complexconjugate(PMNS2x2)*cmath.sqrt(2) + EPS3x3*ySigma3*complexconjugate(PMNS3x2)*cmath.sqrt(2)',
                  order = {'QED':1})

GC_191 = Coupling(name = 'GC_191',
                  value = '-((ee*complex(0,1)*vev*ySigma1*complexconjugate(PMNS1x2))/(MSigma*sw*cmath.sqrt(2))) - (ee*complex(0,1)*vev*ySigma2*complexconjugate(PMNS2x2))/(MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*vev*ySigma3*complexconjugate(PMNS3x2))/(MSigma*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_192 = Coupling(name = 'GC_192',
                  value = '-0.5*(cw*ee*complex(0,1)*vev*ySigma1*complexconjugate(PMNS1x2))/(MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*sw*vev*ySigma1*complexconjugate(PMNS1x2))/(2.*cw*MSigma*cmath.sqrt(2)) - (cw*ee*complex(0,1)*vev*ySigma2*complexconjugate(PMNS2x2))/(2.*MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*sw*vev*ySigma2*complexconjugate(PMNS2x2))/(2.*cw*MSigma*cmath.sqrt(2)) - (cw*ee*complex(0,1)*vev*ySigma3*complexconjugate(PMNS3x2))/(2.*MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*sw*vev*ySigma3*complexconjugate(PMNS3x2))/(2.*cw*MSigma*cmath.sqrt(2))',
                  order = {'QED':1})

GC_193 = Coupling(name = 'GC_193',
                  value = '(2*EPS1x1*complex(0,1)*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS1x2))/vev + (2*EPS1x2*complex(0,1)*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS2x1))/vev + (2*EPS1x2*complex(0,1)*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS2x2))/vev + (2*EPS2x2*complex(0,1)*MSigma*complexconjugate(PMNS2x1)*complexconjugate(PMNS2x2))/vev + (2*EPS1x3*complex(0,1)*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS3x1))/vev + (2*EPS2x3*complex(0,1)*MSigma*complexconjugate(PMNS2x2)*complexconjugate(PMNS3x1))/vev + (2*EPS1x3*complex(0,1)*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS3x2))/vev + (2*EPS2x3*complex(0,1)*MSigma*complexconjugate(PMNS2x1)*complexconjugate(PMNS3x2))/vev + (2*EPS3x3*complex(0,1)*MSigma*complexconjugate(PMNS3x1)*complexconjugate(PMNS3x2))/vev',
                  order = {'QED':1})

GC_194 = Coupling(name = 'GC_194',
                  value = '(2*EPS1x1*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS1x2))/vev + (2*EPS1x2*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS2x1))/vev + (2*EPS1x2*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS2x2))/vev + (2*EPS2x2*MSigma*complexconjugate(PMNS2x1)*complexconjugate(PMNS2x2))/vev + (2*EPS1x3*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS3x1))/vev + (2*EPS2x3*MSigma*complexconjugate(PMNS2x2)*complexconjugate(PMNS3x1))/vev + (2*EPS1x3*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS3x2))/vev + (2*EPS2x3*MSigma*complexconjugate(PMNS2x1)*complexconjugate(PMNS3x2))/vev + (2*EPS3x3*MSigma*complexconjugate(PMNS3x1)*complexconjugate(PMNS3x2))/vev',
                  order = {'QED':1})

GC_195 = Coupling(name = 'GC_195',
                  value = '(2*EPS1x1*complex(0,1)*MSigma*complexconjugate(PMNS1x2)**2)/vev + (4*EPS1x2*complex(0,1)*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS2x2))/vev + (2*EPS2x2*complex(0,1)*MSigma*complexconjugate(PMNS2x2)**2)/vev + (4*EPS1x3*complex(0,1)*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS3x2))/vev + (4*EPS2x3*complex(0,1)*MSigma*complexconjugate(PMNS2x2)*complexconjugate(PMNS3x2))/vev + (2*EPS3x3*complex(0,1)*MSigma*complexconjugate(PMNS3x2)**2)/vev',
                  order = {'QED':1})

GC_196 = Coupling(name = 'GC_196',
                  value = '(2*EPS1x1*MSigma*complexconjugate(PMNS1x2)**2)/vev + (4*EPS1x2*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS2x2))/vev + (2*EPS2x2*MSigma*complexconjugate(PMNS2x2)**2)/vev + (4*EPS1x3*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS3x2))/vev + (4*EPS2x3*MSigma*complexconjugate(PMNS2x2)*complexconjugate(PMNS3x2))/vev + (2*EPS3x3*MSigma*complexconjugate(PMNS3x2)**2)/vev',
                  order = {'QED':1})

GC_197 = Coupling(name = 'GC_197',
                  value = '-((MTA**2*ySigma3*complexconjugate(PMNS3x3)*cmath.sqrt(2))/MSigma**2)',
                  order = {'QED':1})

GC_198 = Coupling(name = 'GC_198',
                  value = '(ee*complex(0,1)*complexconjugate(PMNS1x3))/(sw*cmath.sqrt(2)) + (ee*EPS1x1*complex(0,1)*complexconjugate(PMNS1x3))/(2.*sw*cmath.sqrt(2)) + (ee*EPS1x2*complex(0,1)*complexconjugate(PMNS2x3))/(2.*sw*cmath.sqrt(2)) + (ee*EPS1x3*complex(0,1)*complexconjugate(PMNS3x3))/(2.*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_199 = Coupling(name = 'GC_199',
                  value = '(ee*EPS1x2*complex(0,1)*complexconjugate(PMNS1x3))/(2.*sw*cmath.sqrt(2)) + (ee*complex(0,1)*complexconjugate(PMNS2x3))/(sw*cmath.sqrt(2)) + (ee*EPS2x2*complex(0,1)*complexconjugate(PMNS2x3))/(2.*sw*cmath.sqrt(2)) + (ee*EPS2x3*complex(0,1)*complexconjugate(PMNS3x3))/(2.*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_2 = Coupling(name = 'GC_2',
                value = '(2*ee*complex(0,1))/3.',
                order = {'QED':1})

GC_20 = Coupling(name = 'GC_20',
                 value = '(ee*complex(0,1)*PMNS1x2)/(sw*cmath.sqrt(2)) + (ee*EPS1x1*complex(0,1)*PMNS1x2)/(2.*sw*cmath.sqrt(2)) + (ee*EPS1x2*complex(0,1)*PMNS2x2)/(2.*sw*cmath.sqrt(2)) + (ee*EPS1x3*complex(0,1)*PMNS3x2)/(2.*sw*cmath.sqrt(2))',
                 order = {'QED':1})

GC_200 = Coupling(name = 'GC_200',
                  value = '(ee*EPS1x3*complex(0,1)*complexconjugate(PMNS1x3))/(2.*sw*cmath.sqrt(2)) + (ee*EPS2x3*complex(0,1)*complexconjugate(PMNS2x3))/(2.*sw*cmath.sqrt(2)) + (ee*complex(0,1)*complexconjugate(PMNS3x3))/(sw*cmath.sqrt(2)) + (ee*EPS3x3*complex(0,1)*complexconjugate(PMNS3x3))/(2.*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_201 = Coupling(name = 'GC_201',
                  value = '-0.5*(cw*ee*complex(0,1)*PMNS1x1*complexconjugate(PMNS1x3))/sw + (cw*ee*EPS1x1*complex(0,1)*PMNS1x1*complexconjugate(PMNS1x3))/(2.*sw) + (cw*ee*EPS1x2*complex(0,1)*PMNS2x1*complexconjugate(PMNS1x3))/(2.*sw) + (cw*ee*EPS1x3*complex(0,1)*PMNS3x1*complexconjugate(PMNS1x3))/(2.*sw) - (ee*complex(0,1)*PMNS1x1*sw*complexconjugate(PMNS1x3))/(2.*cw) + (ee*EPS1x1*complex(0,1)*PMNS1x1*sw*complexconjugate(PMNS1x3))/(2.*cw) + (ee*EPS1x2*complex(0,1)*PMNS2x1*sw*complexconjugate(PMNS1x3))/(2.*cw) + (ee*EPS1x3*complex(0,1)*PMNS3x1*sw*complexconjugate(PMNS1x3))/(2.*cw) + (cw*ee*EPS1x2*complex(0,1)*PMNS1x1*complexconjugate(PMNS2x3))/(2.*sw) - (cw*ee*complex(0,1)*PMNS2x1*complexconjugate(PMNS2x3))/(2.*sw) + (cw*ee*EPS2x2*complex(0,1)*PMNS2x1*complexconjugate(PMNS2x3))/(2.*sw) + (cw*ee*EPS2x3*complex(0,1)*PMNS3x1*complexconjugate(PMNS2x3))/(2.*sw) + (ee*EPS1x2*complex(0,1)*PMNS1x1*sw*complexconjugate(PMNS2x3))/(2.*cw) - (ee*complex(0,1)*PMNS2x1*sw*complexconjugate(PMNS2x3))/(2.*cw) + (ee*EPS2x2*complex(0,1)*PMNS2x1*sw*complexconjugate(PMNS2x3))/(2.*cw) + (ee*EPS2x3*complex(0,1)*PMNS3x1*sw*complexconjugate(PMNS2x3))/(2.*cw) + (cw*ee*EPS1x3*complex(0,1)*PMNS1x1*complexconjugate(PMNS3x3))/(2.*sw) + (cw*ee*EPS2x3*complex(0,1)*PMNS2x1*complexconjugate(PMNS3x3))/(2.*sw) - (cw*ee*complex(0,1)*PMNS3x1*complexconjugate(PMNS3x3))/(2.*sw) + (cw*ee*EPS3x3*complex(0,1)*PMNS3x1*complexconjugate(PMNS3x3))/(2.*sw) + (ee*EPS1x3*complex(0,1)*PMNS1x1*sw*complexconjugate(PMNS3x3))/(2.*cw) + (ee*EPS2x3*complex(0,1)*PMNS2x1*sw*complexconjugate(PMNS3x3))/(2.*cw) - (ee*complex(0,1)*PMNS3x1*sw*complexconjugate(PMNS3x3))/(2.*cw) + (ee*EPS3x3*complex(0,1)*PMNS3x1*sw*complexconjugate(PMNS3x3))/(2.*cw)',
                  order = {'QED':1})

GC_202 = Coupling(name = 'GC_202',
                  value = '-0.5*(cw*ee*complex(0,1)*PMNS1x2*complexconjugate(PMNS1x3))/sw + (cw*ee*EPS1x1*complex(0,1)*PMNS1x2*complexconjugate(PMNS1x3))/(2.*sw) + (cw*ee*EPS1x2*complex(0,1)*PMNS2x2*complexconjugate(PMNS1x3))/(2.*sw) + (cw*ee*EPS1x3*complex(0,1)*PMNS3x2*complexconjugate(PMNS1x3))/(2.*sw) - (ee*complex(0,1)*PMNS1x2*sw*complexconjugate(PMNS1x3))/(2.*cw) + (ee*EPS1x1*complex(0,1)*PMNS1x2*sw*complexconjugate(PMNS1x3))/(2.*cw) + (ee*EPS1x2*complex(0,1)*PMNS2x2*sw*complexconjugate(PMNS1x3))/(2.*cw) + (ee*EPS1x3*complex(0,1)*PMNS3x2*sw*complexconjugate(PMNS1x3))/(2.*cw) + (cw*ee*EPS1x2*complex(0,1)*PMNS1x2*complexconjugate(PMNS2x3))/(2.*sw) - (cw*ee*complex(0,1)*PMNS2x2*complexconjugate(PMNS2x3))/(2.*sw) + (cw*ee*EPS2x2*complex(0,1)*PMNS2x2*complexconjugate(PMNS2x3))/(2.*sw) + (cw*ee*EPS2x3*complex(0,1)*PMNS3x2*complexconjugate(PMNS2x3))/(2.*sw) + (ee*EPS1x2*complex(0,1)*PMNS1x2*sw*complexconjugate(PMNS2x3))/(2.*cw) - (ee*complex(0,1)*PMNS2x2*sw*complexconjugate(PMNS2x3))/(2.*cw) + (ee*EPS2x2*complex(0,1)*PMNS2x2*sw*complexconjugate(PMNS2x3))/(2.*cw) + (ee*EPS2x3*complex(0,1)*PMNS3x2*sw*complexconjugate(PMNS2x3))/(2.*cw) + (cw*ee*EPS1x3*complex(0,1)*PMNS1x2*complexconjugate(PMNS3x3))/(2.*sw) + (cw*ee*EPS2x3*complex(0,1)*PMNS2x2*complexconjugate(PMNS3x3))/(2.*sw) - (cw*ee*complex(0,1)*PMNS3x2*complexconjugate(PMNS3x3))/(2.*sw) + (cw*ee*EPS3x3*complex(0,1)*PMNS3x2*complexconjugate(PMNS3x3))/(2.*sw) + (ee*EPS1x3*complex(0,1)*PMNS1x2*sw*complexconjugate(PMNS3x3))/(2.*cw) + (ee*EPS2x3*complex(0,1)*PMNS2x2*sw*complexconjugate(PMNS3x3))/(2.*cw) - (ee*complex(0,1)*PMNS3x2*sw*complexconjugate(PMNS3x3))/(2.*cw) + (ee*EPS3x3*complex(0,1)*PMNS3x2*sw*complexconjugate(PMNS3x3))/(2.*cw)',
                  order = {'QED':1})

GC_203 = Coupling(name = 'GC_203',
                  value = '-0.5*(cw*ee*complex(0,1)*PMNS1x3*complexconjugate(PMNS1x3))/sw + (cw*ee*EPS1x1*complex(0,1)*PMNS1x3*complexconjugate(PMNS1x3))/(2.*sw) + (cw*ee*EPS1x2*complex(0,1)*PMNS2x3*complexconjugate(PMNS1x3))/(2.*sw) + (cw*ee*EPS1x3*complex(0,1)*PMNS3x3*complexconjugate(PMNS1x3))/(2.*sw) - (ee*complex(0,1)*PMNS1x3*sw*complexconjugate(PMNS1x3))/(2.*cw) + (ee*EPS1x1*complex(0,1)*PMNS1x3*sw*complexconjugate(PMNS1x3))/(2.*cw) + (ee*EPS1x2*complex(0,1)*PMNS2x3*sw*complexconjugate(PMNS1x3))/(2.*cw) + (ee*EPS1x3*complex(0,1)*PMNS3x3*sw*complexconjugate(PMNS1x3))/(2.*cw) + (cw*ee*EPS1x2*complex(0,1)*PMNS1x3*complexconjugate(PMNS2x3))/(2.*sw) - (cw*ee*complex(0,1)*PMNS2x3*complexconjugate(PMNS2x3))/(2.*sw) + (cw*ee*EPS2x2*complex(0,1)*PMNS2x3*complexconjugate(PMNS2x3))/(2.*sw) + (cw*ee*EPS2x3*complex(0,1)*PMNS3x3*complexconjugate(PMNS2x3))/(2.*sw) + (ee*EPS1x2*complex(0,1)*PMNS1x3*sw*complexconjugate(PMNS2x3))/(2.*cw) - (ee*complex(0,1)*PMNS2x3*sw*complexconjugate(PMNS2x3))/(2.*cw) + (ee*EPS2x2*complex(0,1)*PMNS2x3*sw*complexconjugate(PMNS2x3))/(2.*cw) + (ee*EPS2x3*complex(0,1)*PMNS3x3*sw*complexconjugate(PMNS2x3))/(2.*cw) + (cw*ee*EPS1x3*complex(0,1)*PMNS1x3*complexconjugate(PMNS3x3))/(2.*sw) + (cw*ee*EPS2x3*complex(0,1)*PMNS2x3*complexconjugate(PMNS3x3))/(2.*sw) - (cw*ee*complex(0,1)*PMNS3x3*complexconjugate(PMNS3x3))/(2.*sw) + (cw*ee*EPS3x3*complex(0,1)*PMNS3x3*complexconjugate(PMNS3x3))/(2.*sw) + (ee*EPS1x3*complex(0,1)*PMNS1x3*sw*complexconjugate(PMNS3x3))/(2.*cw) + (ee*EPS2x3*complex(0,1)*PMNS2x3*sw*complexconjugate(PMNS3x3))/(2.*cw) - (ee*complex(0,1)*PMNS3x3*sw*complexconjugate(PMNS3x3))/(2.*cw) + (ee*EPS3x3*complex(0,1)*PMNS3x3*sw*complexconjugate(PMNS3x3))/(2.*cw)',
                  order = {'QED':1})

GC_204 = Coupling(name = 'GC_204',
                  value = '(EPS1x1*MSigma*complexconjugate(PMNS1x3)*cmath.sqrt(2))/vev + (EPS1x2*MSigma*complexconjugate(PMNS2x3)*cmath.sqrt(2))/vev + (EPS1x3*MSigma*complexconjugate(PMNS3x3)*cmath.sqrt(2))/vev',
                  order = {'QED':1})

GC_205 = Coupling(name = 'GC_205',
                  value = '(EPS1x2*MSigma*complexconjugate(PMNS1x3)*cmath.sqrt(2))/vev + (EPS2x2*MSigma*complexconjugate(PMNS2x3)*cmath.sqrt(2))/vev + (EPS2x3*MSigma*complexconjugate(PMNS3x3)*cmath.sqrt(2))/vev',
                  order = {'QED':1})

GC_206 = Coupling(name = 'GC_206',
                  value = '(EPS1x3*MSigma*complexconjugate(PMNS1x3)*cmath.sqrt(2))/vev + (EPS2x3*MSigma*complexconjugate(PMNS2x3)*cmath.sqrt(2))/vev + (EPS3x3*MSigma*complexconjugate(PMNS3x3)*cmath.sqrt(2))/vev',
                  order = {'QED':1})

GC_207 = Coupling(name = 'GC_207',
                  value = '(EPS1x3*MTA*complexconjugate(PMNS1x3))/(vev*cmath.sqrt(2)) + (EPS2x3*MTA*complexconjugate(PMNS2x3))/(vev*cmath.sqrt(2)) + (EPS3x3*MTA*complexconjugate(PMNS3x3))/(vev*cmath.sqrt(2)) - (MTA*complexconjugate(PMNS3x3)*cmath.sqrt(2))/vev',
                  order = {'QED':1})

GC_208 = Coupling(name = 'GC_208',
                  value = '(EPS1x1*ySigma1*complexconjugate(PMNS1x3))/cmath.sqrt(2) + (EPS1x2*ySigma2*complexconjugate(PMNS1x3))/cmath.sqrt(2) + (EPS1x3*ySigma3*complexconjugate(PMNS1x3))/cmath.sqrt(2) + (EPS1x2*ySigma1*complexconjugate(PMNS2x3))/cmath.sqrt(2) + (EPS2x2*ySigma2*complexconjugate(PMNS2x3))/cmath.sqrt(2) + (EPS2x3*ySigma3*complexconjugate(PMNS2x3))/cmath.sqrt(2) + (EPS1x3*ySigma1*complexconjugate(PMNS3x3))/cmath.sqrt(2) + (EPS2x3*ySigma2*complexconjugate(PMNS3x3))/cmath.sqrt(2) + (EPS3x3*ySigma3*complexconjugate(PMNS3x3))/cmath.sqrt(2) - ySigma1*complexconjugate(PMNS1x3)*cmath.sqrt(2) - ySigma2*complexconjugate(PMNS2x3)*cmath.sqrt(2) - ySigma3*complexconjugate(PMNS3x3)*cmath.sqrt(2)',
                  order = {'QED':1})

GC_209 = Coupling(name = 'GC_209',
                  value = '-((complex(0,1)*ySigma1*complexconjugate(PMNS1x3))/cmath.sqrt(2)) + (3*EPS2x2*complex(0,1)*ySigma1*complexconjugate(PMNS1x3))/(2.*cmath.sqrt(2)) + (3*EPS3x3*complex(0,1)*ySigma1*complexconjugate(PMNS1x3))/(2.*cmath.sqrt(2)) + (EPS1x2*complex(0,1)*ySigma2*complexconjugate(PMNS1x3))/(2.*cmath.sqrt(2)) + (EPS1x3*complex(0,1)*ySigma3*complexconjugate(PMNS1x3))/(2.*cmath.sqrt(2)) + (EPS1x2*complex(0,1)*ySigma1*complexconjugate(PMNS2x3))/(2.*cmath.sqrt(2)) - (complex(0,1)*ySigma2*complexconjugate(PMNS2x3))/cmath.sqrt(2) + (3*EPS1x1*complex(0,1)*ySigma2*complexconjugate(PMNS2x3))/(2.*cmath.sqrt(2)) + (3*EPS3x3*complex(0,1)*ySigma2*complexconjugate(PMNS2x3))/(2.*cmath.sqrt(2)) + (EPS2x3*complex(0,1)*ySigma3*complexconjugate(PMNS2x3))/(2.*cmath.sqrt(2)) + (EPS1x3*complex(0,1)*ySigma1*complexconjugate(PMNS3x3))/(2.*cmath.sqrt(2)) + (EPS2x3*complex(0,1)*ySigma2*complexconjugate(PMNS3x3))/(2.*cmath.sqrt(2)) - (complex(0,1)*ySigma3*complexconjugate(PMNS3x3))/cmath.sqrt(2) + (3*EPS1x1*complex(0,1)*ySigma3*complexconjugate(PMNS3x3))/(2.*cmath.sqrt(2)) + (3*EPS2x2*complex(0,1)*ySigma3*complexconjugate(PMNS3x3))/(2.*cmath.sqrt(2)) + EPS1x1*complex(0,1)*ySigma1*complexconjugate(PMNS1x3)*cmath.sqrt(2) + EPS2x2*complex(0,1)*ySigma2*complexconjugate(PMNS2x3)*cmath.sqrt(2) + EPS3x3*complex(0,1)*ySigma3*complexconjugate(PMNS3x3)*cmath.sqrt(2)',
                  order = {'QED':1})

GC_21 = Coupling(name = 'GC_21',
                 value = '(ee*EPS1x2*complex(0,1)*PMNS1x2)/(2.*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS2x2)/(sw*cmath.sqrt(2)) + (ee*EPS2x2*complex(0,1)*PMNS2x2)/(2.*sw*cmath.sqrt(2)) + (ee*EPS2x3*complex(0,1)*PMNS3x2)/(2.*sw*cmath.sqrt(2))',
                 order = {'QED':1})

GC_210 = Coupling(name = 'GC_210',
                  value = '-((ySigma1*complexconjugate(PMNS1x3))/cmath.sqrt(2)) + (3*EPS2x2*ySigma1*complexconjugate(PMNS1x3))/(2.*cmath.sqrt(2)) + (3*EPS3x3*ySigma1*complexconjugate(PMNS1x3))/(2.*cmath.sqrt(2)) + (EPS1x2*ySigma2*complexconjugate(PMNS1x3))/(2.*cmath.sqrt(2)) + (EPS1x3*ySigma3*complexconjugate(PMNS1x3))/(2.*cmath.sqrt(2)) + (EPS1x2*ySigma1*complexconjugate(PMNS2x3))/(2.*cmath.sqrt(2)) - (ySigma2*complexconjugate(PMNS2x3))/cmath.sqrt(2) + (3*EPS1x1*ySigma2*complexconjugate(PMNS2x3))/(2.*cmath.sqrt(2)) + (3*EPS3x3*ySigma2*complexconjugate(PMNS2x3))/(2.*cmath.sqrt(2)) + (EPS2x3*ySigma3*complexconjugate(PMNS2x3))/(2.*cmath.sqrt(2)) + (EPS1x3*ySigma1*complexconjugate(PMNS3x3))/(2.*cmath.sqrt(2)) + (EPS2x3*ySigma2*complexconjugate(PMNS3x3))/(2.*cmath.sqrt(2)) - (ySigma3*complexconjugate(PMNS3x3))/cmath.sqrt(2) + (3*EPS1x1*ySigma3*complexconjugate(PMNS3x3))/(2.*cmath.sqrt(2)) + (3*EPS2x2*ySigma3*complexconjugate(PMNS3x3))/(2.*cmath.sqrt(2)) + EPS1x1*ySigma1*complexconjugate(PMNS1x3)*cmath.sqrt(2) + EPS2x2*ySigma2*complexconjugate(PMNS2x3)*cmath.sqrt(2) + EPS3x3*ySigma3*complexconjugate(PMNS3x3)*cmath.sqrt(2)',
                  order = {'QED':1})

GC_211 = Coupling(name = 'GC_211',
                  value = '-((ee*complex(0,1)*vev*ySigma1*complexconjugate(PMNS1x3))/(MSigma*sw*cmath.sqrt(2))) - (ee*complex(0,1)*vev*ySigma2*complexconjugate(PMNS2x3))/(MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*vev*ySigma3*complexconjugate(PMNS3x3))/(MSigma*sw*cmath.sqrt(2))',
                  order = {'QED':1})

GC_212 = Coupling(name = 'GC_212',
                  value = '-0.5*(cw*ee*complex(0,1)*vev*ySigma1*complexconjugate(PMNS1x3))/(MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*sw*vev*ySigma1*complexconjugate(PMNS1x3))/(2.*cw*MSigma*cmath.sqrt(2)) - (cw*ee*complex(0,1)*vev*ySigma2*complexconjugate(PMNS2x3))/(2.*MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*sw*vev*ySigma2*complexconjugate(PMNS2x3))/(2.*cw*MSigma*cmath.sqrt(2)) - (cw*ee*complex(0,1)*vev*ySigma3*complexconjugate(PMNS3x3))/(2.*MSigma*sw*cmath.sqrt(2)) - (ee*complex(0,1)*sw*vev*ySigma3*complexconjugate(PMNS3x3))/(2.*cw*MSigma*cmath.sqrt(2))',
                  order = {'QED':1})

GC_213 = Coupling(name = 'GC_213',
                  value = '(2*EPS1x1*complex(0,1)*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS1x3))/vev + (2*EPS1x2*complex(0,1)*MSigma*complexconjugate(PMNS1x3)*complexconjugate(PMNS2x1))/vev + (2*EPS1x2*complex(0,1)*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS2x3))/vev + (2*EPS2x2*complex(0,1)*MSigma*complexconjugate(PMNS2x1)*complexconjugate(PMNS2x3))/vev + (2*EPS1x3*complex(0,1)*MSigma*complexconjugate(PMNS1x3)*complexconjugate(PMNS3x1))/vev + (2*EPS2x3*complex(0,1)*MSigma*complexconjugate(PMNS2x3)*complexconjugate(PMNS3x1))/vev + (2*EPS1x3*complex(0,1)*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS3x3))/vev + (2*EPS2x3*complex(0,1)*MSigma*complexconjugate(PMNS2x1)*complexconjugate(PMNS3x3))/vev + (2*EPS3x3*complex(0,1)*MSigma*complexconjugate(PMNS3x1)*complexconjugate(PMNS3x3))/vev',
                  order = {'QED':1})

GC_214 = Coupling(name = 'GC_214',
                  value = '(2*EPS1x1*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS1x3))/vev + (2*EPS1x2*MSigma*complexconjugate(PMNS1x3)*complexconjugate(PMNS2x1))/vev + (2*EPS1x2*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS2x3))/vev + (2*EPS2x2*MSigma*complexconjugate(PMNS2x1)*complexconjugate(PMNS2x3))/vev + (2*EPS1x3*MSigma*complexconjugate(PMNS1x3)*complexconjugate(PMNS3x1))/vev + (2*EPS2x3*MSigma*complexconjugate(PMNS2x3)*complexconjugate(PMNS3x1))/vev + (2*EPS1x3*MSigma*complexconjugate(PMNS1x1)*complexconjugate(PMNS3x3))/vev + (2*EPS2x3*MSigma*complexconjugate(PMNS2x1)*complexconjugate(PMNS3x3))/vev + (2*EPS3x3*MSigma*complexconjugate(PMNS3x1)*complexconjugate(PMNS3x3))/vev',
                  order = {'QED':1})

GC_215 = Coupling(name = 'GC_215',
                  value = '(2*EPS1x1*complex(0,1)*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS1x3))/vev + (2*EPS1x2*complex(0,1)*MSigma*complexconjugate(PMNS1x3)*complexconjugate(PMNS2x2))/vev + (2*EPS1x2*complex(0,1)*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS2x3))/vev + (2*EPS2x2*complex(0,1)*MSigma*complexconjugate(PMNS2x2)*complexconjugate(PMNS2x3))/vev + (2*EPS1x3*complex(0,1)*MSigma*complexconjugate(PMNS1x3)*complexconjugate(PMNS3x2))/vev + (2*EPS2x3*complex(0,1)*MSigma*complexconjugate(PMNS2x3)*complexconjugate(PMNS3x2))/vev + (2*EPS1x3*complex(0,1)*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS3x3))/vev + (2*EPS2x3*complex(0,1)*MSigma*complexconjugate(PMNS2x2)*complexconjugate(PMNS3x3))/vev + (2*EPS3x3*complex(0,1)*MSigma*complexconjugate(PMNS3x2)*complexconjugate(PMNS3x3))/vev',
                  order = {'QED':1})

GC_216 = Coupling(name = 'GC_216',
                  value = '(2*EPS1x1*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS1x3))/vev + (2*EPS1x2*MSigma*complexconjugate(PMNS1x3)*complexconjugate(PMNS2x2))/vev + (2*EPS1x2*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS2x3))/vev + (2*EPS2x2*MSigma*complexconjugate(PMNS2x2)*complexconjugate(PMNS2x3))/vev + (2*EPS1x3*MSigma*complexconjugate(PMNS1x3)*complexconjugate(PMNS3x2))/vev + (2*EPS2x3*MSigma*complexconjugate(PMNS2x3)*complexconjugate(PMNS3x2))/vev + (2*EPS1x3*MSigma*complexconjugate(PMNS1x2)*complexconjugate(PMNS3x3))/vev + (2*EPS2x3*MSigma*complexconjugate(PMNS2x2)*complexconjugate(PMNS3x3))/vev + (2*EPS3x3*MSigma*complexconjugate(PMNS3x2)*complexconjugate(PMNS3x3))/vev',
                  order = {'QED':1})

GC_217 = Coupling(name = 'GC_217',
                  value = '(2*EPS1x1*complex(0,1)*MSigma*complexconjugate(PMNS1x3)**2)/vev + (4*EPS1x2*complex(0,1)*MSigma*complexconjugate(PMNS1x3)*complexconjugate(PMNS2x3))/vev + (2*EPS2x2*complex(0,1)*MSigma*complexconjugate(PMNS2x3)**2)/vev + (4*EPS1x3*complex(0,1)*MSigma*complexconjugate(PMNS1x3)*complexconjugate(PMNS3x3))/vev + (4*EPS2x3*complex(0,1)*MSigma*complexconjugate(PMNS2x3)*complexconjugate(PMNS3x3))/vev + (2*EPS3x3*complex(0,1)*MSigma*complexconjugate(PMNS3x3)**2)/vev',
                  order = {'QED':1})

GC_218 = Coupling(name = 'GC_218',
                  value = '(2*EPS1x1*MSigma*complexconjugate(PMNS1x3)**2)/vev + (4*EPS1x2*MSigma*complexconjugate(PMNS1x3)*complexconjugate(PMNS2x3))/vev + (2*EPS2x2*MSigma*complexconjugate(PMNS2x3)**2)/vev + (4*EPS1x3*MSigma*complexconjugate(PMNS1x3)*complexconjugate(PMNS3x3))/vev + (4*EPS2x3*MSigma*complexconjugate(PMNS2x3)*complexconjugate(PMNS3x3))/vev + (2*EPS3x3*MSigma*complexconjugate(PMNS3x3)**2)/vev',
                  order = {'QED':1})

GC_22 = Coupling(name = 'GC_22',
                 value = '(ee*EPS1x3*complex(0,1)*PMNS1x2)/(2.*sw*cmath.sqrt(2)) + (ee*EPS2x3*complex(0,1)*PMNS2x2)/(2.*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS3x2)/(sw*cmath.sqrt(2)) + (ee*EPS3x3*complex(0,1)*PMNS3x2)/(2.*sw*cmath.sqrt(2))',
                 order = {'QED':1})

GC_23 = Coupling(name = 'GC_23',
                 value = '(ee*complex(0,1)*PMNS1x3)/(sw*cmath.sqrt(2)) + (ee*EPS1x1*complex(0,1)*PMNS1x3)/(2.*sw*cmath.sqrt(2)) + (ee*EPS1x2*complex(0,1)*PMNS2x3)/(2.*sw*cmath.sqrt(2)) + (ee*EPS1x3*complex(0,1)*PMNS3x3)/(2.*sw*cmath.sqrt(2))',
                 order = {'QED':1})

GC_24 = Coupling(name = 'GC_24',
                 value = '(ee*EPS1x2*complex(0,1)*PMNS1x3)/(2.*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS2x3)/(sw*cmath.sqrt(2)) + (ee*EPS2x2*complex(0,1)*PMNS2x3)/(2.*sw*cmath.sqrt(2)) + (ee*EPS2x3*complex(0,1)*PMNS3x3)/(2.*sw*cmath.sqrt(2))',
                 order = {'QED':1})

GC_25 = Coupling(name = 'GC_25',
                 value = '(ee*EPS1x3*complex(0,1)*PMNS1x3)/(2.*sw*cmath.sqrt(2)) + (ee*EPS2x3*complex(0,1)*PMNS2x3)/(2.*sw*cmath.sqrt(2)) + (ee*complex(0,1)*PMNS3x3)/(sw*cmath.sqrt(2)) + (ee*EPS3x3*complex(0,1)*PMNS3x3)/(2.*sw*cmath.sqrt(2))',
                 order = {'QED':1})

GC_26 = Coupling(name = 'GC_26',
                 value = '(ee**2*complex(0,1))/(2.*sw**2)',
                 order = {'QED':2})

GC_27 = Coupling(name = 'GC_27',
                 value = '-((ee**2*complex(0,1))/sw**2)',
                 order = {'QED':2})

GC_28 = Coupling(name = 'GC_28',
                 value = '(cw**2*ee**2*complex(0,1))/sw**2',
                 order = {'QED':2})

GC_29 = Coupling(name = 'GC_29',
                 value = '(-2*cw**2*ee**2*complex(0,1))/sw**2',
                 order = {'QED':2})

GC_3 = Coupling(name = 'GC_3',
                value = '-(ee*complex(0,1))',
                order = {'QED':1})

GC_30 = Coupling(name = 'GC_30',
                 value = '-0.5*ee/sw',
                 order = {'QED':1})

GC_31 = Coupling(name = 'GC_31',
                 value = '-0.5*(ee*complex(0,1))/sw',
                 order = {'QED':1})

GC_32 = Coupling(name = 'GC_32',
                 value = '(ee*complex(0,1))/(2.*sw)',
                 order = {'QED':1})

GC_33 = Coupling(name = 'GC_33',
                 value = '(ee*complex(0,1))/(sw*cmath.sqrt(2))',
                 order = {'QED':1})

GC_34 = Coupling(name = 'GC_34',
                 value = '-((cw*ee*complex(0,1))/sw)',
                 order = {'QED':1})

GC_35 = Coupling(name = 'GC_35',
                 value = '(cw*ee*complex(0,1))/sw',
                 order = {'QED':1})

GC_36 = Coupling(name = 'GC_36',
                 value = '-0.5*ee**2/sw',
                 order = {'QED':2})

GC_37 = Coupling(name = 'GC_37',
                 value = '-0.5*(ee**2*complex(0,1))/sw',
                 order = {'QED':2})

GC_38 = Coupling(name = 'GC_38',
                 value = 'ee**2/(2.*sw)',
                 order = {'QED':2})

GC_39 = Coupling(name = 'GC_39',
                 value = '(cw*ee**2*complex(0,1))/sw',
                 order = {'QED':2})

GC_4 = Coupling(name = 'GC_4',
                value = 'ee*complex(0,1)',
                order = {'QED':1})

GC_40 = Coupling(name = 'GC_40',
                 value = '(-2*cw*ee**2*complex(0,1))/sw',
                 order = {'QED':2})

GC_41 = Coupling(name = 'GC_41',
                 value = '(ee*complex(0,1)*sw)/(3.*cw)',
                 order = {'QED':1})

GC_42 = Coupling(name = 'GC_42',
                 value = '(-2*ee*complex(0,1)*sw)/(3.*cw)',
                 order = {'QED':1})

GC_43 = Coupling(name = 'GC_43',
                 value = '(ee*complex(0,1)*sw)/cw',
                 order = {'QED':1})

GC_44 = Coupling(name = 'GC_44',
                 value = '-0.5*(cw*ee)/sw - (ee*sw)/(2.*cw)',
                 order = {'QED':1})

GC_45 = Coupling(name = 'GC_45',
                 value = '-0.5*(cw*ee*complex(0,1))/sw - (ee*complex(0,1)*sw)/(6.*cw)',
                 order = {'QED':1})

GC_46 = Coupling(name = 'GC_46',
                 value = '(cw*ee*complex(0,1))/(2.*sw) - (ee*complex(0,1)*sw)/(6.*cw)',
                 order = {'QED':1})

GC_47 = Coupling(name = 'GC_47',
                 value = '(cw*ee*complex(0,1))/(2.*sw) - (ee*complex(0,1)*sw)/(2.*cw)',
                 order = {'QED':1})

GC_48 = Coupling(name = 'GC_48',
                 value = '-0.5*(cw*ee*complex(0,1))/sw + (ee*complex(0,1)*sw)/(2.*cw)',
                 order = {'QED':1})

GC_49 = Coupling(name = 'GC_49',
                 value = '(cw*ee)/(2.*sw) + (ee*sw)/(2.*cw)',
                 order = {'QED':1})

GC_5 = Coupling(name = 'GC_5',
                value = 'ee**2*complex(0,1)',
                order = {'QED':2})

GC_50 = Coupling(name = 'GC_50',
                 value = '(cw*ee**2*complex(0,1))/sw - (ee**2*complex(0,1)*sw)/cw',
                 order = {'QED':2})

GC_51 = Coupling(name = 'GC_51',
                 value = '-0.5*(cw*ee*complex(0,1))/sw - (cw*ee*EPS1x1*complex(0,1))/sw + (ee*complex(0,1)*sw)/(2.*cw) - (ee*EPS1x1*complex(0,1)*sw)/cw',
                 order = {'QED':1})

GC_52 = Coupling(name = 'GC_52',
                 value = '-((cw*ee*EPS1x2*complex(0,1))/sw) - (ee*EPS1x2*complex(0,1)*sw)/cw',
                 order = {'QED':1})

GC_53 = Coupling(name = 'GC_53',
                 value = '-((cw*ee*EPS1x3*complex(0,1))/sw) - (ee*EPS1x3*complex(0,1)*sw)/cw',
                 order = {'QED':1})

GC_54 = Coupling(name = 'GC_54',
                 value = '-0.5*(cw*ee*complex(0,1))/sw - (cw*ee*EPS2x2*complex(0,1))/sw + (ee*complex(0,1)*sw)/(2.*cw) - (ee*EPS2x2*complex(0,1)*sw)/cw',
                 order = {'QED':1})

GC_55 = Coupling(name = 'GC_55',
                 value = '-((cw*ee*EPS2x3*complex(0,1))/sw) - (ee*EPS2x3*complex(0,1)*sw)/cw',
                 order = {'QED':1})

GC_56 = Coupling(name = 'GC_56',
                 value = '-0.5*(cw*ee*EPS1x1*complex(0,1))/sw - (cw*ee*EPS2x2*complex(0,1))/(2.*sw) - (cw*ee*EPS3x3*complex(0,1))/(2.*sw) - (ee*EPS1x1*complex(0,1)*sw)/(2.*cw) - (ee*EPS2x2*complex(0,1)*sw)/(2.*cw) - (ee*EPS3x3*complex(0,1)*sw)/(2.*cw)',
                 order = {'QED':1})

GC_57 = Coupling(name = 'GC_57',
                 value = '-0.5*(cw*ee*complex(0,1))/sw - (cw*ee*EPS3x3*complex(0,1))/sw + (ee*complex(0,1)*sw)/(2.*cw) - (ee*EPS3x3*complex(0,1)*sw)/cw',
                 order = {'QED':1})

GC_58 = Coupling(name = 'GC_58',
                 value = '-((cw*ee*complex(0,1))/sw) + (cw*ee*EPS1x1*complex(0,1))/sw + (cw*ee*EPS2x2*complex(0,1))/sw + (cw*ee*EPS3x3*complex(0,1))/sw + (ee*EPS1x1*complex(0,1)*sw)/cw + (ee*EPS2x2*complex(0,1)*sw)/cw + (ee*EPS3x3*complex(0,1)*sw)/cw',
                 order = {'QED':1})

GC_59 = Coupling(name = 'GC_59',
                 value = '-(ee**2*complex(0,1)) + (cw**2*ee**2*complex(0,1))/(2.*sw**2) + (ee**2*complex(0,1)*sw**2)/(2.*cw**2)',
                 order = {'QED':2})

GC_6 = Coupling(name = 'GC_6',
                value = '2*ee**2*complex(0,1)',
                order = {'QED':2})

GC_60 = Coupling(name = 'GC_60',
                 value = 'ee**2*complex(0,1) + (cw**2*ee**2*complex(0,1))/(2.*sw**2) + (ee**2*complex(0,1)*sw**2)/(2.*cw**2)',
                 order = {'QED':2})

GC_61 = Coupling(name = 'GC_61',
                 value = '(-2*EPS1x1*MSigma)/vev - (2*EPS2x2*MSigma)/vev - (2*EPS3x3*MSigma)/vev',
                 order = {'QED':1})

GC_62 = Coupling(name = 'GC_62',
                 value = '(-2*EPS1x1*complex(0,1)*MSigma)/vev - (2*EPS2x2*complex(0,1)*MSigma)/vev - (2*EPS3x3*complex(0,1)*MSigma)/vev',
                 order = {'QED':1})

GC_63 = Coupling(name = 'GC_63',
                 value = '-((complex(0,1)*MTA)/vev) + (3*EPS3x3*complex(0,1)*MTA)/vev',
                 order = {'QED':1})

GC_64 = Coupling(name = 'GC_64',
                 value = 'MTA/vev + (EPS3x3*MTA)/vev',
                 order = {'QED':1})

GC_65 = Coupling(name = 'GC_65',
                 value = '-((EPS1x1*MSigma*PMNS1x1*cmath.sqrt(2))/vev) - (EPS1x2*MSigma*PMNS2x1*cmath.sqrt(2))/vev - (EPS1x3*MSigma*PMNS3x1*cmath.sqrt(2))/vev',
                 order = {'QED':1})

GC_66 = Coupling(name = 'GC_66',
                 value = '-((EPS1x2*MSigma*PMNS1x1*cmath.sqrt(2))/vev) - (EPS2x2*MSigma*PMNS2x1*cmath.sqrt(2))/vev - (EPS2x3*MSigma*PMNS3x1*cmath.sqrt(2))/vev',
                 order = {'QED':1})

GC_67 = Coupling(name = 'GC_67',
                 value = '-((EPS1x3*MSigma*PMNS1x1*cmath.sqrt(2))/vev) - (EPS2x3*MSigma*PMNS2x1*cmath.sqrt(2))/vev - (EPS3x3*MSigma*PMNS3x1*cmath.sqrt(2))/vev',
                 order = {'QED':1})

GC_68 = Coupling(name = 'GC_68',
                 value = '-((EPS1x3*MTA*PMNS1x1)/(vev*cmath.sqrt(2))) - (EPS2x3*MTA*PMNS2x1)/(vev*cmath.sqrt(2)) - (EPS3x3*MTA*PMNS3x1)/(vev*cmath.sqrt(2)) + (MTA*PMNS3x1*cmath.sqrt(2))/vev',
                 order = {'QED':1})

GC_69 = Coupling(name = 'GC_69',
                 value = '(-2*EPS1x1*MSigma*PMNS1x1**2)/vev - (4*EPS1x2*MSigma*PMNS1x1*PMNS2x1)/vev - (2*EPS2x2*MSigma*PMNS2x1**2)/vev - (4*EPS1x3*MSigma*PMNS1x1*PMNS3x1)/vev - (4*EPS2x3*MSigma*PMNS2x1*PMNS3x1)/vev - (2*EPS3x3*MSigma*PMNS3x1**2)/vev',
                 order = {'QED':1})

GC_7 = Coupling(name = 'GC_7',
                value = '-0.5*ee**2/cw',
                order = {'QED':2})

GC_70 = Coupling(name = 'GC_70',
                 value = '(2*EPS1x1*complex(0,1)*MSigma*PMNS1x1**2)/vev + (4*EPS1x2*complex(0,1)*MSigma*PMNS1x1*PMNS2x1)/vev + (2*EPS2x2*complex(0,1)*MSigma*PMNS2x1**2)/vev + (4*EPS1x3*complex(0,1)*MSigma*PMNS1x1*PMNS3x1)/vev + (4*EPS2x3*complex(0,1)*MSigma*PMNS2x1*PMNS3x1)/vev + (2*EPS3x3*complex(0,1)*MSigma*PMNS3x1**2)/vev',
                 order = {'QED':1})

GC_71 = Coupling(name = 'GC_71',
                 value = '-((EPS1x1*MSigma*PMNS1x2*cmath.sqrt(2))/vev) - (EPS1x2*MSigma*PMNS2x2*cmath.sqrt(2))/vev - (EPS1x3*MSigma*PMNS3x2*cmath.sqrt(2))/vev',
                 order = {'QED':1})

GC_72 = Coupling(name = 'GC_72',
                 value = '-((EPS1x2*MSigma*PMNS1x2*cmath.sqrt(2))/vev) - (EPS2x2*MSigma*PMNS2x2*cmath.sqrt(2))/vev - (EPS2x3*MSigma*PMNS3x2*cmath.sqrt(2))/vev',
                 order = {'QED':1})

GC_73 = Coupling(name = 'GC_73',
                 value = '-((EPS1x3*MSigma*PMNS1x2*cmath.sqrt(2))/vev) - (EPS2x3*MSigma*PMNS2x2*cmath.sqrt(2))/vev - (EPS3x3*MSigma*PMNS3x2*cmath.sqrt(2))/vev',
                 order = {'QED':1})

GC_74 = Coupling(name = 'GC_74',
                 value = '-((EPS1x3*MTA*PMNS1x2)/(vev*cmath.sqrt(2))) - (EPS2x3*MTA*PMNS2x2)/(vev*cmath.sqrt(2)) - (EPS3x3*MTA*PMNS3x2)/(vev*cmath.sqrt(2)) + (MTA*PMNS3x2*cmath.sqrt(2))/vev',
                 order = {'QED':1})

GC_75 = Coupling(name = 'GC_75',
                 value = '(-2*EPS1x1*MSigma*PMNS1x1*PMNS1x2)/vev - (2*EPS1x2*MSigma*PMNS1x2*PMNS2x1)/vev - (2*EPS1x2*MSigma*PMNS1x1*PMNS2x2)/vev - (2*EPS2x2*MSigma*PMNS2x1*PMNS2x2)/vev - (2*EPS1x3*MSigma*PMNS1x2*PMNS3x1)/vev - (2*EPS2x3*MSigma*PMNS2x2*PMNS3x1)/vev - (2*EPS1x3*MSigma*PMNS1x1*PMNS3x2)/vev - (2*EPS2x3*MSigma*PMNS2x1*PMNS3x2)/vev - (2*EPS3x3*MSigma*PMNS3x1*PMNS3x2)/vev',
                 order = {'QED':1})

GC_76 = Coupling(name = 'GC_76',
                 value = '(2*EPS1x1*complex(0,1)*MSigma*PMNS1x1*PMNS1x2)/vev + (2*EPS1x2*complex(0,1)*MSigma*PMNS1x2*PMNS2x1)/vev + (2*EPS1x2*complex(0,1)*MSigma*PMNS1x1*PMNS2x2)/vev + (2*EPS2x2*complex(0,1)*MSigma*PMNS2x1*PMNS2x2)/vev + (2*EPS1x3*complex(0,1)*MSigma*PMNS1x2*PMNS3x1)/vev + (2*EPS2x3*complex(0,1)*MSigma*PMNS2x2*PMNS3x1)/vev + (2*EPS1x3*complex(0,1)*MSigma*PMNS1x1*PMNS3x2)/vev + (2*EPS2x3*complex(0,1)*MSigma*PMNS2x1*PMNS3x2)/vev + (2*EPS3x3*complex(0,1)*MSigma*PMNS3x1*PMNS3x2)/vev',
                 order = {'QED':1})

GC_77 = Coupling(name = 'GC_77',
                 value = '(-2*EPS1x1*MSigma*PMNS1x2**2)/vev - (4*EPS1x2*MSigma*PMNS1x2*PMNS2x2)/vev - (2*EPS2x2*MSigma*PMNS2x2**2)/vev - (4*EPS1x3*MSigma*PMNS1x2*PMNS3x2)/vev - (4*EPS2x3*MSigma*PMNS2x2*PMNS3x2)/vev - (2*EPS3x3*MSigma*PMNS3x2**2)/vev',
                 order = {'QED':1})

GC_78 = Coupling(name = 'GC_78',
                 value = '(2*EPS1x1*complex(0,1)*MSigma*PMNS1x2**2)/vev + (4*EPS1x2*complex(0,1)*MSigma*PMNS1x2*PMNS2x2)/vev + (2*EPS2x2*complex(0,1)*MSigma*PMNS2x2**2)/vev + (4*EPS1x3*complex(0,1)*MSigma*PMNS1x2*PMNS3x2)/vev + (4*EPS2x3*complex(0,1)*MSigma*PMNS2x2*PMNS3x2)/vev + (2*EPS3x3*complex(0,1)*MSigma*PMNS3x2**2)/vev',
                 order = {'QED':1})

GC_79 = Coupling(name = 'GC_79',
                 value = '-((EPS1x1*MSigma*PMNS1x3*cmath.sqrt(2))/vev) - (EPS1x2*MSigma*PMNS2x3*cmath.sqrt(2))/vev - (EPS1x3*MSigma*PMNS3x3*cmath.sqrt(2))/vev',
                 order = {'QED':1})

GC_8 = Coupling(name = 'GC_8',
                value = '(ee**2*complex(0,1))/(2.*cw)',
                order = {'QED':2})

GC_80 = Coupling(name = 'GC_80',
                 value = '-((EPS1x2*MSigma*PMNS1x3*cmath.sqrt(2))/vev) - (EPS2x2*MSigma*PMNS2x3*cmath.sqrt(2))/vev - (EPS2x3*MSigma*PMNS3x3*cmath.sqrt(2))/vev',
                 order = {'QED':1})

GC_81 = Coupling(name = 'GC_81',
                 value = '-((EPS1x3*MSigma*PMNS1x3*cmath.sqrt(2))/vev) - (EPS2x3*MSigma*PMNS2x3*cmath.sqrt(2))/vev - (EPS3x3*MSigma*PMNS3x3*cmath.sqrt(2))/vev',
                 order = {'QED':1})

GC_82 = Coupling(name = 'GC_82',
                 value = '-((EPS1x3*MTA*PMNS1x3)/(vev*cmath.sqrt(2))) - (EPS2x3*MTA*PMNS2x3)/(vev*cmath.sqrt(2)) - (EPS3x3*MTA*PMNS3x3)/(vev*cmath.sqrt(2)) + (MTA*PMNS3x3*cmath.sqrt(2))/vev',
                 order = {'QED':1})

GC_83 = Coupling(name = 'GC_83',
                 value = '(-2*EPS1x1*MSigma*PMNS1x1*PMNS1x3)/vev - (2*EPS1x2*MSigma*PMNS1x3*PMNS2x1)/vev - (2*EPS1x2*MSigma*PMNS1x1*PMNS2x3)/vev - (2*EPS2x2*MSigma*PMNS2x1*PMNS2x3)/vev - (2*EPS1x3*MSigma*PMNS1x3*PMNS3x1)/vev - (2*EPS2x3*MSigma*PMNS2x3*PMNS3x1)/vev - (2*EPS1x3*MSigma*PMNS1x1*PMNS3x3)/vev - (2*EPS2x3*MSigma*PMNS2x1*PMNS3x3)/vev - (2*EPS3x3*MSigma*PMNS3x1*PMNS3x3)/vev',
                 order = {'QED':1})

GC_84 = Coupling(name = 'GC_84',
                 value = '(2*EPS1x1*complex(0,1)*MSigma*PMNS1x1*PMNS1x3)/vev + (2*EPS1x2*complex(0,1)*MSigma*PMNS1x3*PMNS2x1)/vev + (2*EPS1x2*complex(0,1)*MSigma*PMNS1x1*PMNS2x3)/vev + (2*EPS2x2*complex(0,1)*MSigma*PMNS2x1*PMNS2x3)/vev + (2*EPS1x3*complex(0,1)*MSigma*PMNS1x3*PMNS3x1)/vev + (2*EPS2x3*complex(0,1)*MSigma*PMNS2x3*PMNS3x1)/vev + (2*EPS1x3*complex(0,1)*MSigma*PMNS1x1*PMNS3x3)/vev + (2*EPS2x3*complex(0,1)*MSigma*PMNS2x1*PMNS3x3)/vev + (2*EPS3x3*complex(0,1)*MSigma*PMNS3x1*PMNS3x3)/vev',
                 order = {'QED':1})

GC_85 = Coupling(name = 'GC_85',
                 value = '(-2*EPS1x1*MSigma*PMNS1x2*PMNS1x3)/vev - (2*EPS1x2*MSigma*PMNS1x3*PMNS2x2)/vev - (2*EPS1x2*MSigma*PMNS1x2*PMNS2x3)/vev - (2*EPS2x2*MSigma*PMNS2x2*PMNS2x3)/vev - (2*EPS1x3*MSigma*PMNS1x3*PMNS3x2)/vev - (2*EPS2x3*MSigma*PMNS2x3*PMNS3x2)/vev - (2*EPS1x3*MSigma*PMNS1x2*PMNS3x3)/vev - (2*EPS2x3*MSigma*PMNS2x2*PMNS3x3)/vev - (2*EPS3x3*MSigma*PMNS3x2*PMNS3x3)/vev',
                 order = {'QED':1})

GC_86 = Coupling(name = 'GC_86',
                 value = '(2*EPS1x1*complex(0,1)*MSigma*PMNS1x2*PMNS1x3)/vev + (2*EPS1x2*complex(0,1)*MSigma*PMNS1x3*PMNS2x2)/vev + (2*EPS1x2*complex(0,1)*MSigma*PMNS1x2*PMNS2x3)/vev + (2*EPS2x2*complex(0,1)*MSigma*PMNS2x2*PMNS2x3)/vev + (2*EPS1x3*complex(0,1)*MSigma*PMNS1x3*PMNS3x2)/vev + (2*EPS2x3*complex(0,1)*MSigma*PMNS2x3*PMNS3x2)/vev + (2*EPS1x3*complex(0,1)*MSigma*PMNS1x2*PMNS3x3)/vev + (2*EPS2x3*complex(0,1)*MSigma*PMNS2x2*PMNS3x3)/vev + (2*EPS3x3*complex(0,1)*MSigma*PMNS3x2*PMNS3x3)/vev',
                 order = {'QED':1})

GC_87 = Coupling(name = 'GC_87',
                 value = '(-2*EPS1x1*MSigma*PMNS1x3**2)/vev - (4*EPS1x2*MSigma*PMNS1x3*PMNS2x3)/vev - (2*EPS2x2*MSigma*PMNS2x3**2)/vev - (4*EPS1x3*MSigma*PMNS1x3*PMNS3x3)/vev - (4*EPS2x3*MSigma*PMNS2x3*PMNS3x3)/vev - (2*EPS3x3*MSigma*PMNS3x3**2)/vev',
                 order = {'QED':1})

GC_88 = Coupling(name = 'GC_88',
                 value = '(2*EPS1x1*complex(0,1)*MSigma*PMNS1x3**2)/vev + (4*EPS1x2*complex(0,1)*MSigma*PMNS1x3*PMNS2x3)/vev + (2*EPS2x2*complex(0,1)*MSigma*PMNS2x3**2)/vev + (4*EPS1x3*complex(0,1)*MSigma*PMNS1x3*PMNS3x3)/vev + (4*EPS2x3*complex(0,1)*MSigma*PMNS2x3*PMNS3x3)/vev + (2*EPS3x3*complex(0,1)*MSigma*PMNS3x3**2)/vev',
                 order = {'QED':1})

GC_89 = Coupling(name = 'GC_89',
                 value = '-((EPS1x3*MTA)/vev)',
                 order = {'QED':1})

GC_9 = Coupling(name = 'GC_9',
                value = 'ee**2/(2.*cw)',
                order = {'QED':2})

GC_90 = Coupling(name = 'GC_90',
                 value = '(3*EPS1x3*complex(0,1)*MTA)/vev',
                 order = {'QED':1})

GC_91 = Coupling(name = 'GC_91',
                 value = '(EPS1x3*MTA)/vev',
                 order = {'QED':1})

GC_92 = Coupling(name = 'GC_92',
                 value = '-((EPS2x3*MTA)/vev)',
                 order = {'QED':1})

GC_93 = Coupling(name = 'GC_93',
                 value = '(3*EPS2x3*complex(0,1)*MTA)/vev',
                 order = {'QED':1})

GC_94 = Coupling(name = 'GC_94',
                 value = '(EPS2x3*MTA)/vev',
                 order = {'QED':1})

GC_95 = Coupling(name = 'GC_95',
                 value = '-0.5*(ee**2*vev)/cw',
                 order = {'QED':1})

GC_96 = Coupling(name = 'GC_96',
                 value = '(ee**2*vev)/(2.*cw)',
                 order = {'QED':1})

GC_97 = Coupling(name = 'GC_97',
                 value = '-2*complex(0,1)*lam*vev',
                 order = {'QED':1})

GC_98 = Coupling(name = 'GC_98',
                 value = '-6*complex(0,1)*lam*vev',
                 order = {'QED':1})

GC_99 = Coupling(name = 'GC_99',
                 value = '-0.25*(ee**2*vev)/sw**2',
                 order = {'QED':1})

