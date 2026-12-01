# CVPR コーパス：対象論文と集計の方法

このファイルは、プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字がどこから来たかと、読むときの注意をまとめたもの。作成日は 2026-12-01。

## 出典

ICCV と同じく、Oral と Highlight を最高評価とした。区分の記録の場所が年で違ったので、`scripts/corpus.py` に `marks`（公式ページから拾ったタイトルで区分を付ける仕組み）を足して見分けた。

**CVPR 2025**（採択 2,871 本）
- 名簿と要旨：公式バーチャルサイトの `cvpr-2025-orals-posters.json`。`decision` 欄は空。
- Oral：発表枠（`eventtype` が Oral）で見分けた。95 本。うち 1 本は Open Access のタイトルと照合できず、本文の抽出の対象は 94 本。要旨の比較には 95 本すべてを使った。
- Highlight：Accepted Papers のページの Highlight のアイコンで見分けた。388 本。

**CVPR 2026**（採択 4,042 本）
- 名簿：CVF Open Access の一覧ページ。miniconf JSON に 200 本しか入っていなかったため。
- Oral：バーチャルサイトの Oral セッションのページ。141 本。
- Highlight：受賞ページ（awards_detail）の "Highlight"。575 本のうち 564 本のタイトルが照合できた。
- 要旨は公開データに無い。

**本文と規定**
- 本文：CVF Open Access の PDF。OpenReview は使っていない。
- 形式の規定：cvpr.thecvf.com の 2025・2026 年の Author Guidelines・Call for Papers・Reviewer Guidelines と、2025 年の Ethics Guidelines（2026-12-01 確認）。2026 年の倫理の規定は Author Guidelines の中にある。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 60（各年 Oral 15・Highlight 15） | 年と区分ごとに無作為に抽出した（seed 0。`scripts/corpus.py stats` / `families`）。ユーザーが 60 本（約 0.5 GB）を選んだ |
| Limitations・社会的影響の見出し、参考文献の開始ページ | 60 | PDF を消す前に、全ページで見出しを探した |
| 精読 | 40（各年・各区分 10 本） | 精読エージェントが 8 本ずつ 5 組を読んだ（依頼文の指し方があいまいで 1 組を 2 回読んだので、読み残した 1 組を別のエージェントが読んだ。2 回目の読みも統合に使った）。依頼文は `references/analyst_brief.md` を元に CVPR 用の観点を足したもの（番号の引用、8 ページと補足資料、図の比重、CV の評価、限界、再現性） |
| 要旨の比較 | 2,871（2025 年だけ） | 最高評価 483 本 vs それ以外 2,388 本。2026 年は要旨の公開データが無いので入れていない |
| タイトルの比較 | 6,913（2025 + 2026） | 最高評価 1,188 本 vs それ以外 5,725 本 |
| ICCV との比較 | ICCV 2025 の 128 本 | ICCV のプロファイルを作ったときのコーパスで、同じ指標を数えた |

**本文の抽出**
- ICCV と同じ方法（`../iccv/corpus.md`）。CVF の 2 段組。
- 参考文献は 60 本すべてで 9 ページ目から始まる（本文 8 ページを使い切る）。
- 補足資料は別のファイルなので入っていない。
- CVF の PDF 名はタイトルを含んで長く、Windows のパス長の上限を超えた。このときに、`fetch` が長い名前を「先頭 60 字 + ハッシュ」に縮める処理を足した。
- 2026 年は公式の要旨が無いので、要旨の語数は本文から抽出した Abstract の節で数えた（`stats` にこの処理を足した）。
- PDF はテキスト化と見出しの確認が済んだ後に消した。

## 限界

- **相関であって因果ではない**。分野の偏りを含む。
- 要旨の比較は 2025 年だけ。
- Highlight の基準は 2 年で同じとは限らない。2026 年の規定には "Highlight" の語が無く、受賞ページの分類による。
- 2026 年の Highlight は、11 本のタイトルが Open Access と照合できなかった。
- 本文は 60 本。節の分量や頻度の割合は、±6–12 ポイント程度の誤差を見込む。
- 本文の比較は最高評価の論文の中だけで、Poster の本文とは比べていない。比べたのは要旨とタイトルだけ。
- 抽出の乱れが少しある。60 本中 2 本は、序論の見出しを取りこぼした。

