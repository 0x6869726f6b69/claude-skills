# ICCV コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字の出どころと、読むときの注意。作成日 2026-11-30。

## 出典

- 採択区分（Oral / Highlight / Poster）と要旨：ICCV 2025 公式バーチャルサイトの `iccv-2025-orals-posters.json`（`decision` 欄）。Oral 64 本、Highlight 263 本、Poster 2,374 本、計 2,701 本。
- 本文：CVF Open Access（`openaccess.thecvf.com/ICCV2025`）の PDF。タイトルで照合し、1 本（DiffPS）は照合できなかった。
- 形式の規定：ICCV 2025 Author Guidelines、Reviewer Guidelines、Changes for 2025、Author Kit（`ICCV2025-Author-Kit-Feb.zip`）。
- ICCV は隔年（奇数年）開催で、2026 年の回は無い。そのため「2025・2026 年」のうち対象は ICCV 2025 だけになる。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 127（Oral 64、Highlight 63） | Highlight 263 本から 64 本を無作為抽出（seed 0）。1 本は PDF から本文を抽出できず除外。`scripts/corpus.py stats` / `families` |
| 精読 | 40（Oral 24、Highlight 16） | Oral は 12 の Oral セッションから 2 本ずつ、Highlight は抽出した 64 本から 16 本。精読エージェント 5 体が 8 本ずつ、段落の働き・論証・語の選び方・リズムを記録（`references/analyst_brief.md`） |
| 要旨の比較 | 2,701 | 最高評価（Oral + Highlight 327 本）とそれ以外（2,374 本）で、語や句を含む要旨の割合を比べた（二項比率の z 値、語は Monroe ら (2008) の log-odds） |

### 本文の抽出

- PDF を PyMuPDF でブロックに分け、2 段組の順に並べ直し、節番号つきの見出し（前の見出しの「次」の番号だけを受け付ける）で節に分けた。参考文献以降は捨てた。
- 段落として残すのは、英単語が 6 語以上で数字の割合が 3 割未満のブロック。表の中身・数式・所属・CVF の透かし・小図のキャプションは除いた。図表のキャプションは別に保存した。
- 節の種類（序論・関連研究・手法・実験・分析・結論など）は見出しの語で決め、手法名だけの見出し（例：「RayZer」）は位置で決めた（実験の前なら手法、後なら分析）。
- **語数は本文の散文だけ**（キャプション・表・数式を除く）で、中央値 4,151 語。8 ページの紙面の語数ではない。

### 指標の定義

- 文長：省略語（e.g., i.e., et al., Fig. など）を保護して文に分け、英単語の数を数えた。
- 受動態：be 動詞 + 過去分詞の簡易な照合（目安）。
- ヘッジ語：may, might, could, likely, suggest(s), appear(s), seem(s) など。強調語：significantly, substantially, remarkably, consistently, notably, novel, state-of-the-art, robust など。
- 句：論文単位の件数（1 本で何度使っても 1）。

## 限界

- **相関であって因果ではない**。最高評価を受けたのは中身（問題設定・アイデア・結果）が評価されたからで、ここで見た書き方を真似れば評価が上がるという意味ではない。要旨の比較は、分野の違い（幾何・物理・3D は Oral に多い）を含む。
- 要旨の比較は約 50 個の語・句を検定しているので、|z| が 2 前後の差は偶然でも数個は出る。|z| ≥ 2.5 の差を主な根拠にし、それ未満は「傾向」とだけ書いた。
- 本文の比較は最高評価の論文だけで、通常の Poster 論文の本文とは比べていない（Poster との比較は要旨だけ）。だから本文の統計は「最高評価論文の標準」であって「最高評価論文に特有」ではない。
- PDF からの抽出なので、段落の境目・節の切れ目に誤りが少し残る（段落数は目安）。

## 対象論文（本文を集計した 128 本。✓ は精読した 40 本）

セッション名は Oral のみ（Oral の発表セッション）。

