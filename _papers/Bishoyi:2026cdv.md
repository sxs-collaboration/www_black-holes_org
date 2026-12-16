---
title: "Superconvergent discontinuous Galerkin solver for the s=+/-2 Bardeen-Press equation with eccentric point-particle sources"
authors:
  - "Bishoyi, Som Dev"
  - "Field, Scott E."
  - "Khanna, Gaurav"
  - "Gottlieb, Sigal"
  - "Vishal, Manas"
jref:
doi:
date: 2026-12-14
arxiv: "2612.21898"
insp_recid: 3242690
used_spec:
used_spectre:
no_auto_update:
abstract: |
  Accurate gravitational waveforms from extreme-mass-ratio inspirals
  are needed to interpret signals from future space-based
  gravitational wave detectors. We develop a time-domain discontinuous
  Galerkin (DG) solver for the Bardeen-Press equation (the \(a=0\)
  Teukolsky equation) to model gravitational waves from a small black
  hole on an eccentric orbit around a much more massive Schwarzschild
  black hole. Modeling the secondary as a point particle introduces
  first and second derivatives of the Dirac delta distribution.
  Distributional field redefinitions reduce the source to a Dirac
  delta distribution, which we incorporate through a modified
  numerical flux. We formulate the problem in Boyer-Lindquist
  coordinates and evolve it on a particle-adapted moving grid. This
  treatment yields global spectral accuracy even at the source's
  location. To obtain stable evolutions, we impose inner and outer
  radiation boundary conditions that suppress the spurious growth
  associated with inaccurate boundary treatments in earlier
  Boyer-Lindquist solvers. We then use asymptotic waveform evaluation
  kernels to recover the signals at null infinity and the horizon from
  a finite computational domain. We test circular and eccentric orbits
  and multiple harmonic modes, obtaining energy fluxes that agree with
  independent frequency-domain results to better than \(10^{-10}\) in
  relative error. We also observe superconvergence in quantities
  measured at future null infinity. These results suggest that the
  method could support gravitational self-force calculations and
  efficient generation of accurate numerical waveforms for
  extreme-mass-ratio inspirals.
---
