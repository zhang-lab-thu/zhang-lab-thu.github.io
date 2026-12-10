---
title: "CalM: A Self-Supervised Foundation Model for Population Dynamics in Calcium Imaging Data"
collection: publications
category: manuscripts
pub_type: conference
permalink: /publication/calm-a-self-supervised-foundation-model-for-population-dynamics-in-calcium-imaging-data
excerpt: "Recent work suggests that large-scale, multi-animal modeling can significantly improve neural recording analysis. However, for functional calcium traces, existing approaches remain task-specific, limiting transfer across…"
date: 2026-09-29
venue: "Proceedings of the 43rd International Conference on Machine Learning"
authors: "Xinhong Xu; Yimeng Zhang; Qichen Qian; Yuanlong Zhang"
image: /images/pubs/2026/calm-a-self-supervised-foundation-model-for-population-dynamics-in-calcium-imaging-data.jpg
paperurl: "https://proceedings.mlr.press/v306/xu26ci.html"
code_url: "https://github.com/TSuXinH/CalM"
citation: "Xinhong Xu, Yimeng Zhang, Qichen Qian et al. (2026). CalM: A Self-Supervised Foundation Model for Population Dynamics in Calcium Imaging Data. Proceedings of the 43rd International Conference on Machine Learning"
---

## Abstract

Recent work suggests that large-scale, multi-animal modeling can significantly improve neural recording analysis. However, for functional calcium traces, existing approaches remain task-specific, limiting transfer across common neuroscience objectives. To address this challenge, we propose CalM, a self-supervised neural foundation model trained solely on neuronal calcium traces and adaptable to multiple downstream tasks, including forecasting and decoding. Our key contribution is a pretraining framework, composed of a high-performance tokenizer mapping single-neuron traces into a shared discrete vocabulary, and a dual-axis autoregressive transformer modeling dependencies along both the neural and the temporal axis. We evaluate CalM on a large-scale, multi-animal, multi-session dataset. On the neural population dynamics forecasting task, CalM achieves competitive performance against strong specialized baselines after pretraining. With a task-specific head, CalM further adapts to the behavior decoding task and achieves superior results compared with supervised decoding models. Moreover, linear analyses of CalM representations reveal interpretable functional structures beyond predictive accuracy. Taken together, we propose a novel and effective self-supervised pretraining paradigm for foundation models based on calcium traces, paving the way for scalable pretraining and broad applications in functional neural analysis. Code is released at https://github.com/TSuXinH/CalM.

## Links

- Paper: https://proceedings.mlr.press/v306/xu26ci.html
- arXiv: https://arxiv.org/abs/2604.04958
- Code: https://github.com/TSuXinH/CalM
- ICML 2026 poster: https://icml.cc/virtual/2026/poster/63975
