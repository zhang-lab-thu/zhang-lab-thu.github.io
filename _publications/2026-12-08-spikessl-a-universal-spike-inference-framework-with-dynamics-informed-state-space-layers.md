---
title: "SpikeSSL: A Universal Spike Inference Framework with Dynamics-Informed State-Space Layers"
collection: publications
category: manuscripts
pub_type: conference
permalink: /publication/spikessl-a-universal-spike-inference-framework-with-dynamics-informed-state-space-layers
excerpt: "Two-photon calcium imaging is a standard tool for recording large neural populations in vivo, yet inferring spikes accurately across the growing diversity of calcium indicators remains an open problem. Existing supervise…"
date: 2026-12-08
venue: "Conference on Neural Information Processing Systems (NeurIPS 2026)"
authors: "Chenghao Yue; Siming Xing; Shuran Liu; Angran Li; Yuanlong Zhang"
image: /images/pubs/2026/spikessl-a-universal-spike-inference-framework-with-dynamics-informed-state-space-layers.jpg
paperurl: "https://arxiv.org/abs/2610.11456"
doi: "10.48550/arXiv.2610.11456"
code_url: "https://github.com/detimage123/SpikeSSL"
citation: "Chenghao Yue, Siming Xing, Shuran Liu et al. (2026). SpikeSSL: A Universal Spike Inference Framework with Dynamics-Informed State-Space Layers. Conference on Neural Information Processing Systems (NeurIPS 2026)"
---

## Abstract

Two-photon calcium imaging is a standard tool for recording large neural populations in vivo, yet inferring spikes accurately across the growing diversity of calcium indicators remains an open problem. Existing supervised methods achieve reasonable in-domain accuracy but generalize poorly to unseen indicators, because different indicators induce distinct fluorescence kinetics and signal statistics while existing architectures remain relatively simple generic temporal regressors without dynamics-matched inductive bias. We propose SpikeSSL, a universal spike inference framework whose temporal backbone is a bank of bidirectional IIR state-space layers broadly motivated by calcium dynamics. A multi-modal conditioning encoder maps indicator identity, sampling rate, and trace-level signal statistics into a global conditioning vector that modulates the backbone via Adaptive Layer Normalization, while a heteroscedastic variance head provides calibrated per-frame uncertainty. On a benchmark with five fixed evaluation splits built from 33 public ground-truth datasets, SpikeSSL achieves state-of-the-art performance in both in-domain and zero-shot leave-one-indicator-out settings. We also develop a biophysical simulation pipeline capable of generating paired fluorescence-spike traces with systematically varied kinetic parameters, spike statistics, response nonlinearities, baseline drift, and noise. Using this pipeline, we synthesize approximately 11,000 simulated traces. Augmenting training with these data effectively closes the cross-indicator domain gap and improves zero-shot generalization. Code is publicly available at https://github.com/detimage123/SpikeSSL.

## Links

- Paper: https://arxiv.org/abs/2610.11456
- DOI: https://doi.org/10.48550/arXiv.2610.11456
- Code: https://github.com/detimage123/SpikeSSL
- NeurIPS 2026 poster: https://neurips.cc/virtual/2026/poster/153966
