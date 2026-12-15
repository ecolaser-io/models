# D-FINE-N

- Upstream: https://github.com/Peterande/D-FINE at commit
  `c09540b2475cc6eff45b1e1322bbb28eea19bb26`
- Weights: `dfine_n_coco.pth` from
  https://github.com/Peterande/storage/releases/tag/dfinev1.0 (COCO)
- Export: the upstream `tools/deployment/export_onnx.py` with
  `configs/dfine/dfine_hgnetv2_n_coco.yml`, ONNX opset 18, merged into one
  file. The graph is not simplified.
- Inputs: `images` (1×3×640×640, RGB, 0–1) and `orig_target_sizes`
  (1×2, int64). Outputs: `labels`, `boxes` (corners, in that size),
  `scores`.
- Labels are the 80 COCO class indices: 0 person, 14 bird.
- License: Apache-2.0 (`LICENSE`), unchanged from upstream.
- File: `dfine_n.onnx`, 17,169,267 bytes, SHA-256
  `3a123287df2023161ab9373d3d04ec92875c0aaff86eff5b5b4c30066c302c1c`.
