# ECCV コーパス：対象論文と集計の方法

このファイルには、プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字の出どころと、読むときの注意をまとめる。作成日は 2026-12-01。

## 出典

- **採択区分と要旨**：ECCV 公式バーチャルサイトの `eccv-2026-orals-posters.json` と `eccv-2026-abstracts.json`。
  - ECCV 2026 の `decision` 欄は、全論文が "Accept Poster"。
  - Oral と Spotlight は、発表枠（`eventtype` が Oral / Spotlight）で決まる。
  - 内訳は Oral 28 本、Spotlight 135 本、Poster 2,671 本（採択は計 2,834 本）。
- **本文**：JSON の `paper_pdf_url` が指す PDF。公式バーチャルサイトのメディアサーバー（media.eventhosts.cc）にある。
  - 2026-12-01 の時点では、ECCV 2026 は ECVA の公開版（ecva.net の papers.php）にまだ載っていなかった。
  - 投稿・査読は OpenReview で行われたが、OpenReview は使っていない。
- **形式の規定**（2026-12-01 確認）：
  - eccv.ecva.net の 2026 年の Author Guide・Call for Papers・Submission Policies・Reviewer Guide・Ethics Guidelines・FAQ・Author Practices
  - 比較用の 2024 年の同じページ
  - 公式の LaTeX キット（GitHub の paolo-favaro/paper-template。読むだけで、取得はしていない）

**2026 年だけにした理由**：ECCV は偶数年だけの開催で、対象の 2025〜2026 年にある回は ECCV 2026 だけだった。ECCV 2024（Oral 200 本、ecva.net に公開版あり）を足す案もあったが、ユーザーと相談して 2026 年だけにした。`scripts/corpus.py` の `VENUES` には `eccv2024` も登録してあるので、同じ手順で足せる。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 60（Oral 28 本すべて + Spotlight 32） | Spotlight は無作為に抽出した（seed 0。`scripts/corpus.py stats` / `families`）。ユーザーが 60 本（約 0.8 GB）を選んだ |
| 本文以外の見出し（Limitations、社会的影響、謝辞）と参考文献の開始ページ | 60 | PDF を消す前に、全ページで見出しを探した |
| 精読 | 40（Oral 20 + Spotlight 20） | 精読エージェント 5 体が 8 本ずつ読んだ。依頼文は `references/analyst_brief.md` を元に、ECCV 用の観点を足したもの（番号の引用、14 ページと補足資料、図の比重、CV の評価、限界、再現性） |
| 要旨とタイトルの比較 | 2,834 | 最高評価（Oral 28 + Spotlight 135 = 163 本）とそれ以外（2,671 本）。最高評価が 163 本と少ないので、ICLR・NeurIPS より差の検出力が低い |

本文の抽出は ICCV と同じ方法による（`../iccv/corpus.md` の「本文の抽出」）。ECCV ならではの点は次のとおり。
- ECCV の PDF は LNCS の 1 段組なので、ページごとに段組を判定する処理で読む。
- このプロファイルを作るときに、2 ページ目以降の柱を落とす処理を `pdf_to_struct` に足した（奇数ページは「短いタイトル + ページ番号」、偶数ページは「ページ番号 + 著者名 et al.」）。
  - 最初の抽出では 7 本で、柱が節の見出しとして切り出されていた。
  - 処理を直してから、その 7 本だけ PDF を取り直して抽出し直した。
- LNCS の箇条書きの記号（–）を、序論の貢献の箇条書きとして数えるようにした。
- 本文に付録は無く（2026 年の規定）、補足資料は別のファイルなので入っていない。
- PDF はテキスト化と見出しの確認が済んだ後に消した。

## 限界

- **相関であって因果ではない**。分野の偏りを含む（Oral は 3D 再構成・計算イメージング・動画・基盤モデルの解釈の 4 セッション）。
- **1 回（2026）だけ**で、Oral は 28 本しかない。要旨の比較は最高評価 163 本なので、z の値は ICLR（820 本）より小さく出る。傾向として読む。
- 本文は 60 本。節の分量や頻度の割合は ±6–12 ポイント程度の誤差を見込む。
- 抽出の乱れが少しある（図の中の文字、表の見出し、数式の断片）。柱の取りこぼしは段落 3 か所だけ。
- 本文の比較は最高評価の論文の中だけで、Poster の本文とは比べていない。比べたのは要旨とタイトルだけ。