| # | 区分 | セッション | タイトル | 精読 |
| --- | --- | --- | --- | --- |
| 1 | Oral | 3D Pose Understanding | [Certifiably Optimal Anisotropic Rotation Averaging](https://openaccess.thecvf.com/content/ICCV2025/html/Olsson_Certifiably_Optimal_Anisotropic_Rotation_Averaging_ICCV_2025_paper.html) |  |
| 2 | Oral | 3D Pose Understanding | [Deterministic Object Pose Confidence Region Estimation](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_Deterministic_Object_Pose_Confidence_Region_Estimation_ICCV_2025_paper.html) | ✓ |
| 3 | Oral | 3D Pose Understanding | [Diving into the Fusion of Monocular Priors for Generalized Stereo Matching](https://openaccess.thecvf.com/content/ICCV2025/html/Yao_Diving_into_the_Fusion_of_Monocular_Priors_for_Generalized_Stereo_ICCV_2025_paper.html) |  |
| 4 | Oral | 3D Pose Understanding | [Forecasting Continuous Non-Conservative Dynamical Systems in SO(3)](https://openaccess.thecvf.com/content/ICCV2025/html/Bastian_Forecasting_Continuous_Non-Conservative_Dynamical_Systems_in_SO3_ICCV_2025_paper.html) | ✓ |
| 5 | Oral | 3D Pose Understanding | [RePoseD: Efficient Relative Pose Estimation With Known Depth Information](https://openaccess.thecvf.com/content/ICCV2025/html/Ding_RePoseD_Efficient_Relative_Pose_Estimation_With_Known_Depth_Information_ICCV_2025_paper.html) |  |
| 6 | Oral | Applications and evaluation | [Automated Model Evaluation for Object Detection via Prediction Consistency and Reliability](https://openaccess.thecvf.com/content/ICCV2025/html/Yoo_Automated_Model_Evaluation_for_Object_Detection_via_Prediction_Consistency_and_ICCV_2025_paper.html) |  |
| 7 | Oral | Applications and evaluation | [Counting Stacked Objects](https://openaccess.thecvf.com/content/ICCV2025/html/Dumery_Counting_Stacked_Objects_ICCV_2025_paper.html) | ✓ |
| 8 | Oral | Applications and evaluation | [MIORe & VAR-MIORe: Benchmarks to Push the Boundaries of Restoration](https://openaccess.thecvf.com/content/ICCV2025/html/Ciubotariu_MIORe__VAR-MIORe_Benchmarks_to_Push_the_Boundaries_of_Restoration_ICCV_2025_paper.html) | ✓ |
| 9 | Oral | Applications and evaluation | [Moto: Latent Motion Token as the Bridging Language for Learning Robot Manipulation from Videos](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_Moto_Latent_Motion_Token_as_the_Bridging_Language_for_Learning_ICCV_2025_paper.html) |  |
| 10 | Oral | Applications and evaluation | [ROAR: Reducing Inversion Error in Generative Image Watermarking](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_ROAR_Reducing_Inversion_Error_in_Generative_Image_Watermarking_ICCV_2025_paper.html) |  |
| 11 | Oral | Applications and evaluation | [Soft Local Completeness: Rethinking Completeness in XAI](https://openaccess.thecvf.com/content/ICCV2025/html/Haddad_Soft_Local_Completeness_Rethinking_Completeness_in_XAI_ICCV_2025_paper.html) |  |
| 12 | Oral | Content Generation | [Diffusion Transformer meets Multi-level Wavelet Spectrum for Single Image Super-Resolution](https://openaccess.thecvf.com/content/ICCV2025/html/Du_Diffusion_Transformer_meets_Multi-level_Wavelet_Spectrum_for_Single_Image_Super-Resolution_ICCV_2025_paper.html) | ✓ |
| 13 | Oral | Content Generation | [FlowEdit: Inversion-Free Text-Based Editing Using Pre-Trained Flow Models](https://openaccess.thecvf.com/content/ICCV2025/html/Kulikov_FlowEdit_Inversion-Free_Text-Based_Editing_Using_Pre-Trained_Flow_Models_ICCV_2025_paper.html) | ✓ |
| 14 | Oral | Content Generation | [LOTS of Fashion! Multi-Conditioning for Image Generation via Sketch-Text Pairing](https://openaccess.thecvf.com/content/ICCV2025/html/Girella_LOTS_of_Fashion_Multi-Conditioning_for_Image_Generation_via_Sketch-Text_Pairing_ICCV_2025_paper.html) |  |
| 15 | Oral | Content Generation | [LaRender: Training-Free Occlusion Control in Image Generation via Latent Rendering](https://openaccess.thecvf.com/content/ICCV2025/html/Zhan_LaRender_Training-Free_Occlusion_Control_in_Image_Generation_via_Latent_Rendering_ICCV_2025_paper.html) |  |
| 16 | Oral | Content Generation | [LayerTracer: Cognitive-Aligned Layered SVG Synthesis via Diffusion Transformer](https://openaccess.thecvf.com/content/ICCV2025/html/Song_LayerTracer_Cognitive-Aligned_Layered_SVG_Synthesis_via_Diffusion_Transformer_ICCV_2025_paper.html) |  |
| 17 | Oral | Content Generation | [MikuDance: Animating Character Art with Mixed Motion Dynamics](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_MikuDance_Animating_Character_Art_with_Mixed_Motion_Dynamics_ICCV_2025_paper.html) |  |
| 18 | Oral | Efficient Learning | [Distilling Diffusion Models to Efficient 3D LiDAR Scene Completion](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Distilling_Diffusion_Models_to_Efficient_3D_LiDAR_Scene_Completion_ICCV_2025_paper.html) | ✓ |
| 19 | Oral | Efficient Learning | [Heavy Labels Out! Dataset Distillation with Label Space Lightening](https://openaccess.thecvf.com/content/ICCV2025/html/Yu_Heavy_Labels_Out_Dataset_Distillation_with_Label_Space_Lightening_ICCV_2025_paper.html) | ✓ |
| 20 | Oral | Efficient Learning | [Importance-Based Token Merging for Efficient Image and Video Generation](https://openaccess.thecvf.com/content/ICCV2025/html/Wu_Importance-Based_Token_Merging_for_Efficient_Image_and_Video_Generation_ICCV_2025_paper.html) |  |
| 21 | Oral | Efficient Learning | [Knowledge Distillation for Learned Image Compression](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_Knowledge_Distillation_for_Learned_Image_Compression_ICCV_2025_paper.html) |  |
| 22 | Oral | Efficient Learning | [Variance-Based Pruning for Accelerating and Compressing Trained Networks](https://openaccess.thecvf.com/content/ICCV2025/html/Berisha_Variance-Based_Pruning_for_Accelerating_and_Compressing_Trained_Networks_ICCV_2025_paper.html) |  |
| 23 | Oral | Foundation models and representation learning | [GMMamba: Group Masking Mamba for Whole Slide Image Classification](https://openaccess.thecvf.com/content/ICCV2025/html/Zheng_GMMamba_Group_Masking_Mamba_for_Whole_Slide_Image_Classification_ICCV_2025_paper.html) |  |
| 24 | Oral | Foundation models and representation learning | [Learning Streaming Video Representation via Multitask Training](https://openaccess.thecvf.com/content/ICCV2025/html/Yan_Learning_Streaming_Video_Representation_via_Multitask_Training_ICCV_2025_paper.html) | ✓ |
| 25 | Oral | Foundation models and representation learning | [Learning Visual Hierarchies in Hyperbolic Space for Image Retrieval](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_Learning_Visual_Hierarchies_in_Hyperbolic_Space_for_Image_Retrieval_ICCV_2025_paper.html) |  |
| 26 | Oral | Foundation models and representation learning | [LoftUp: Learning a Coordinate-Based Feature Upsampler for Vision Foundation Models](https://openaccess.thecvf.com/content/ICCV2025/html/Huang_LoftUp_Learning_a_Coordinate-Based_Feature_Upsampler_for_Vision_Foundation_Models_ICCV_2025_paper.html) | ✓ |
| 27 | Oral | Foundation models and representation learning | [RS-vHeat: Heat Conduction Guided Efficient Remote Sensing Foundation Model](https://openaccess.thecvf.com/content/ICCV2025/html/Hu_RS-vHeat_Heat_Conduction_Guided_Efficient_Remote_Sensing_Foundation_Model_ICCV_2025_paper.html) |  |
| 28 | Oral | Foundation models and representation learning | [Towards a Unified Copernicus Foundation Model for Earth Vision](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_Towards_a_Unified_Copernicus_Foundation_Model_for_Earth_Vision_ICCV_2025_paper.html) |  |
| 29 | Oral | Human Modeling | [DPoser-X: Diffusion Model as Robust 3D Whole-body Human Pose Prior](https://openaccess.thecvf.com/content/ICCV2025/html/Lu_DPoser-X_Diffusion_Model_as_Robust_3D_Whole-body_Human_Pose_Prior_ICCV_2025_paper.html) |  |
| 30 | Oral | Human Modeling | [HairCUP: Hair Compositional Universal Prior for 3D Gaussian Avatars](https://openaccess.thecvf.com/content/ICCV2025/html/Kim_HairCUP_Hair_Compositional_Universal_Prior_for_3D_Gaussian_Avatars_ICCV_2025_paper.html) | ✓ |
| 31 | Oral | Human Modeling | [MaskControl: Spatio-Temporal Control for Masked Motion Synthesis](https://openaccess.thecvf.com/content/ICCV2025/html/Pinyoanuntapong_MaskControl_Spatio-Temporal_Control_for_Masked_Motion_Synthesis_ICCV_2025_paper.html) |  |
| 32 | Oral | Human Modeling | [NullSwap: Proactive Identity Cloaking Against Deepfake Face Swapping](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_NullSwap_Proactive_Identity_Cloaking_Against_Deepfake_Face_Swapping_ICCV_2025_paper.html) | ✓ |
| 33 | Oral | Human Modeling | [Teeth Reconstruction and Performance Capture Using a Phone Camera](https://openaccess.thecvf.com/content/ICCV2025/html/Zheng_Teeth_Reconstruction_and_Performance_Capture_Using_a_Phone_Camera_ICCV_2025_paper.html) |  |
| 34 | Oral | Human Modeling | [Understanding Co-speech Gestures in-the-wild](https://openaccess.thecvf.com/content/ICCV2025/html/Hegde_Understanding_Co-speech_Gestures_in-the-wild_ICCV_2025_paper.html) |  |
| 35 | Oral | Multi-modal learning | [Differentiable Room Acoustic Rendering with Multi-View Vision Priors](https://openaccess.thecvf.com/content/ICCV2025/html/Jin_Differentiable_Room_Acoustic_Rendering_with_Multi-View_Vision_Priors_ICCV_2025_paper.html) |  |
| 36 | Oral | Multi-modal learning | [FixTalk: Taming Identity Leakage for High-Quality Talking Head Generation in Extreme Cases](https://openaccess.thecvf.com/content/ICCV2025/html/Tan_FixTalk_Taming_Identity_Leakage_for_High-Quality_Talking_Head_Generation_in_ICCV_2025_paper.html) | ✓ |
| 37 | Oral | Multi-modal learning | [GT-Loc: Unifying When and Where in Images through a Joint Embedding Space](https://openaccess.thecvf.com/content/ICCV2025/html/Shatwell_GT-Loc_Unifying_When_and_Where_in_Images_Through_a_Joint_ICCV_2025_paper.html) |  |
| 38 | Oral | Multi-modal learning | [Scaling Laws for Native Multimodal Models](https://openaccess.thecvf.com/content/ICCV2025/html/Shukor_Scaling_Laws_for_Native_Multimodal_Models_ICCV_2025_paper.html) |  |
| 39 | Oral | Multi-modal learning | [Token Activation Map to Visually Explain Multimodal LLMs](https://openaccess.thecvf.com/content/ICCV2025/html/Li_Token_Activation_Map_to_Visually_Explain_Multimodal_LLMs_ICCV_2025_paper.html) | ✓ |
| 40 | Oral | Physical Scene Perception | [Diffusion Image Prior](https://openaccess.thecvf.com/content/ICCV2025/html/Chihaoui_Diffusion_Image_Prior_ICCV_2025_paper.html) | ✓ |
| 41 | Oral | Physical Scene Perception | [Event-based Visual Vibrometry](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_Event-based_Visual_Vibrometry_ICCV_2025_paper.html) |  |
| 42 | Oral | Physical Scene Perception | [Spatially-Varying Autofocus](https://openaccess.thecvf.com/content/ICCV2025/html/Qin_Spatially-Varying_Autofocus_ICCV_2025_paper.html) |  |
| 43 | Oral | Physical Scene Perception | [SuperDec: 3D Scene Decomposition with Superquadrics Primitives](https://openaccess.thecvf.com/content/ICCV2025/html/Fedele_SuperDec_3D_Scene_Decomposition_with_Superquadrics_Primitives_ICCV_2025_paper.html) | ✓ |
| 44 | Oral | Physical Scene Perception | [Towards Foundational Models for Single-Chip Radar](https://openaccess.thecvf.com/content/ICCV2025/html/Huang_Towards_Foundational_Models_for_Single-Chip_Radar_ICCV_2025_paper.html) |  |
| 45 | Oral | Segmentation and grouping | [CorrCLIP: Reconstructing Patch Correlations in CLIP for Open-Vocabulary Semantic Segmentation](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_CorrCLIP_Reconstructing_Patch_Correlations_in_CLIP_for_Open-Vocabulary_Semantic_Segmentation_ICCV_2025_paper.html) | ✓ |
| 46 | Oral | Segmentation and grouping | [E-SAM: Training-Free Segment Every Entity Model](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_E-SAM_Training-Free_Segment_Every_Entity_Model_ICCV_2025_paper.html) | ✓ |
| 47 | Oral | Segmentation and grouping | [Easy3D: A Simple Yet Effective Method for 3D Interactive Segmentation](https://openaccess.thecvf.com/content/ICCV2025/html/Simonelli_Easy3D_A_Simple_Yet_Effective_Method_for_3D_Interactive_Segmentation_ICCV_2025_paper.html) |  |
| 48 | Oral | Segmentation and grouping | [ForestFormer3D: A Unified Framework for End-to-End Segmentation of Forest LiDAR 3D Point Clouds](https://openaccess.thecvf.com/content/ICCV2025/html/Xiang_ForestFormer3D_A_Unified_Framework_for_End-to-End_Segmentation_of_Forest_LiDAR_ICCV_2025_paper.html) |  |
| 49 | Oral | Segmentation and grouping | [Online Reasoning Video Segmentation with Just-in-Time Digital Twins](https://openaccess.thecvf.com/content/ICCV2025/html/Shen_Online_Reasoning_Video_Segmentation_with_Just-in-Time_Digital_Twins_ICCV_2025_paper.html) |  |
| 50 | Oral | Structure and Motion | [Image as an IMU: Estimating Camera Motion from a Single Motion-Blurred Image](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_Image_as_an_IMU_Estimating_Camera_Motion_from_a_Single_ICCV_2025_paper.html) |  |
| 51 | Oral | Structure and Motion | [Multi-View 3D Point Tracking](https://openaccess.thecvf.com/content/ICCV2025/html/Rajic_Multi-View_3D_Point_Tracking_ICCV_2025_paper.html) | ✓ |
| 52 | Oral | Structure and Motion | [Removing Cost Volumes from Optical Flow Estimators](https://openaccess.thecvf.com/content/ICCV2025/html/Kiefhaber_Removing_Cost_Volumes_from_Optical_Flow_Estimators_ICCV_2025_paper.html) | ✓ |
| 53 | Oral | Structure and Motion | [TrajectoryCrafter: Redirecting Camera Trajectory for Monocular Videos via Diffusion Models](https://openaccess.thecvf.com/content/ICCV2025/html/Yu_TrajectoryCrafter_Redirecting_Camera_Trajectory_for_Monocular_Videos_via_Diffusion_Models_ICCV_2025_paper.html) |  |
| 54 | Oral | Structure and Motion | [Uncalibrated Structure from Motion on a Sphere](https://openaccess.thecvf.com/content/ICCV2025/html/Ventura_Uncalibrated_Structure_from_Motion_on_a_Sphere_ICCV_2025_paper.html) |  |
| 55 | Oral | View Synthesis and Scene Reconstruction | [Back on Track: Bundle Adjustment for Dynamic Scene Reconstruction](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_Back_on_Track_Bundle_Adjustment_for_Dynamic_Scene_Reconstruction_ICCV_2025_paper.html) | ✓ |
| 56 | Oral | View Synthesis and Scene Reconstruction | [EVER: Exact Volumetric Ellipsoid Rendering for Real-time View Synthesis](https://openaccess.thecvf.com/content/ICCV2025/html/Mai_EVER_Exact_Volumetric_Ellipsoid_Rendering_for_Real-time_View_Synthesis_ICCV_2025_paper.html) |  |
| 57 | Oral | View Synthesis and Scene Reconstruction | [RayZer: A Self-supervised Large View Synthesis Model](https://openaccess.thecvf.com/content/ICCV2025/html/Jiang_RayZer_A_Self-supervised_Large_View_Synthesis_Model_ICCV_2025_paper.html) |  |
| 58 | Oral | View Synthesis and Scene Reconstruction | [SceneSplat: Gaussian Splatting-based Scene Understanding with Vision-Language Pretraining](https://openaccess.thecvf.com/content/ICCV2025/html/Li_SceneSplat_Gaussian_Splatting-based_Scene_Understanding_with_Vision-Language_Pretraining_ICCV_2025_paper.html) |  |
| 59 | Oral | View Synthesis and Scene Reconstruction | [Self-Ensembling Gaussian Splatting for Few-Shot Novel View Synthesis](https://openaccess.thecvf.com/content/ICCV2025/html/Zhao_Self-Ensembling_Gaussian_Splatting_for_Few-Shot_Novel_View_Synthesis_ICCV_2025_paper.html) | ✓ |
| 60 | Oral | Vision + graphics | [Dynamic Typography: Bringing Text to Life via Video Diffusion Prior](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Dynamic_Typography_Bringing_Text_to_Life_via_Video_Diffusion_Prior_ICCV_2025_paper.html) |  |
| 61 | Oral | Vision + graphics | [Generating Physically Stable and Buildable Brick Structures from Text](https://openaccess.thecvf.com/content/ICCV2025/html/Pun_Generating_Physically_Stable_and_Buildable_Brick_Structures_from_Text_ICCV_2025_paper.html) |  |
| 62 | Oral | Vision + graphics | [ReCamMaster: Camera-Controlled Generative Rendering from A Single Video](https://openaccess.thecvf.com/content/ICCV2025/html/Bai_ReCamMaster_Camera-Controlled_Generative_Rendering_from_A_Single_Video_ICCV_2025_paper.html) | ✓ |
| 63 | Oral | Vision + graphics | [SparseFlex: High-Resolution and Arbitrary-Topology 3D Shape Modeling](https://openaccess.thecvf.com/content/ICCV2025/html/He_SparseFlex_High-Resolution_and_Arbitrary-Topology_3D_Shape_Modeling_ICCV_2025_paper.html) | ✓ |
| 64 | Oral | Vision + graphics | [WIR3D: Visually-Informed and Geometry-Aware 3D Shape Abstraction](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_WIR3D_Visually-Informed_and_Geometry-Aware_3D_Shape_Abstraction_ICCV_2025_paper.html) |  |
| 65 | Highlight |  | [A Constrained Optimization Approach for Gaussian Splatting from Coarsely-posed Images and Noisy Lidar Point Clouds](https://openaccess.thecvf.com/content/ICCV2025/html/Peng_A_Constrained_Optimization_Approach_for_Gaussian_Splatting_from_Coarsely-posed_Images_ICCV_2025_paper.html) | ✓ |
| 66 | Highlight |  | [AIM: Amending Inherent Interpretability via Self-Supervised Masking](https://openaccess.thecvf.com/content/ICCV2025/html/Alshami_AIM_Amending_Inherent_Interpretability_via_Self-Supervised_Masking_ICCV_2025_paper.html) |  |
| 67 | Highlight |  | [ATCTrack: Aligning Target-Context Cues with Dynamic Target States for Robust Vision-Language Tracking](https://openaccess.thecvf.com/content/ICCV2025/html/Feng_ATCTrack_Aligning_Target-Context_Cues_with_Dynamic_Target_States_for_Robust_ICCV_2025_paper.html) |  |
| 68 | Highlight |  | [Adaptive Dual Uncertainty Optimization: Boosting Monocular 3D Object Detection under Test-Time Shifts](https://openaccess.thecvf.com/content/ICCV2025/html/Hu_Adaptive_Dual_Uncertainty_Optimization_Boosting_Monocular_3D_Object_Detection_under_ICCV_2025_paper.html) |  |
| 69 | Highlight |  | [Att-Adapter: A Robust and Precise  Domain-Specific Multi-Attributes T2I Diffusion Adapter via Conditional Variational Autoencoder](https://openaccess.thecvf.com/content/ICCV2025/html/Cho_Att-Adapter_A_Robust_and_Precise_Domain-Specific_Multi-Attributes_T2I_Diffusion_Adapter_ICCV_2025_paper.html) |  |
| 70 | Highlight |  | [Bi-Level Optimization for Self-Supervised AI-Generated Face Detection](https://openaccess.thecvf.com/content/ICCV2025/html/Zou_Bi-Level_Optimization_for_Self-Supervised_AI-Generated_Face_Detection_ICCV_2025_paper.html) |  |
| 71 | Highlight |  | [CT-ScanGaze: A Dataset and Baselines for 3D Volumetric Scanpath Modeling](https://openaccess.thecvf.com/content/ICCV2025/html/Pham_CT-ScanGaze_A_Dataset_and_Baselines_for_3D_Volumetric_Scanpath_Modeling_ICCV_2025_paper.html) | ✓ |
| 72 | Highlight |  | [ChartCap: Mitigating Hallucination of Dense Chart Captioning](https://openaccess.thecvf.com/content/ICCV2025/html/Lim_ChartCap_Mitigating_Hallucination_of_Dense_Chart_Captioning_ICCV_2025_paper.html) | ✓ |
| 73 | Highlight |  | [Combinative Matching for Geometric Shape Assembly](https://openaccess.thecvf.com/content/ICCV2025/html/Lee_Combinative_Matching_for_Geometric_Shape_Assembly_ICCV_2025_paper.html) |  |
| 74 | Highlight |  | [Consensus-Driven Active Model Selection](https://openaccess.thecvf.com/content/ICCV2025/html/Kay_Consensus-Driven_Active_Model_Selection_ICCV_2025_paper.html) | ✓ |
| 75 | Highlight |  | [Contact-Aware Amodal Completion for Human-Object Interaction via Multi-Regional Inpainting](https://openaccess.thecvf.com/content/ICCV2025/html/Chi_Contact-Aware_Amodal_Completion_for_Human-Object_Interaction_via_Multi-Regional_Inpainting_ICCV_2025_paper.html) |  |
| 76 | Highlight |  | [Corvid: Improving Multimodal Large Language Models Towards Chain-of-Thought Reasoning](https://openaccess.thecvf.com/content/ICCV2025/html/Jiang_Corvid_Improving_Multimodal_Large_Language_Models_Towards_Chain-of-Thought_Reasoning_ICCV_2025_paper.html) |  |
| 77 | Highlight |  | [DLF: Extreme Image Compression with Dual-generative Latent Fusion](https://openaccess.thecvf.com/content/ICCV2025/html/Xue_DLF_Extreme_Image_Compression_with_Dual-generative_Latent_Fusion_ICCV_2025_paper.html) |  |
| 78 | Highlight |  | [DSO: Aligning 3D Generators with Simulation Feedback for Physical Soundness](https://openaccess.thecvf.com/content/ICCV2025/html/Li_DSO_Aligning_3D_Generators_with_Simulation_Feedback_for_Physical_Soundness_ICCV_2025_paper.html) |  |
| 79 | Highlight |  | [Dataset Distillation via Vision-Language Category Prototype](https://openaccess.thecvf.com/content/ICCV2025/html/Zou_Dataset_Distillation_via_Vision-Language_Category_Prototype_ICCV_2025_paper.html) |  |
| 80 | Highlight |  | [Derm1M: A Million-scale Vision-Language Dataset Aligned with Clinical Ontology Knowledge for Dermatology](https://openaccess.thecvf.com/content/ICCV2025/html/Yan_Derm1M_A_Million-scale_Vision-Language_Dataset_Aligned_with_Clinical_Ontology_Knowledge_ICCV_2025_paper.html) | ✓ |
| 81 | Highlight |  | [Discontinuity-aware Normal Integration for Generic Central Camera Models](https://openaccess.thecvf.com/content/ICCV2025/html/Milano_Discontinuity-aware_Normal_Integration_for_Generic_Central_Camera_Models_ICCV_2025_paper.html) |  |
| 82 | Highlight |  | [DynFaceRestore: Balancing Fidelity and Quality in Diffusion-Guided Blind Face Restoration with Dynamic Blur-Level Mapping and Guidance](https://openaccess.thecvf.com/content/ICCV2025/html/Do_DynFaceRestore_Balancing_Fidelity_and_Quality_in_Diffusion-Guided_Blind_Face_Restoration_ICCV_2025_paper.html) |  |
| 83 | Highlight |  | [EDM: Efficient Deep Feature Matching](https://openaccess.thecvf.com/content/ICCV2025/html/Li_EDM_Efficient_Deep_Feature_Matching_ICCV_2025_paper.html) | ✓ |
| 84 | Highlight |  | [ETCH: Generalizing Body Fitting to Clothed Humans via Equivariant Tightness](https://openaccess.thecvf.com/content/ICCV2025/html/Li_ETCH_Generalizing_Body_Fitting_to_Clothed_Humans_via_Equivariant_Tightness_ICCV_2025_paper.html) |  |
| 85 | Highlight |  | [EVEv2: Improved Baselines for Encoder-Free Vision-Language Models](https://openaccess.thecvf.com/content/ICCV2025/html/Diao_EVEv2_Improved_Baselines_for_Encoder-Free_Vision-Language_Models_ICCV_2025_paper.html) |  |
| 86 | Highlight |  | [Efficient Input-level Backdoor Defense on Text-to-Image Synthesis via Neuron Activation Variation](https://openaccess.thecvf.com/content/ICCV2025/html/Zhai_Efficient_Input-level_Backdoor_Defense_on_Text-to-Image_Synthesis_via_Neuron_Activation_ICCV_2025_paper.html) |  |
| 87 | Highlight |  | [Explaining Human Preferences via Metrics for Structured 3D Reconstruction](https://openaccess.thecvf.com/content/ICCV2025/html/Langerman_Explaining_Human_Preferences_via_Metrics_for_Structured_3D_Reconstruction_ICCV_2025_paper.html) |  |
| 88 | Highlight |  | [Exploring View Consistency for Scene-Adaptive Low-Light Light Field Image Enhancement](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Exploring_View_Consistency_for_Scene-Adaptive_Low-Light_Light_Field_Image_Enhancement_ICCV_2025_paper.html) |  |
| 89 | Highlight |  | [F-Bench: Rethinking Human Preference Evaluation Metrics for Benchmarking Face Generation, Customization, and Restoration](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_F-Bench_Rethinking_Human_Preference_Evaluation_Metrics_for_Benchmarking_Face_Generation_ICCV_2025_paper.html) |  |
| 90 | Highlight |  | [FPEM: Face Prior Enhanced Facial Attractiveness Prediction for Live Videos with Face Retouching](https://openaccess.thecvf.com/content/ICCV2025/html/Li_FPEM_Face_Prior_Enhanced_Facial_Attractiveness_Prediction_for_Live_Videos_ICCV_2025_paper.html) | ✓ |
| 91 | Highlight |  | [Feature Purification Matters: Suppressing Outlier Propagation for Training-Free Open-Vocabulary Semantic Segmentation](https://openaccess.thecvf.com/content/ICCV2025/html/Jin_Feature_Purification_Matters_Suppressing_Outlier_Propagation_for_Training-Free_Open-Vocabulary_Semantic_ICCV_2025_paper.html) | ✓ |
| 92 | Highlight |  | [FlashDepth: Real-time Streaming Video Depth Estimation at 2K Resolution](https://openaccess.thecvf.com/content/ICCV2025/html/Chou_FlashDepth_Real-time_Streaming_Video_Depth_Estimation_at_2K_Resolution_ICCV_2025_paper.html) |  |
| 93 | Highlight |  | [FuXi-RTM: A Physics-Guided Prediction Framework with Radiative Transfer Modeling](https://openaccess.thecvf.com/content/ICCV2025/html/Huang_FuXi-RTM_A_Physics-Guided_Prediction_Framework_with_Radiative_Transfer_Modeling_ICCV_2025_paper.html) |  |
| 94 | Highlight |  | [GameFactory: Creating New Games with Generative Interactive Videos](https://openaccess.thecvf.com/content/ICCV2025/html/Yu_GameFactory_Creating_New_Games_with_Generative_Interactive_Videos_ICCV_2025_paper.html) |  |
| 95 | Highlight |  | [Geometry Distributions](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Geometry_Distributions_ICCV_2025_paper.html) |  |
| 96 | Highlight |  | [HccePose (BF): Predicting Front & Back Surfaces to Construct Ultra-Dense 2D-3D Correspondences for Pose Estimation](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_HccePoseBF_Predicting_Front__Back_Surfaces_to_Construct_Ultra-Dense_2D-3D_ICCV_2025_paper.html) |  |
| 97 | Highlight |  | [Interaction-Merged Motion Planning: Effectively Leveraging Diverse Motion Datasets for Robust Planning](https://openaccess.thecvf.com/content/ICCV2025/html/Lee_Interaction-Merged_Motion_Planning_Effectively_Leveraging_Diverse_Motion_Datasets_for_Robust_ICCV_2025_paper.html) |  |
| 98 | Highlight |  | [LVBench: An Extreme Long Video Understanding Benchmark](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_LVBench_An_Extreme_Long_Video_Understanding_Benchmark_ICCV_2025_paper.html) |  |
| 99 | Highlight |  | [M2SFormer: Multi-Spectral and Multi-Scale Attention with Edge-Aware Difficulty Guidance for Image Forgery Localization](https://openaccess.thecvf.com/content/ICCV2025/html/Nam_M2SFormer_Multi-Spectral_and_Multi-Scale_Attention_with_Edge-Aware_Difficulty_Guidance_for_ICCV_2025_paper.html) |  |
| 100 | Highlight |  | [MetaScope: Optics-Driven Neural Network for Ultra-Micro Metalens Endoscopy](https://openaccess.thecvf.com/content/ICCV2025/html/Li_MetaScope_Optics-Driven_Neural_Network_for_Ultra-Micro_Metalens_Endoscopy_ICCV_2025_paper.html) | ✓ |
| 101 | Highlight |  | [Modeling Saliency Dataset Bias](https://openaccess.thecvf.com/content/ICCV2025/html/Kummerer_Modeling_Saliency_Dataset_Bias_ICCV_2025_paper.html) | ✓ |
| 102 | Highlight |  | [ObjectMate: A Recurrence Prior for Object Insertion and Subject-Driven Generation](https://openaccess.thecvf.com/content/ICCV2025/html/Winter_ObjectMate_A_Recurrence_Prior_for_Object_Insertion_and_Subject-Driven_Generation_ICCV_2025_paper.html) |  |
| 103 | Highlight |  | [On the Recovery of Cameras from Fundamental Matrices](https://openaccess.thecvf.com/content/ICCV2025/html/Madhavan_On_the_Recovery_of_Cameras_from_Fundamental_Matrices_ICCV_2025_paper.html) |  |
| 104 | Highlight |  | [PLMP - Point-Line Minimal Problems for Projective SfM](https://openaccess.thecvf.com/content/ICCV2025/html/Kiehn_PLMP_-_Point-Line_Minimal_Problems_for_Projective_SfM_ICCV_2025_paper.html) |  |
| 105 | Highlight |  | [PRM: Photometric Stereo based Large Reconstruction Model](https://openaccess.thecvf.com/content/ICCV2025/html/Ge_PRM_Photometric_Stereo_based_Large_Reconstruction_Model_ICCV_2025_paper.html) |  |
| 106 | Highlight |  | [Phantom: Subject-Consistent Video Generation via Cross-Modal Alignment](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Phantom_Subject-Consistent_Video_Generation_via_Cross-Modal_Alignment_ICCV_2025_paper.html) |  |
| 107 | Highlight |  | [PolarAnything: Diffusion-based Polarimetric Image Synthesis](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_PolarAnything_Diffusion-based_Polarimetric_Image_Synthesis_ICCV_2025_paper.html) |  |
| 108 | Highlight |  | [Prior2Former - Evidential Modeling of Mask Transformers for Assumption-Free Open-World Panoptic Segmentation](https://openaccess.thecvf.com/content/ICCV2025/html/Schmidt_Prior2Former_-_Evidential_Modeling_of_Mask_Transformers_for_Assumption-Free_Open-World_ICCV_2025_paper.html) |  |
| 109 | Highlight |  | [Processing and acquisition traces in visual encoders: What does CLIP know about your camera?](https://openaccess.thecvf.com/content/ICCV2025/html/Ramos_Processing_and_acquisition_traces_in_visual_encoders_What_does_CLIP_ICCV_2025_paper.html) | ✓ |
| 110 | Highlight |  | [RAGDiffusion: Faithful Cloth Generation via External Knowledge Assimilation](https://openaccess.thecvf.com/content/ICCV2025/html/Li_RAGDiffusion_Faithful_Cloth_Generation_via_External_Knowledge_Assimilation_ICCV_2025_paper.html) | ✓ |
| 111 | Highlight |  | [ReME: A Data-Centric Framework for Training-Free Open-Vocabulary Segmentation](https://openaccess.thecvf.com/content/ICCV2025/html/Xuan_ReME_A_Data-Centric_Framework_for_Training-Free_Open-Vocabulary_Segmentation_ICCV_2025_paper.html) |  |
| 112 | Highlight |  | [Region-based Cluster Discrimination for Visual Representation Learning](https://openaccess.thecvf.com/content/ICCV2025/html/Xie_Region-based_Cluster_Discrimination_for_Visual_Representation_Learning_ICCV_2025_paper.html) | ✓ |
| 113 | Highlight |  | [SEGA: A Stepwise Evolution Paradigm for Content-Aware Layout Generation with Design Prior](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_SEGA_A_Stepwise_Evolution_Paradigm_for_Content-Aware_Layout_Generation_with_ICCV_2025_paper.html) |  |
| 114 | Highlight |  | [SGAD: Semantic and Geometric-aware Descriptor for Local Feature Matching](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_SGAD_Semantic_and_Geometric-aware_Descriptor_for_Local_Feature_Matching_ICCV_2025_paper.html) |  |
| 115 | Highlight |  | [Self-Calibrating Gaussian Splatting for Large Field-of-View Reconstruction](https://openaccess.thecvf.com/content/ICCV2025/html/Deng_Self-Calibrating_Gaussian_Splatting_for_Large_Field-of-View_Reconstruction_ICCV_2025_paper.html) |  |
| 116 | Highlight |  | [Similarity Memory Prior is All You Need for Medical Image Segmentation](https://openaccess.thecvf.com/content/ICCV2025/html/Tang_Similarity_Memory_Prior_is_All_You_Need_for_Medical_Image_ICCV_2025_paper.html) | ✓ |
| 117 | Highlight |  | [Sliced Wasserstein Bridge for Open-Vocabulary Video Instance Segmentation](https://openaccess.thecvf.com/content/ICCV2025/html/Qin_Sliced_Wasserstein_Bridge_for_Open-Vocabulary_Video_Instance_Segmentation_ICCV_2025_paper.html) |  |
| 118 | Highlight |  | [Sparfels: Fast Reconstruction from Sparse Unposed Imagery](https://openaccess.thecvf.com/content/ICCV2025/html/Jena_Sparfels_Fast_Reconstruction_from_Sparse_Unposed_Imagery_ICCV_2025_paper.html) | ✓ |
| 119 | Highlight |  | [Straighten Viscous Rectified Flow via Noise Optimization](https://openaccess.thecvf.com/content/ICCV2025/html/Dai_Straighten_Viscous_Rectified_Flow_via_Noise_Optimization_ICCV_2025_paper.html) |  |
| 120 | Highlight |  | [TPG-INR: Target Prior-Guided Implicit 3D CT Reconstruction for Enhanced Sparse-view Imaging](https://openaccess.thecvf.com/content/ICCV2025/html/Cao_TPG-INR_Target_Prior-Guided_Implicit_3D_CT_Reconstruction_for_Enhanced_Sparse-view_ICCV_2025_paper.html) |  |
| 121 | Highlight |  | [TurboVSR: Fantastic Video Upscalers and Where to Find Them](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_TurboVSR_Fantastic_Video_Upscalers_and_Where_to_Find_Them_ICCV_2025_paper.html) |  |
| 122 | Highlight |  | [Unleashing Vecset Diffusion Model for Fast Shape Generation](https://openaccess.thecvf.com/content/ICCV2025/html/Lai_Unleashing_Vecset_Diffusion_Model_for_Fast_Shape_Generation_ICCV_2025_paper.html) |  |
| 123 | Highlight |  | [VRM: Knowledge Distillation via Virtual Relation Matching](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_VRM_Knowledge_Distillation_via_Virtual_Relation_Matching_ICCV_2025_paper.html) |  |
| 124 | Highlight |  | [Video Individual Counting for Moving Drones](https://openaccess.thecvf.com/content/ICCV2025/html/Fan_Video_Individual_Counting_for_Moving_Drones_ICCV_2025_paper.html) |  |
| 125 | Highlight |  | [Video Motion Graphs](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Video_Motion_Graphs_ICCV_2025_paper.html) |  |
| 126 | Highlight |  | [VolumetricSMPL: A Neural Volumetric Body Model for Efficient Interactions, Contacts, and Collisions](https://openaccess.thecvf.com/content/ICCV2025/html/Mihajlovic_VolumetricSMPL_A_Neural_Volumetric_Body_Model_for_Efficient_Interactions_Contacts_ICCV_2025_paper.html) |  |
| 127 | Highlight |  | [Wasserstein Style Distribution Analysis and Transform for Stylized Image Generation](https://openaccess.thecvf.com/content/ICCV2025/html/Yu_Wasserstein_Style_Distribution_Analysis_and_Transform_for_Stylized_Image_Generation_ICCV_2025_paper.html) |  |
| 128 | Highlight |  | [What to Distill? Fast Knowledge Distillation with Adaptive Sampling](https://openaccess.thecvf.com/content/ICCV2025/html/Chae_What_to_Distill_Fast_Knowledge_Distillation_with_Adaptive_Sampling_ICCV_2025_paper.html) | ✓ |

（ObjectMate は本文を抽出できなかったため統計から除外。一覧には残している）
