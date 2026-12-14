---
title: "Numerical relativity surrogate for gravitational waveforms from eccentric nonspinning black hole binaries"
authors:
  - "Ravichandran, Adhrit"
  - "Nee, Peter James"
  - "Islam, Tousif"
  - "Mitman, Keefe"
  - "Field, Scott E."
  - "Varma, Vijay"
  - "Boyle, Michael"
  - "Ceja, Andrea"
  - "Kidder, Lawrence E."
  - "Kumar, Prayush"
  - "Morales, Marlo"
  - "Pfeiffer, Harald P."
  - "Ramos-Buades, Antoni"
  - "Rink, Katie"
  - "Rütter, Hannes R."
  - "Scheel, Mark A."
  - "Shaikh, Md Arif"
  - "Tellez, Daniel"
jref:
doi:
date: 2026-12-11
arxiv: "2612.18088"
insp_recid: 3241515
used_spec: true
used_spectre:
no_auto_update:
abstract: |
  Eccentric compact binaries are expected to contribute to
  gravitational-wave observations by LIGO/Virgo/KAGRA and the future
  LISA mission, motivating fast and accurate waveform models. Yet
  eccentricity introduces oscillations on the orbital timescale that
  complicate traditional time-domain surrogate modeling. Recent work
  has shown that modeling the inspiral in the radial-phase domain
  aligns these oscillations across the parameter space, making the
  waveforms amenable to traditional surrogate modeling strategies. We
  utilize this new modeling technique to model the higher-order modes
  \((2,\pm1)\), \((2,0)\), \((3,\pm3)\), \((3,\pm2)\), \((3,\pm1)\),
  \((3,0)\), \((4,\pm4)\), \((4,\pm3)\), \((4,\pm2)\), \((5,\pm5)\),
  \((5,\pm4)\) for nonspinning eccentric binaries with mass ratios
  \(q\leq4\) and eccentricities \(\lesssim0.33\), where eccentricity
  is measured at \(t=-3000M\) relative to peak amplitude and \(M\) is
  the total mass. The training set for this model consists of \(168\)
  numerical relativity simulations, augmented with \(101\)
  duplications to enforce periodicity in the mean anomaly and to
  improve performance in the quasicircular limit. We also improve the
  accuracy of the dominant \((2,2)\) mode compared to previous
  eccentric surrogates. We find that this approach naturally carries
  over to the higher-order modes and that the surrogate model
  NRSurE_q4NoSpin faithfully reproduces the underlying numerical
  relativity waveforms, with maximum mismatches of \(2.84 \times
  10^{-4}\) and median mismatches of \(8.13 \times 10^{-6}\) across
  the parameter space. The NRSurE_q4NoSpin surrogate and the
  techniques used to build it paves the way for high-accuracy
  parameter estimation with eccentric models, leading to improved
  astrophysical inference and tests of general relativity.
---