## 対象論文（本文を集計した 60 本。✓ は精読した 40 本）

リンクは公式バーチャルサイトの PDF。

| # | 区分 | 発表セッション | タイトル | 精読 |
| --- | --- | --- | --- | --- |
| 1 | Oral | Computational Imaging, Shape Recovery and Camera Geometry | [A second-order theory of texture for depth from focus](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1509.pdf) |  |
| 2 | Oral | Computational Imaging, Shape Recovery and Camera Geometry | [Broadband Wide Field of View Imaging with Computational Mirrors](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1825.pdf) | ✓ |
| 3 | Oral | Vision Foundation Models: Interpretability and Reasoning | [Chain-of-Visual-Thought: Teaching VLMs to See and Think Better with Continuous Visual Tokens](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5952.pdf) | ✓ |
| 4 | Oral | Computational Imaging, Shape Recovery and Camera Geometry | [Cross-View Yaw Estimation in Location Uncertainty with Line-Aligning Yaw Scoring](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6438.pdf) | ✓ |
| 5 | Oral | Video Understanding, Generation and Multimodal Learning | [Delving into Latent Spectral Biasing of Video VAEs for Superior Diffusability](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7577.pdf) | ✓ |
| 6 | Oral | Video Understanding, Generation and Multimodal Learning | [FEEL (Force-Enhanced Egocentric Learning): A Dataset for Physical Action Understanding](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/11659.pdf) | ✓ |
| 7 | Oral | 3D Reconstruction, Registration and Scene Modeling | [GaussianGPT: Towards Autoregressive 3D Gaussian Scene Generation](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6252.pdf) | ✓ |
| 8 | Oral | 3D Reconstruction, Registration and Scene Modeling | [Geometric Context Transformer for Streaming 3D Reconstruction](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1662.pdf) |  |
| 9 | Oral | 3D Graphics and Geometric Representations | [Heat Kernel Textures -- the Geodesic Gaussians That Do Not Splat](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/2392.pdf) | ✓ |
| 10 | Oral | Video Understanding, Generation and Multimodal Learning | [Keep It Simple: Multi-Key Episodic Memory Retrieval for Ultra-Long Video Understanding](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10831.pdf) | ✓ |
| 11 | Oral | 3D Reconstruction, Registration and Scene Modeling | [LSRM: High-Fidelity Object-Centric Reconstruction via Scaled Context Windows](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7394.pdf) | ✓ |
| 12 | Oral | Vision Foundation Models: Interpretability and Reasoning | [Make Geometry Matter for Spatial Reasoning](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/482.pdf) | ✓ |
| 13 | Oral | 3D Graphics and Geometric Representations | [MIMFlow: Integrating Masked Image Modeling with Normalizing Flows for End-to-End Image Generation](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/2272.pdf) | ✓ |
| 14 | Oral | 3D Graphics and Geometric Representations | [NURBS Splatting: A Unified Differentiable Rendering Framework for Vector Graphics](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5004.pdf) |  |
| 15 | Oral | Video Understanding, Generation and Multimodal Learning | [OmniForcing: Unleashing Real-time Joint Audio-Visual Generation](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9084.pdf) | ✓ |
| 16 | Oral | Video Understanding, Generation and Multimodal Learning | [OmniScript: Towards Audio-Visual Script Generation for Long-Form Cinematic Video](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9919.pdf) | ✓ |
| 17 | Oral | Computational Imaging, Shape Recovery and Camera Geometry | [Poppy: Polarization-Based Plug-and-Play Guidance for Enhancing Surface Normal Estimation](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/11190.pdf) | ✓ |
| 18 | Oral | Computational Imaging, Shape Recovery and Camera Geometry | [PRISM-VO: Scale-Aware Visual Odometry Using Photometric Plenoptic Bundle Adjustment](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/597.pdf) | ✓ |
| 19 | Oral | Computational Imaging, Shape Recovery and Camera Geometry | [Provable and Robust Wavefront Sensing via Self-Reference Interferometry](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/11310.pdf) | ✓ |
| 20 | Oral | 3D Reconstruction, Registration and Scene Modeling | [Register Any Point: Scaling 3D Point Cloud Registration by Flow Matching](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8349.pdf) | ✓ |
| 21 | Oral | 3D Graphics and Geometric Representations | [Repurposing Geometric Foundation Models for Multi-view Diffusion](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/12.pdf) |  |
| 22 | Oral | 3D Reconstruction, Registration and Scene Modeling | [Seeing Through the Weights: Privacy Leakage in Scene Coordinate Regression](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9480.pdf) | ✓ |
| 23 | Oral | Vision Foundation Models: Interpretability and Reasoning | [Steerable Vision Transformers](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/14503.pdf) |  |
| 24 | Oral | 3D Graphics and Geometric Representations | [TriFlow: Generating Artist-Like 3D Mesh Topology via Nearest-Vertex Vector Fields](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9894.pdf) |  |
| 25 | Oral | Vision Foundation Models: Interpretability and Reasoning | [Understanding Geometric Representations in Self-Supervised Vision Transformers via Subspace Intervention](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7101.pdf) |  |
| 26 | Oral | 3D Reconstruction, Registration and Scene Modeling | [Volume Transformer: Revisiting Vanilla Transformers for 3D Scene Understanding](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/13401.pdf) | ✓ |
| 27 | Oral | Vision Foundation Models: Interpretability and Reasoning | [What CLIP Knows but Cannot Say: Recovering Negation from Frozen Intermediate Features](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10575.pdf) | ✓ |
| 28 | Oral | Vision Foundation Models: Interpretability and Reasoning | [World Knowledge in the Weights: Reading Concept Circuits of Vision Transformers](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8168.pdf) |  |
| 29 | Spotlight | Video Generation, Avatars & Dynamic Scene Modeling | [CameraAnything: Refilming Videos with Arbitrary Camera Control](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/3720.pdf) | ✓ |
| 30 | Spotlight | 3D Reconstruction, Gaussian Splatting & Neural Rendering | [CubicSplat: Differentiable Vector Graphics via Error-Bounded Forward Relaxation](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10347.pdf) |  |
| 31 | Spotlight | Visual Recognition, Tracking & Anomaly Detection | [Divide and Align: Disentangled Vision-Language Learning for Text-Based Person Anomaly Search](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1730.pdf) | ✓ |
| 32 | Spotlight | Multimodal Models: Video, Documents & Cross-Sensor Learning | [DoCoG: Mask-based Multi-Type Grounded Chain-of-Thought for Document QA](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/2640.pdf) |  |
| 33 | Spotlight | 3D Reconstruction, Gaussian Splatting & Neural Rendering | [DreamWorld: Geometry-Grounded Video Diffusion for 3D-Consistent World Modeling](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/13755.pdf) | ✓ |
| 34 | Spotlight | Visual Generation, Editing & Diffusion Models | [Dress-ED: Instruction-Guided Editing for Virtual Try-On and Try-Off](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8117.pdf) | ✓ |
| 35 | Spotlight | Visual Generation, Editing & Diffusion Models | [EditHF-1M: A Million-Scale Rich Human Preference Feedback for Image Editing](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4262.pdf) |  |
| 36 | Spotlight | Geometry, Localization, Matching & Motion | [Face Anything: 4D Face Reconstruction from Any Image Sequence](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6146.pdf) | ✓ |
| 37 | Spotlight | Robustness, Privacy & Learning Foundations | [Generating Multi-view Adversarial Examples for Visual Geometry Grounded Transformer](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5568.pdf) | ✓ |
| 38 | Spotlight | Embodied AI, Robotics & Autonomous Driving | [Humanoid Whole-Body Manipulation via Active Spatial Brain and Generalizable Action Cerebellum](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/2930.pdf) |  |
| 39 | Spotlight | Visual Recognition, Tracking & Anomaly Detection | [Instance Segmentation as Tracking: A New Paradigm for Multi-Small-Object Tracking with Event Cameras](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7422.pdf) | ✓ |
| 40 | Spotlight | Vision-Language Models & Visual Foundation Models | [Learning to Deny: Action Denial in Multimodal Large Language Models](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/3692.pdf) |  |
| 41 | Spotlight | Geometry, Localization, Matching & Motion | [LoMa: Local Feature Matching Revisited](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4391.pdf) | ✓ |
| 42 | Spotlight | Robustness, Privacy & Learning Foundations | [LoRC: Detecting AI-Generated Images via Low-Rank Collapse in the Semantic-Residual Space](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/12039.pdf) | ✓ |
| 43 | Spotlight | Computational, Medical & Scientific Imaging | [Mimicking Radiologists: A Coarse-to-Fine Framework with Structural Sparse Tokens for Dual-LLM Computed Tomography Report Generation](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9339.pdf) |  |
| 44 | Spotlight | Vision-Language Models & Visual Foundation Models | [Molmo-Point: Better Pointing for VLMs with Grounding Tokens](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8311.pdf) | ✓ |
| 45 | Spotlight | Robustness, Privacy & Learning Foundations | [Multi-Anchor Distillation with Text-Guided Analytic Classifier for Continual Learning](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/337.pdf) | ✓ |
| 46 | Spotlight | Video Generation, Avatars & Dynamic Scene Modeling | [OmniDance: Multimodal Driven Dance Video Generation with Large-scale Internet Data](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5047.pdf) |  |
| 47 | Spotlight | Video Generation, Avatars & Dynamic Scene Modeling | [OmniFace: Bridging the Image-to-Video Gap for High-Fidelity Face Swapping via Diffusion Transformer](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/211.pdf) |  |
| 48 | Spotlight | Robustness, Privacy & Learning Foundations | [On the Reliability of Cue Conflict and Beyond](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/11650.pdf) | ✓ |
| 49 | Spotlight | Embodied AI, Robotics & Autonomous Driving | [Physically Grounded 3D Generative Reconstruction under Hand Occlusion using Proprioception and Multi-Contact Touch](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7409.pdf) | ✓ |
| 50 | Spotlight | Robustness, Privacy & Learning Foundations | [Proteus: Model Leakage-Induced Adversarial Attack in Federated Learning](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6922.pdf) | ✓ |
| 51 | Spotlight | Visual Generation, Editing & Diffusion Models | [Push–Pull Attentional Anchoring for Diffusion Concept Erasure](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/3977.pdf) |  |
| 52 | Spotlight | Visual Recognition, Tracking & Anomaly Detection | [QVAM: Query-guided View-aware Adaptive Modulation for Aerial-Ground Person Re-Identification](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1275.pdf) |  |
| 53 | Spotlight | 3D Reconstruction, Gaussian Splatting & Neural Rendering | [ReSplat: Learning Recurrent Gaussian Splatting](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/55.pdf) | ✓ |
| 54 | Spotlight | Geometry, Localization, Matching & Motion | [Rolling Shutter Camera Self-Calibration](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8057.pdf) | ✓ |
| 55 | Spotlight | Computational, Medical & Scientific Imaging | [RPM-Distill: Physiology-guided Adaptive Cross-modal Distillation for Robust Remote Physiological Measurement](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10941.pdf) | ✓ |
| 56 | Spotlight | Vision-Language Models & Visual Foundation Models | [SOCO: Benchmarking Semantic Object Correspondence in Vision Foundation Models](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/349.pdf) |  |
| 57 | Spotlight | Robustness, Privacy & Learning Foundations | [Spectral Gating via Damped Oscillations for Adaptive Implicit Neural Representations](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5644.pdf) | ✓ |
| 58 | Spotlight | Embodied AI, Robotics & Autonomous Driving | [VIPS: Vehicle-Infrastructure Cooperative Planning Benchmark via Pseudo-Simulation](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/3137.pdf) |  |
| 59 | Spotlight | 3D Reconstruction, Gaussian Splatting & Neural Rendering | [Wat3R: Underwater 3D Geometry Learning without Underwater Annotations](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9124.pdf) | ✓ |
| 60 | Spotlight | Vision-Language Models & Visual Foundation Models | [Why Far Looks Up: Probing Spatial Representation in Vision-Language Models](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10791.pdf) | ✓ |