## 対象論文（本文を集計した 60 本。✓ は精読した 40 本）

| # | 年 | 区分 | タイトル | 精読 |
| --- | --- | --- | --- | --- |
| 1 | 2025 | Oral | [Birth and Death of a Rose](https://openaccess.thecvf.com/content/CVPR2025/html/Geng_Birth_and_Death_of_a_Rose_CVPR_2025_paper.html) |  |
| 2 | 2025 | Oral | [CleanDIFT: Diffusion Features without Noise](https://openaccess.thecvf.com/content/CVPR2025/html/Stracke_CleanDIFT_Diffusion_Features_without_Noise_CVPR_2025_paper.html) | ✓ |
| 3 | 2025 | Oral | [Closed-Loop Supervised Fine-Tuning of Tokenized Traffic Models](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Closed-Loop_Supervised_Fine-Tuning_of_Tokenized_Traffic_Models_CVPR_2025_paper.html) | ✓ |
| 4 | 2025 | Oral | [Convex Relaxation for Robust Vanishing Point Estimation in Manhattan World](https://openaccess.thecvf.com/content/CVPR2025/html/Liao_Convex_Relaxation_for_Robust_Vanishing_Point_Estimation_in_Manhattan_World_CVPR_2025_paper.html) | ✓ |
| 5 | 2025 | Oral | [Descriptor-In-Pixel : Point-Feature Tracking For Pixel Processor Arrays](https://openaccess.thecvf.com/content/CVPR2025/html/Bose_Descriptor-In-Pixel__Point-Feature_Tracking_For_Pixel_Processor_Arrays_CVPR_2025_paper.html) | ✓ |
| 6 | 2025 | Oral | [DiffFNO: Diffusion Fourier Neural Operator](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_DiffFNO_Diffusion_Fourier_Neural_Operator_CVPR_2025_paper.html) |  |
| 7 | 2025 | Oral | [Enhancing Diversity for Data-free Quantization](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_Enhancing_Diversity_for_Data-free_Quantization_CVPR_2025_paper.html) | ✓ |
| 8 | 2025 | Oral | [Gromov–Wasserstein Problem with Cyclic Symmetry](https://openaccess.thecvf.com/content/CVPR2025/html/Takeda_Gromov-Wasserstein_Problem_with_Cyclic_Symmetry_CVPR_2025_paper.html) | ✓ |
| 9 | 2025 | Oral | [Improving Diffusion Inverse Problem Solving with Decoupled Noise Annealing](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Improving_Diffusion_Inverse_Problem_Solving_with_Decoupled_Noise_Annealing_CVPR_2025_paper.html) |  |
| 10 | 2025 | Oral | [Keep the Balance: A Parameter-Efficient Symmetrical Framework for RGB+X Semantic Segmentation](https://openaccess.thecvf.com/content/CVPR2025/html/Cai_Keep_the_Balance_A_Parameter-Efficient_Symmetrical_Framework_for_RGBX_Semantic_CVPR_2025_paper.html) | ✓ |
| 11 | 2025 | Oral | [Minority-Focused Text-to-Image Generation via Prompt Optimization](https://openaccess.thecvf.com/content/CVPR2025/html/Um_Minority-Focused_Text-to-Image_Generation_via_Prompt_Optimization_CVPR_2025_paper.html) | ✓ |
| 12 | 2025 | Oral | [MV-DUSt3R+: Single-Stage Scene Reconstruction from Sparse Views In 2 Seconds](https://openaccess.thecvf.com/content/CVPR2025/html/Tang_MV-DUSt3R_Single-Stage_Scene_Reconstruction_from_Sparse_Views_In_2_Seconds_CVPR_2025_paper.html) | ✓ |
| 13 | 2025 | Oral | [Q-Eval-100K: Evaluating Visual Quality and Alignment Level for Text-to-Vision Content](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Q-Eval-100K_Evaluating_Visual_Quality_and_Alignment_Level_for_Text-to-Vision_Content_CVPR_2025_paper.html) |  |
| 14 | 2025 | Oral | [TacoDepth: Towards Efficient Radar-Camera Depth Estimation with One-stage Fusion](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_TacoDepth_Towards_Efficient_Radar-Camera_Depth_Estimation_with_One-stage_Fusion_CVPR_2025_paper.html) | ✓ |
| 15 | 2025 | Oral | [Video-XL: Extra-Long Vision Language Model for Hour-Scale Video Understanding](https://openaccess.thecvf.com/content/CVPR2025/html/Shu_Video-XL_Extra-Long_Vision_Language_Model_for_Hour-Scale_Video_Understanding_CVPR_2025_paper.html) |  |
| 16 | 2025 | Highlight | [Comprehensive Information Bottleneck for Unveiling Universal Attribution to Interpret Vision Transformers](https://openaccess.thecvf.com/content/CVPR2025/html/Hong_Comprehensive_Information_Bottleneck_for_Unveiling_Universal_Attribution_to_Interpret_Vision_CVPR_2025_paper.html) |  |
| 17 | 2025 | Highlight | [Dataset Distillation with Neural Characteristic Function: A Minmax Perspective](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_Dataset_Distillation_with_Neural_Characteristic_Function_A_Minmax_Perspective_CVPR_2025_paper.html) | ✓ |
| 18 | 2025 | Highlight | [Electromyography-Informed Facial Expression Reconstruction for Physiological-Based Synthesis and Analysis](https://openaccess.thecvf.com/content/CVPR2025/html/Buchner_Electromyography-Informed_Facial_Expression_Reconstruction_for_Physiological-Based_Synthesis_and_Analysis_CVPR_2025_paper.html) | ✓ |
| 19 | 2025 | Highlight | [Flash3D: Super-scaling Point Transformers through Joint Hardware-Geometry Locality](https://openaccess.thecvf.com/content/CVPR2025/html/Chen_Flash3D_Super-scaling_Point_Transformers_through_Joint_Hardware-Geometry_Locality_CVPR_2025_paper.html) | ✓ |
| 20 | 2025 | Highlight | [How Do I Do That? Synthesizing 3D Hand Motion and Contacts for Everyday Interactions](https://openaccess.thecvf.com/content/CVPR2025/html/Prakash_How_Do_I_Do_That_Synthesizing_3D_Hand_Motion_and_CVPR_2025_paper.html) |  |
| 21 | 2025 | Highlight | [ICP: Immediate Compensation Pruning for Mid-to-high Sparsity](https://openaccess.thecvf.com/content/CVPR2025/html/Luo_ICP_Immediate_Compensation_Pruning_for_Mid-to-high_Sparsity_CVPR_2025_paper.html) | ✓ |
| 22 | 2025 | Highlight | [MASH-VLM: Mitigating Action-Scene Hallucination in Video-LLMs through Disentangled Spatial-Temporal Representations](https://openaccess.thecvf.com/content/CVPR2025/html/Bae_MASH-VLM_Mitigating_Action-Scene_Hallucination_in_Video-LLMs_through_Disentangled_Spatial-Temporal_Representations_CVPR_2025_paper.html) | ✓ |
| 23 | 2025 | Highlight | [MATCHA: Towards Matching Anything](https://openaccess.thecvf.com/content/CVPR2025/html/Xue_MATCHA_Towards_Matching_Anything_CVPR_2025_paper.html) |  |
| 24 | 2025 | Highlight | [Meta-Learning Hyperparameters for Parameter Efficient Fine-Tuning](https://openaccess.thecvf.com/content/CVPR2025/html/Tian_Meta-Learning_Hyperparameters_for_Parameter_Efficient_Fine-Tuning_CVPR_2025_paper.html) | ✓ |
| 25 | 2025 | Highlight | [NexusGS: Sparse View Synthesis with Epipolar Depth Priors in 3D Gaussian Splatting](https://openaccess.thecvf.com/content/CVPR2025/html/Zheng_NexusGS_Sparse_View_Synthesis_with_Epipolar_Depth_Priors_in_3D_CVPR_2025_paper.html) |  |
| 26 | 2025 | Highlight | [OmniSplat: Taming Feed-Forward 3D Gaussian Splatting for Omnidirectional Images with Editable Capabilities](https://openaccess.thecvf.com/content/CVPR2025/html/Lee_OmniSplat_Taming_Feed-Forward_3D_Gaussian_Splatting_for_Omnidirectional_Images_with_CVPR_2025_paper.html) | ✓ |
| 27 | 2025 | Highlight | [Spatial457: A Diagnostic Benchmark for 6D Spatial Reasoning of Large Mutimodal Models](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_Spatial457_A_Diagnostic_Benchmark_for_6D_Spatial_Reasoning_of_Large_CVPR_2025_paper.html) | ✓ |
| 28 | 2025 | Highlight | [Structured 3D Latents for Scalable and Versatile 3D Generation](https://openaccess.thecvf.com/content/CVPR2025/html/Xiang_Structured_3D_Latents_for_Scalable_and_Versatile_3D_Generation_CVPR_2025_paper.html) |  |
| 29 | 2025 | Highlight | [Style Evolving along Chain-of-Thought for Unknown-Domain Object Detection](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Style_Evolving_along_Chain-of-Thought_for_Unknown-Domain_Object_Detection_CVPR_2025_paper.html) | ✓ |
| 30 | 2025 | Highlight | [SURGEON: Memory-Adaptive Fully Test-Time Adaptation via Dynamic Activation Sparsity](https://openaccess.thecvf.com/content/CVPR2025/html/Ma_SURGEON_Memory-Adaptive_Fully_Test-Time_Adaptation_via_Dynamic_Activation_Sparsity_CVPR_2025_paper.html) | ✓ |
| 31 | 2026 | Oral | [CodeV: Code with Images for Faithful Visual Reasoning via Tool-Aware Policy Optimization](https://openaccess.thecvf.com/content/CVPR2026/html/Hou_CodeV_Code_with_Images_for_Faithful_Visual_Reasoning_via_Tool-Aware_CVPR_2026_paper.html) | ✓ |
| 32 | 2026 | Oral | [CURE: Curriculum-guided Multi-task Training for Reliable Anatomy Grounded Report Generation](https://openaccess.thecvf.com/content/CVPR2026/html/Messina_CURE_Curriculum-guided_Multi-task_Training_for_Reliable_Anatomy_Grounded_Report_Generation_CVPR_2026_paper.html) | ✓ |
| 33 | 2026 | Oral | [Differentiable Laplacian Matrix Guided Superpixel Segmentation](https://openaccess.thecvf.com/content/CVPR2026/html/Juybari_Differentiable_Laplacian_Matrix_Guided_Superpixel_Segmentation_CVPR_2026_paper.html) |  |
| 34 | 2026 | Oral | [Fine-grained Image Aesthetic Assessment: Learning Discriminative Scores from Relative Ranks](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_Fine-grained_Image_Aesthetic_Assessment_Learning_Discriminative_Scores_from_Relative_Ranks_CVPR_2026_paper.html) | ✓ |
| 35 | 2026 | Oral | [GeoViS: Geospatially Rewarded Visual Search for Remote Sensing Visual Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_GeoViS_Geospatially_Rewarded_Visual_Search_for_Remote_Sensing_Visual_Grounding_CVPR_2026_paper.html) | ✓ |
| 36 | 2026 | Oral | [Learning Like Humans: Analogical Concept Learning for Generalized Category Discovery](https://openaccess.thecvf.com/content/CVPR2026/html/Han_Learning_Like_Humans_Analogical_Concept_Learning_for_Generalized_Category_Discovery_CVPR_2026_paper.html) |  |
| 37 | 2026 | Oral | [MAMMA: Markerless Accurate Multi-person Motion Acquisition](https://openaccess.thecvf.com/content/CVPR2026/html/Velasquez_MAMMA_Markerless_Accurate_Multi-person_Motion_Acquisition_CVPR_2026_paper.html) | ✓ |
| 38 | 2026 | Oral | [PAI-Bench: A Comprehensive Benchmark For Physical AI](https://openaccess.thecvf.com/content/CVPR2026/html/Zhou_PAI-Bench_A_Comprehensive_Benchmark_For_Physical_AI_CVPR_2026_paper.html) | ✓ |
| 39 | 2026 | Oral | [PR-MaGIC: Prompt Refinement Via Mask Decoder Gradient Flow For In-Context Segmentation](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_PR-MaGIC_Prompt_Refinement_Via_Mask_Decoder_Gradient_Flow_For_In-Context_CVPR_2026_paper.html) |  |
| 40 | 2026 | Oral | [RefAV: Towards Planning-Centric Scenario Mining](https://openaccess.thecvf.com/content/CVPR2026/html/Davidson_RefAV_Towards_Planning-Centric_Scenario_Mining_CVPR_2026_paper.html) | ✓ |
| 41 | 2026 | Oral | [SAM 3D: 3Dfy Anything in Images](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_SAM_3D_3Dfy_Anything_in_Images_CVPR_2026_paper.html) | ✓ |
| 42 | 2026 | Oral | [Texvent: Asynchronous Event Data Simulation via Text Prompt](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Texvent_Asynchronous_Event_Data_Simulation_via_Text_Prompt_CVPR_2026_paper.html) | ✓ |
| 43 | 2026 | Oral | [The SA-FARI Dataset: Segment Anything in Footage of Animals for Recognition and Identification](https://openaccess.thecvf.com/content/CVPR2026/html/Wasmuht_The_SA-FARI_Dataset_Segment_Anything_in_Footage_of_Animals_for_CVPR_2026_paper.html) | ✓ |
| 44 | 2026 | Oral | [UnReflectAnything: RGB-Only Highlight Removal by Rendering Synthetic Specular Supervision](https://openaccess.thecvf.com/content/CVPR2026/html/Rota_UnReflectAnything_RGB-Only_Highlight_Removal_by_Rendering_Synthetic_Specular_Supervision_CVPR_2026_paper.html) |  |
| 45 | 2026 | Oral | [VS-Bench: Evaluating VLMs for Strategic Abilities in Multi-Agent Environments](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_VS-Bench_Evaluating_VLMs_for_Strategic_Abilities_in_Multi-Agent_Environments_CVPR_2026_paper.html) |  |
| 46 | 2026 | Highlight | [ArtHOI: Taming Foundation Models for Monocular 4D Reconstruction of Hand-Articulated-Object Interactions](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_ArtHOI_Taming_Foundation_Models_for_Monocular_4D_Reconstruction_of_Hand-Articulated-Object_CVPR_2026_paper.html) |  |
| 47 | 2026 | Highlight | [Fine-VAD: Towards Fine-Grained Video Anomaly Detection via Progressive Cross-Granularity Learning](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Fine-VAD_Towards_Fine-Grained_Video_Anomaly_Detection_via_Progressive_Cross-Granularity_Learning_CVPR_2026_paper.html) | ✓ |
| 48 | 2026 | Highlight | [FoleyDesigner: Immersive Stereo Foley Generation with Precise Spatio-Temporal Alignment for Film Clips](https://openaccess.thecvf.com/content/CVPR2026/html/Li_FoleyDesigner_Immersive_Stereo_Foley_Generation_with_Precise_Spatio-Temporal_Alignment_for_CVPR_2026_paper.html) | ✓ |
| 49 | 2026 | Highlight | [GeoCoT: Towards Reliable Remote Sensing Reasoning with Manifold Perspective](https://openaccess.thecvf.com/content/CVPR2026/html/Li_GeoCoT_Towards_Reliable_Remote_Sensing_Reasoning_with_Manifold_Perspective_CVPR_2026_paper.html) |  |
| 50 | 2026 | Highlight | [Mitigating Instance Entanglement in Instance-Dependent Partial Label Learning](https://openaccess.thecvf.com/content/CVPR2026/html/Zhao_Mitigating_Instance_Entanglement_in_Instance-Dependent_Partial_Label_Learning_CVPR_2026_paper.html) | ✓ |
| 51 | 2026 | Highlight | [Not All Birds Look The Same: Identity-Preserving Generation For Birds](https://openaccess.thecvf.com/content/CVPR2026/html/Sun_Not_All_Birds_Look_The_Same_Identity-Preserving_Generation_For_Birds_CVPR_2026_paper.html) | ✓ |
| 52 | 2026 | Highlight | [One-Shot Flow, Any-Time Frame: A Bidirectional Warping Framework for Event-Based Video Frame Interpolation](https://openaccess.thecvf.com/content/CVPR2026/html/Fu_One-Shot_Flow_Any-Time_Frame_A_Bidirectional_Warping_Framework_for_Event-Based_CVPR_2026_paper.html) | ✓ |
| 53 | 2026 | Highlight | [ReAttnCLIP: Training-Free Open-Vocabulary Remote Sensing Image Segmentation via Re-defined Attention in CLIP](https://openaccess.thecvf.com/content/CVPR2026/html/Niu_ReAttnCLIP_Training-Free_Open-Vocabulary_Remote_Sensing_Image_Segmentation_via_Re-defined_Attention_CVPR_2026_paper.html) |  |
| 54 | 2026 | Highlight | [Rounded or Streamlined Head? Bridging Concept Bottleneck Models and Attribute-Described Object Parts](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Rounded_or_Streamlined_Head_Bridging_Concept_Bottleneck_Models_and_Attribute-Described_CVPR_2026_paper.html) | ✓ |
| 55 | 2026 | Highlight | [RT-Splatting: Joint Reflection-Transmission Modeling with Gaussian Splatting](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_RT-Splatting_Joint_Reflection-Transmission_Modeling_with_Gaussian_Splatting_CVPR_2026_paper.html) | ✓ |
| 56 | 2026 | Highlight | [Self-Paced and Self-Corrective Masked Prediction for Movie Trailer Generation](https://openaccess.thecvf.com/content/CVPR2026/html/Zhu_Self-Paced_and_Self-Corrective_Masked_Prediction_for_Movie_Trailer_Generation_CVPR_2026_paper.html) |  |
| 57 | 2026 | Highlight | [SpatialTree: How Spatial Intelligence Branches Out in MLLMs](https://openaccess.thecvf.com/content/CVPR2026/html/Xiao_SpatialTree_How_Spatial_Intelligence_Branches_Out_in_MLLMs_CVPR_2026_paper.html) | ✓ |
| 58 | 2026 | Highlight | [SSM-Aware Token-Efficient VMamba via Adaptive Patch Pruning and Merging for Person Re-Identification](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_SSM-Aware_Token-Efficient_VMamba_via_Adaptive_Patch_Pruning_and_Merging_for_CVPR_2026_paper.html) |  |
| 59 | 2026 | Highlight | [SuP: Sub-cloud Driven Point Cloud Registration](https://openaccess.thecvf.com/content/CVPR2026/html/Fung_SuP_Sub-cloud_Driven_Point_Cloud_Registration_CVPR_2026_paper.html) | ✓ |
| 60 | 2026 | Highlight | [Turbo-GS: Accelerating 3D Gaussian Fitting for High-Resolution Radiance Fields](https://openaccess.thecvf.com/content/CVPR2026/html/Dhiman_Turbo-GS_Accelerating_3D_Gaussian_Fitting_for_High-Resolution_Radiance_Fields_CVPR_2026_paper.html) | ✓ |
