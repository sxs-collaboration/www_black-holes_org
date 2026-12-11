---
title: "Machine learning detection of nonaxisymmetric fast flavor instabilities in compact objects"
authors:
  - "Chakraborty, Madhurima"
  - "Abbar, Sajad"
  - "Wu, Meng-Ru"
  - "Foucart, Francois"
  - "Xiong, Zewei"
jref: "Phys.Rev.D 114, 123028 (2026)"
doi: "10.1103/pc47-c45r"
date: 2026-07-14
arxiv: "2607.12558"
insp_recid: 3180440
used_spec: true
used_spectre:
no_auto_update:
abstract: |
  Neutrinos in dense astrophysical environments such as core-collapse
  supernovae (CCSNe) and neutron star mergers can undergo fast flavor
  conversions, which could develop on extremely small scales. A
  necessary and sufficient condition for the occurrence of fast flavor
  instabilities is the presence of a zero crossing in the electron
  lepton number (ELN) angular distribution of neutrinos. In this work,
  we explore machine learning (ML) approaches to detect
  nonaxisymmetric ELN crossings in these environments, based on input
  features of the <math
  display="inline"><msub><mi>ν</mi><mi>e</mi></msub></math> and <math
  display="inline"><msub><mover accent="true"><mi>ν</mi><mo
  stretchy="false">¯</mo></mover><mi>e</mi></msub></math> zeroth and
  first angular moments. Overall, the ML models demonstrate relatively
  good generalizability for most of the unseen test datasets generated
  by various methods that do not assume the same underlying angular
  distributions as used in the training set. Interestingly, while the
  model’s performance is mediocre for an axisymmetric distribution
  dataset derived by solving the discretized Boltzmann transport
  equation under 1D CCSN background, imposing an artificial
  nonaxisymmetry improves the performance. We also find that for the
  flavor-equilibrated angular distributions, although our ML model
  trained based solely on ELN inputs performs poorly when the true
  crossings depend on the postequilibrated angular distributions of
  heavy-lepton neutrinos and antineutrinos, which become different, it
  delivers strong performance in detecting ELN crossings when the
  heavy-lepton neutrino and antineutrino distributions are
  artificially removed. This highlights the need for additional input
  features to further improve the model. This is a crucial step toward
  successfully integrating fast flavor conversions into large-scale
  CCSN and neutron star merger simulations.
---
