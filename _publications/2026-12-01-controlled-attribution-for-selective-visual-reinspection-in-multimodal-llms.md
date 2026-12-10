---
title: "Controlled Attribution for Selective Visual Reinspection in Multimodal LLMs"
collection: publications
category: manuscripts
pub_type: conference
permalink: /publication/controlled-attribution-for-selective-visual-reinspection-in-multimodal-llms
excerpt: "Multimodal large language models typically apply one visual processing path to questions with sharply different evidence requirements. A localized second view can reveal small objects or text, but it can also add cost, r…"
date: 2026-12-01
venue: "AAAI Conference on Artificial Intelligence (AAAI 2027), accepted"
authors: "Chenghao Yue; Yu Luo; Yuanlong Zhang"
image: /images/pubs/2026/controlled-attribution-for-selective-visual-reinspection-in-multimodal-llms.jpg
paperurl: "https://arxiv.org/abs/2612.02370"
doi: "10.48550/arXiv.2612.02370"
code_url: "https://github.com/detimage123/SVR"
citation: "Chenghao Yue, Yu Luo, Yuanlong Zhang (2026). Controlled Attribution for Selective Visual Reinspection in Multimodal LLMs. AAAI Conference on Artificial Intelligence (AAAI 2027), accepted"
---

## Abstract

Multimodal large language models typically apply one visual processing path to questions with sharply different evidence requirements. A localized second view can reveal small objects or text, but it can also add cost, remove global context, or induce a generic second-pass effect. Accuracy gains alone therefore leave the source of improvement ambiguous. We present a controlled study of selective visual reinspection for frozen multimodal models. Active utility records repairs of incorrect direct answers and harms to correct ones, while matched controls replace the question-conditioned crop with a repeated original image, center crop, or random crop. On the pooled detail-centric family, localized reinspection outperforms all three controls under cluster-aware tests, while confidence routing concentrates positive utility on selected examples. A fixed-answerer intervention raises InternVL3 accuracy when its self-predicted crop is replaced by a Qwen-predicted crop, indicating that localization quality is a major bottleneck on V*. MMVP and Diagram+Table reveal generic reconsideration and lost-context failure modes. Reinspection helps when the acquired view supplies relevant evidence without removing necessary context. The code is publicly available at https://github.com/detimage123/SVR.

## Links

- Paper: https://arxiv.org/abs/2612.02370
- DOI: https://doi.org/10.48550/arXiv.2612.02370
- Code: https://github.com/detimage123/SVR
