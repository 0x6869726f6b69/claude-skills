#!/usr/bin/env python
"""venue-style-writer: 学会ごとの「最高評価論文コーパス」を作り、文体の統計を取り、原稿と比べる。

サブコマンド
  list      公式の miniconf JSON（Oral / Highlight などの decision つき）から論文一覧を作る
  fetch     一覧の PDF を取得して本文テキストに変換する（既定では PDF は変換後に消す）
  stats     本文テキストから文体の統計（節構成・文長・語彙・定型句）を集計する
  abstracts 全採択論文の要旨で、最高評価（Oral / Highlight）とそれ以外を比べる
  check     手元の原稿（.tex / .md / .txt）を学会の統計と比べ、外れている点を挙げる
  search    取得済みコーパスで言い回しの使用例を探す（言い回しの確認用。まとめて写さない）

例（ICCV 2025）
  python corpus.py list --venue iccv2025 -o work/papers.json
  python corpus.py fetch work/papers.json --out work/corpus --oral all --highlight 64 --seed 0
  python corpus.py stats work/corpus -o work/stats.json
  python corpus.py abstracts --venue iccv2025 -o work/abstract_stats.json
  python corpus.py check draft.tex --stats <skill_dir>/references/venues/iccv/stats.json

必要なもの：Python 3.9+、PyMuPDF（fetch のみ）、curl かネット接続。
"""
from __future__ import annotations

import argparse
import collections
import html
import json
import math
import os
import random
import re
import statistics
import sys
import time
import unicodedata
import urllib.request
from pathlib import Path

UA = "Mozilla/5.0 (compatible; venue-style-writer/1.0)"

# ---------------------------------------------------------------------------
# 学会の登録。新しい学会を足すときはここに 1 行足す（references/adding_a_venue.md を参照）。
#   miniconf     : 公式バーチャルサイトの orals-posters JSON（decision に採択区分が入っている）
#   index        : PDF の場所を引くための一覧ページ（CVF Open Access、PMLR の巻など）
#   pdf_from     : "cvf" | "pmlr" | "neurips"（index のタイトルで照合する）| "anthology"（ACL Anthology）
#                  | "miniconf"（JSON の paper_pdf_url をそのまま使う。ECCV）
#   decision_map : JSON の decision の文字列 → 区分名（oral / highlight / spotlight / poster）
#   oral_event   : True なら、Oral の発表枠（eventtype == "Oral"）がある論文を oral とする
#                  （ICML 2026 のように decision が spotlight のまま Oral 発表に選ばれる年がある）
#   spotlight_event : True なら、Spotlight の発表枠がある論文を spotlight とする（ECCV 2026）
# ---------------------------------------------------------------------------
VENUES = {
    "iccv2025": {
        "name": "ICCV 2025",
        "miniconf": "https://iccv.thecvf.com/static/virtual/data/iccv-2025-orals-posters.json",
        "index": "https://openaccess.thecvf.com/ICCV2025?day=all",
        "pdf_from": "cvf",
        "top": ["oral", "highlight"],
        "verified": "2026-11-30",
    },
    "icml2025": {
        "name": "ICML 2025",
        "miniconf": "https://icml.cc/static/virtual/data/icml-2025-orals-posters.json",
        "index": "https://proceedings.mlr.press/v267/",
        "pdf_from": "pmlr",
        "decision_map": {"accept (oral)": "oral", "accept (spotlight poster)": "spotlight",
                         "accept (poster)": "poster"},
        "top": ["oral", "spotlight"],
        "verified": "2026-11-30",
    },
    "icml2026": {
        "name": "ICML 2026",
        "miniconf": "https://icml.cc/static/virtual/data/icml-2026-orals-posters.json",
        "index": "https://proceedings.mlr.press/v306/",
        "pdf_from": "pmlr",
        "decision_map": {"accept (spotlight)": "spotlight", "accept (regular)": "poster",
                         "accept (poster)": "poster"},
        "oral_event": True,
        "abstracts": "https://icml.cc/static/virtual/data/icml-2026-abstracts.json",
        "top": ["oral", "spotlight"],
        "verified": "2026-11-30",
    },
    # ACL：miniconf JSON は無い。ACL Anthology の XML（GitHub の acl-org/acl-anthology）の
    # <award name="..."/> を最高評価の印に使う。PDF は aclanthology.org から。
    "acl2025": {
        "name": "ACL 2025",
        "anthology_xml": "https://raw.githubusercontent.com/acl-org/acl-anthology/master/data/xml/2025.acl.xml",
        "anthology_prefix": "2025.acl",
        "volumes": ["long"],
        "pdf_from": "anthology",
        "top": ["award"],
        "verified": "2026-11-30",
    },
    "acl2026": {
        "name": "ACL 2026",
        "anthology_xml": "https://raw.githubusercontent.com/acl-org/acl-anthology/master/data/xml/2026.acl.xml",
        "anthology_prefix": "2026.acl",
        "volumes": ["long"],
        "pdf_from": "anthology",
        "top": ["award"],
        "verified": "2026-11-30",
    },
    # EMNLP：ACL と同じく Anthology の XML。main の巻に long と short の両方が入っている（巻が分かれていない）。
    # 受賞（Best / Outstanding / SAC Highlight / Resource / Theme / Social Impact など）を最高評価とする。
    "emnlp2025": {
        "name": "EMNLP 2025",
        "anthology_xml": "https://raw.githubusercontent.com/acl-org/acl-anthology/master/data/xml/2025.emnlp.xml",
        "anthology_prefix": "2025.emnlp",
        "volumes": ["main"],
        "pdf_from": "anthology",
        "top": ["award"],
        "verified": "2026-12-01",
    },
    "emnlp2026": {
        "name": "EMNLP 2026",
        "anthology_xml": "https://raw.githubusercontent.com/acl-org/acl-anthology/master/data/xml/2026.emnlp.xml",
        "anthology_prefix": "2026.emnlp",
        "volumes": ["main"],
        "pdf_from": "anthology",
        "top": ["award"],
        "verified": "2026-12-01",
    },
    # NAACL：2026 年の回は無い（2024 メキシコシティ、2025 アルバカーキ、次は 2027）。Anthology の XML に
    # 受賞の印が無いので、公式の発表（2024 は公式サイトのニュースから張られた発表スライド、2025 は公式ブログ）
    # から本会議の賞を書き写し、marks の titles で付ける。Demo・Industry・SRW の賞は入れない。
    # EACL：2023（main の巻）・2024・2026（long と short）。2025 年の回は無く、次は 2027 年。受賞は XML の <award> に
    # 入っているが賞の名前が無いので、2023・2024 は公式の Best Paper Awards のページから名前を書き写す。
    # 2026 のページは受賞論文を載せていない（XML の <award> に選考理由の文だけがある）。
    "eacl2023": {
        "name": "EACL 2023",
        "anthology_xml": "https://raw.githubusercontent.com/acl-org/acl-anthology/master/data/xml/2023.eacl.xml",
        "anthology_prefix": "2023.eacl",
        "volumes": ["main"],
        "pdf_from": "anthology",
        "marks": [{"url": "https://2023.eacl.org/program/best-paper/",
                   "decision": "award",
                   "titles": [
                       ("Best Long Paper", "COMPS: Conceptual Minimal Pair Sentences for testing Robust Property Knowledge and its Inheritance in Pre-trained Language Models"),
                       ("Best Long Paper", "WINODICT: Probing language models for in-context word acquisition"),
                       ("Outstanding Paper", "LoRaLay: A Multilingual and Multimodal Dataset for Long Range and Layout-Aware Summarization"),
                       ("Outstanding Paper", "Identifying the limits of transformers when performing model-checking with natural language"),
                       ("Outstanding Paper", "ZELDA: A Comprehensive Benchmark for Supervised Entity Disambiguation"),
                       ("Outstanding Paper", "Iterative Document-level Information Extraction via Imitation Learning"),
                       ("Outstanding Paper", "PCC: Paraphrasing with Bottom-k Sampling and Cyclic Learning for Curriculum Data Augmentation"),
                       ("Outstanding Paper", "A Human Subject Study of Named Entity Recognition in Conversational Music Recommendation Queries"),
                       ("Outstanding Paper", "Don't Blame the Annotator: Bias Already Starts in the Annotation Instructions"),
                       ("Outstanding Paper", "USCORE: An Effective Approach to Fully Unsupervised Evaluation Metrics for Machine Translation"),
                       ("Outstanding Paper", "LongEval: Guidelines for Human Evaluation of Faithfulness in Long-form Summarization"),
                       ("Outstanding Paper", "NusaX: Multilingual Parallel Sentiment Dataset for 10 Indonesian Local Languages"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-01",
    },
    "eacl2024": {
        "name": "EACL 2024",
        "anthology_xml": "https://raw.githubusercontent.com/acl-org/acl-anthology/master/data/xml/2024.eacl.xml",
        "anthology_prefix": "2024.eacl",
        "volumes": ["long", "short"],
        "pdf_from": "anthology",
        "marks": [{"url": "https://2024.eacl.org/program/best-paper/",
                   "decision": "award",
                   "titles": [
                       ("Best Paper", "LOCOST: State-Space Models for Long Document Abstractive Summarization"),
                       ("Best Non-Publicized Paper", "Leak, Cheat, Repeat: Data Contamination and Evaluation Malpractices in Closed-Source LLMs"),
                       ("Outstanding Paper", "Semantic Sensitivities and Inconsistent Predictions: Measuring the Fragility of NLI Models"),
                       ("Outstanding Paper", "MLCopilot: Unleashing the Power of Large Language Models in Solving Machine Learning Tasks"),
                       ("Outstanding Paper", "Kardeş-NLU: Transfer to Low-Resource Languages with Big Brother's Help – A Benchmark and Evaluation for Turkic Languages"),
                       ("Outstanding Paper", "Centering the Speech Community"),
                       ("Evaluation and Model Insight", "Diffusion-NAT: Self-Prompting Discrete Diffusion for Non-Autoregressive Text Generation"),
                       ("Resource Paper", "M4: Multi-generator, Multi-domain, and Multi-lingual Black-Box Machine-Generated Text Detection"),
                       ("Low-Resource Paper", "Quality Does Matter: A Detailed Look at the Quality and Utility of Web-Mined Parallel Corpora"),
                       ("Social Impact", "Sensitivity, Performance, Robustness: Deconstructing the Effect of Sociodemographic Prompting"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-01",
    },
    "eacl2026": {
        "name": "EACL 2026",
        "anthology_xml": "https://raw.githubusercontent.com/acl-org/acl-anthology/master/data/xml/2026.eacl.xml",
        "anthology_prefix": "2026.eacl",
        "volumes": ["long", "short"],
        "pdf_from": "anthology",
        "top": ["award"],
        "verified": "2026-12-01",
    },
    "naacl2024": {
        "name": "NAACL 2024",
        "anthology_xml": "https://raw.githubusercontent.com/acl-org/acl-anthology/master/data/xml/2024.naacl.xml",
        "anthology_prefix": "2024.naacl",
        "volumes": ["long", "short"],
        "pdf_from": "anthology",
        "marks": [{"url": "https://docs.google.com/presentation/d/1TVDooAZqkNObz5ysVhDFtqnnVHR-u8wqYvgix-gzPMs",
                   "decision": "award",
                   "titles": [
                       ("Best Paper", "Visual Grounding Helps Learn Word Meanings in Low-Data Regimes"),
                       ("Best Paper", "Evaluating the Deductive Competence of Large Language Models"),
                       ("Outstanding Paper", "LM-Infinite: Zero-Shot Extreme Length Generalization for Large Language Models"),
                       ("Outstanding Paper", "Defining and Detecting Vulnerability in Human Evaluation Guidelines: A Preliminary Study Towards Reliable NLG Evaluation"),
                       ("Outstanding Paper", "Unlocking Emergent Modularity in Large Language Models"),
                       ("Outstanding Paper", "R-Tuning: Instructing Large Language Models to Say 'I Don't Know'"),
                       ("Outstanding Paper", "Teaching Language Models to Self-Improve through Interactive Demonstrations"),
                       ("Outstanding Paper", "A Pretrainer's Guide to Training Data: Measuring the Effects of Data Age, Domain Coverage, Quality, & Toxicity"),
                       ("Theme Track", "Grammar-based Data Augmentation for Low-Resource Languages: The Case of Guarani-Spanish Neural Machine Translation"),
                       ("Social Impact", "Understanding the Capabilities and Limitations of Large Language Models for Cultural Commonsense"),
                       ("Resource", "Exploring Cross-Cultural Differences in English Hate Speech Annotations: From Dataset Construction to Analysis"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-01",
    },
    "naacl2025": {
        "name": "NAACL 2025",
        "anthology_xml": "https://raw.githubusercontent.com/acl-org/acl-anthology/master/data/xml/2025.naacl.xml",
        "anthology_prefix": "2025.naacl",
        "volumes": ["long", "short"],
        "pdf_from": "anthology",
        "marks": [{"url": "https://2025.naacl.org/blog/best-papers/",
                   "decision": "award",
                   "titles": [
                       ("Best Paper", "The BiGGen Bench: A Principled Benchmark for Fine-grained Evaluation of Language Models with Language Models"),
                       ("Best Paper Runner-Up", "REL-A.I.: An Interaction-Centered Approach To Measuring Human-LM Reliance"),
                       ("Best Social Impact", "FLEURS-ASL: Including American Sign Language in Massively Multilingual Multitask Evaluation"),
                       ("Best Theme Paper", "WorldCuisines: A Massive-Scale Benchmark for Multilingual and Multicultural Visual Question Answering on Global Cuisines"),
                       ("Best Theme Paper Runner-Up", "Developing multilingual speech synthesis system for Ojibwe, Mi'kmaq, and Maliseet"),
                       ("Outstanding Paper", "PeerQA: A Scientific Question Answering Dataset from Peer Reviews"),
                       ("Outstanding Paper", "Is your benchmark truly adversarial? AdvScore: Evaluating Human-Grounded Adversarialness"),
                       ("Outstanding Paper", "NLI under the Microscope: What Atomic Hypothesis Decomposition Reveals"),
                       ("Outstanding Paper", "IrokoBench: A New Benchmark for African Languages in the Age of Large Language Models"),
                       ("Outstanding Paper", "ACCORD: Closing the Commonsense Measurability Gap"),
                       ("Outstanding Paper", "DrawEduMath: Evaluating Vision Language Models with Expert-Annotated Students' Hand-Drawn Math Images"),
                       ("Outstanding Paper", "A Logical Fallacy-Informed Framework for Argument Generation"),
                       ("Outstanding Paper", "Learning vs Retrieval: The Role of In-Context Examples in Regression with Large Language Models"),
                       ("Outstanding Paper", "Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models"),
                       ("Outstanding Paper", "How Good Are LLMs for Literary Translation, Really? Literary Translation Evaluation with Humans and LLMs"),
                       ("SAC Award (Generation)", "Decoding Speculative Decoding"),
                       ("SAC Award (Interpretability)", "On Behalf of the Stakeholders: Trends in NLP Model Interpretability in the Era of LLMs"),
                       ("SAC Award (Language Modeling)", "In-Context Learning with Long-Context Models: An In-Depth Exploration"),
                       ("SAC Award (Linguistic Theories)", "Language Models Largely Exhibit Human-like Constituent Ordering Preferences"),
                       ("SAC Award (Low-resource)", "Advancing MoE Efficiency: A Collaboration-Constrained Routing (C2R) Strategy for Better Expert Parallelism Design"),
                       ("SAC Award (Resources and Evaluation)", "Unifying AI Tutor Evaluation: An Evaluation Taxonomy for Pedagogical Ability Assessment of LLM-Powered AI Tutors"),
                       ("SAC Award (Special Theme)", "Meta-Cultural Competence: Climbing the Right Hill of Cultural Awareness"),
                       ("SAC Award (Speech)", "Behavior-SD: Behaviorally Aware Spoken Dialogue Generation with Large Language Models"),
                       ("SAC Award (Summarization)", "Coverage-based Fairness in Multi-document Summarization"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-01",
    },
    # IJCAI：Oral / Spotlight の区分が無く、本会議の論文の賞は Distinguished Paper だけ（毎年 3 本）。
    # 名簿と PDF は ijcai.org の proceedings のページ（load_ijcai）。受賞は AIhub の発表（開会式で発表された
    # 一覧を載せている）から書き写す。最高評価が少ないので、fetch で --poster を使って通常の採択論文も足す。
    "ijcai2024": {
        "name": "IJCAI 2024",
        "index": "https://www.ijcai.org/proceedings/2024/",
        "pdf_from": "ijcai",
        "tracks": ["Main Track"],
        "marks": [{"url": "https://aihub.org/2024/08/07/congratulations-to-the-ijcai2024-distinguished-paper-award-winners/",
                   "decision": "award",
                   "titles": [
                       ("Distinguished Paper", "Online Combinatorial Optimization with Group Fairness Constraints"),
                       ("Distinguished Paper", "Enhancing Controlled Query Evaluation Through Epistemic Policies"),
                       ("Distinguished Paper", "Online Learning of Capacity-Based Preference Models"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-01",
    },
    "ijcai2025": {
        "name": "IJCAI 2025",
        "index": "https://www.ijcai.org/proceedings/2025/",
        "pdf_from": "ijcai",
        "tracks": ["Main Track"],
        "marks": [{"url": "https://aihub.org/2025/08/20/congratulations-to-the-ijcai2025-distinguished-paper-award-winners/",
                   "decision": "award",
                   "titles": [
                       ("Distinguished Paper", "Combining MORL with Restraining Bolts to Learn Normative Behaviour"),
                       ("Distinguished Paper", "Boost Embodied AI Models with Robust Compression Boundary"),
                       ("Distinguished Paper", "Speeding Up Hyper-Heuristics With Markov-Chain Operator Selection and the Only-Worsening Acceptance Operator"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-01",
    },
    "ijcai2026": {
        "name": "IJCAI 2026",
        "index": "https://www.ijcai.org/proceedings/2026/",
        "pdf_from": "ijcai",
        # 2026 年のページでは Main Track の分野のうち Search と Uncertainty in AI が section_title として出る
        "tracks": ["Main Track", "Search", "Uncertainty in AI"],
        "marks": [{"url": "https://aihub.org/?p=21111",
                   "decision": "award",
                   "titles": [
                       ("Distinguished Paper", "Approximate Strategyproofness in Approval-Based Budget Division"),
                       ("Distinguished Paper", "Tuple Inconsistency Measures: Toward Explaining Query Answers"),
                       ("Distinguished Paper", "StreamTimer: Efficient Inference for Long-Context Time Series Transformers"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-01",
    },
    # AAAI：proceedings（ojs.aaai.org）はボット判定のページで守られているので使わない（回避しない）。
    # 名簿は公式の Oral の発表スケジュール（PDF）と受賞の一覧から作り、本文は著者が arXiv に置いた版を
    # `arxiv` サブコマンドで探す。fetch --check aaai で AAAI の採択版の書式のものだけを残す。
    # 見出しに番号が無い（aaai.sty の既定）ので font_heads で太字・大きい字の行を見出しとみなす。
    "aaai2024": {
        "name": "AAAI 2024",
        "pdf_from": "arxiv",
        "font_heads": True,
        "marks": [{"url": "https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/",
                   "decision": "award", "add_missing": True,
                   "titles": [
                       ("Outstanding Paper", "GxVAEs: Two Joint VAEs Generate Hit Molecules from Gene Expression Profiles"),
                       ("Outstanding Paper", "Reliable Conflictive Multi-view Learning"),
                       ("Outstanding Paper", "Proportional Aggregation of Preferences for Sequential Decision Making"),
                       ("Best Paper, AI for Social Impact", "DISCount: Counting in Large Image Collections with Detector-Based Importance Sampling"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-01",
    },
    "aaai2025": {
        "name": "AAAI 2025",
        "pdf_from": "arxiv",
        "font_heads": True,
        # セルの高さで切れたタイトルがある（PDF の中で切れている）。arxiv で先頭一致で探す
        "schedule_pdfs": [{"url": "https://aaai.org/wp-content/uploads/2025/02/AAAI-25-Main-Track-Oral-Talks-Schedule-2.22.pdf",
                           "decision": "oral", "mode": "table"}],
        "marks": [{"url": "https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/",
                   "decision": "award", "add_missing": True,
                   "titles": [
                       ("Outstanding Paper", "Every Bit Helps: Achieving the Optimal Distortion with a Few Queries"),
                       ("Outstanding Paper", "Efficient Rectification of Neuro-Symbolic Reasoning Inconsistencies by Abductive Reflection"),
                       ("Outstanding Paper", "Revelations: A Decidable Class of POMDPs with Omega-Regular Objectives"),
                       ("Outstanding Paper, AI for Social Impact", "DivShift: Exploring Domain-Specific Distribution Shifts in Large-Scale, Volunteer-Collected Biodiversity Datasets"),
                   ]}],
        "top": ["award", "oral"],
        "verified": "2026-12-01",
    },
    "aaai2026": {
        "name": "AAAI 2026",
        "pdf_from": "arxiv",
        "font_heads": True,
        "schedule_pdfs": [{"url": "https://aaai.org/2026-main-track-presentations/", "decision": "oral", "mode": "words"}],
        "marks": [{"url": "https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/",
                   "decision": "award", "add_missing": True,
                   "titles": [
                       ("Outstanding Paper", "Model Change for Description Logic Concepts"),
                       ("Outstanding Paper", "Causal Structure Learning for Dynamical Systems with Theoretical Score Analysis"),
                       ("Outstanding Paper", "ReconVLA: Reconstructive Vision-Language-Action Model as Effective Robot Perceiver"),
                       ("Outstanding Paper", "High-Pass Matters: Theoretical Insights and Sheaflet-Based Design for Hypergraph Neural Networks"),
                       ("Outstanding Paper", "LLM2CLIP: Powerful Language Model Unlocks Richer Cross-Modality Representation"),
                       ("Best Paper, AI Alignment", "On the Alignment of Large Language Models with Global Human Opinion"),
                       ("Best Paper, AI for Social Impact", "PlantTraitNet: An Uncertainty-Aware Multimodal Framework for Global-Scale Plant Trait Inference from Citizen Science Data"),
                       ("Best Paper, AI for Social Impact", "Generalizable Slum Detection from Satellite Imagery with Mixture-of-Experts"),
                   ]}],
        "top": ["award", "oral"],
        "verified": "2026-12-01",
    },
    # KDD：ACM Digital Library はボット判定（Cloudflare）で守られているので使わない（回避しない）。Oral の区分は無い。
    # 名簿は公式サイトの Research Track の採択論文の一覧（2025）と、受賞のページ（4 トラック）から作り、本文は arXiv の版を
    # `arxiv` で探し、fetch --check kdd で ACM の sigconf の採択版の書式のものだけを残す。
    "kdd2025": {
        "name": "KDD 2025",
        "pdf_from": "arxiv",
        "roster_pages": [{"url": "https://kdd.org/kdd2025/research-track-papers-2/",
                          "regex": r"<td><strong>(.*?)</strong><br\s*/?>\s*DOI:", "track": "Research"}],
        "marks": [{"url": "https://kdd.org/kdd2025/awards/", "decision": "award", "add_missing": True,
                   "titles": [
                       ("Best Paper, Research", "Improving Group Robustness on Spurious Correlation via Evidential Alignment"),
                       ("Best Paper Runner-up, Research", "Monitoring Robustness and Individual Fairness"),
                       ("Best Paper Honorable Mention, Research", "SIGEM: A Simple Yet Effective Similarity Based Graph Embedding Method"),
                       ("Best Student Paper, Research", "Taming Recommendation Bias with Causal Intervention on Evolving Personal Popularity"),
                       ("Best Student Paper Runner-up, Research", "Brain Effective Connectivity Estimation via Fourier Spatiotemporal Attention"),
                       ("Best Student Paper Honorable Mention, Research", "Verification of Incomplete Graph Unlearning Through Adversarial Perturbations"),
                       ("Best Paper, ADS", "Evaluating Decision Rules Across Many Weak Experiments"),
                       ("Best Paper Runner-up, ADS", "Put Teacher in Student's Shoes: Cross-Distillation for Ultra-compact Model Compression Framework"),
                       ("Best Paper Honorable Mention, ADS", "Web Scale Graph Mining for Cyber Threat Intelligence"),
                       ("Best Paper Honorable Mention, ADS", "VLM as Policy: Common-Law Content Moderation Framework for Short Video Platform"),
                       ("Best Paper, Datasets and Benchmarks", "When Heterophily Meets Heterogeneity: Challenges and a New Large-Scale Graph Benchmark"),
                       ("Best Paper Runner-up, Datasets and Benchmarks", "A Guide to Misinformation Detection Data and Evaluation"),
                       ("Best Paper Runner-up, Datasets and Benchmarks", "HtFLlib: A Comprehensive Heterogeneous Federated Learning Library and Benchmark"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-01",
    },
    "kdd2026": {
        "name": "KDD 2026",
        "pdf_from": "arxiv",
        "marks": [{"url": "https://kdd2026.kdd.org/awards/", "decision": "award", "add_missing": True,
                   "titles": [
                       ("Best Paper, Research", "PiPNN: Ultra-Scalable Graph-based Nearest Neighbor Indexing"),
                       ("Best Paper Runner-up, Research", "Submodular Maximization under Supermodular Constraints: Greedy Guarantees"),
                       ("Best Paper Honorable Mention, Research", "EARTH: Accelerating Spatiotemporal Network K-function-Based Analytics"),
                       ("Best Student Paper, Research", "SCOPE: Cost-Efficient Model Selection for Compound AI Systems under Quality Constraints"),
                       ("Best Paper, ADS", "MCGrad: Multicalibration at Web Scale"),
                       ("Best Paper Runner-up, ADS", "Deep-learning Causal Retrieval Optimization for Efficient E-Commerce Distribution in Pinterest"),
                       ("Best Paper Honorable Mention, ADS", "DeGRe: Dense-supervised Generative Reranking for Recommendation"),
                       ("Best Paper, Datasets and Benchmarks", "CRAG-MM: Multi-modal Multi-turn Comprehensive RAG Benchmark"),
                       ("Best Paper Runner-up, Datasets and Benchmarks", "FireSentry: A Multi-Modal Spatio-temporal Benchmark Dataset for Fine-Grained Wildfire Spread Forecasting"),
                       ("Best Paper Honorable Mention, Datasets and Benchmarks", "QuaMap: A Multi-Backend Benchmark Dataset for Quantum Circuit Mapping and Learning-Based Compiler Evaluation"),
                       ("Best Paper, AI4Science", "Epistemic-Aware Vision-Language Foundation Model for Fetal Ultrasound Interpretation"),
                       ("Best Paper Runner-up, AI4Science", "From Surface to Depth: Diagnosing Ocean Vertical Velocity with 3D Frequency Operator"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-01",
    },
    # PAKDD：Springer（LNAI）の PDF は有料なので、著者が arXiv に置いた LNCS の版を使う（pdf_from "arxiv"）。
    # 名簿は公式サイトの採択論文の一覧（roster_pages。start / end でトラックの部分だけを切り出す）。
    # Survey Track（18 ページ）と 2026 年の Special Session on DSFA は入れない。受賞は pakdd.org/awards.html から
    # （2026 年の Best Student Paper はそのページでは 2025 年の題名の写し間違いなので、著者から採択一覧の題名を取った）。
    "pakdd2024": {
        "name": "PAKDD 2024",
        "pdf_from": "arxiv",
        "roster_pages": [{"url": "https://pakdd2024.org/accepted-papers/", "track": "Research",
                          "regex": r'<tr>\s*<td align="left">(.*?)</td>\s*<td align="left">'}],
        "marks": [{"url": "https://pakdd.org/awards.html", "decision": "award", "add_missing": True,
                   "titles": [
                       ("Best Paper", "Interpreting Pretrained Language Models via Concept Bottlenecks"),
                       ("Best Paper Runner-up", "SEE: Spherical Embedding Expansion for Improving Deep Metric Learning"),
                       ("Best Paper Runner-up", "Adversarial-Robust Transfer Learning for Medical Imaging via Domain Assimilation"),
                       ("Best Student Paper", "Towards Cost-Efficient Federated Multi-Agent RL with Learnable Aggregation"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-02",
    },
    "pakdd2025": {
        "name": "PAKDD 2025",
        "pdf_from": "arxiv",
        "roster_pages": [
            {"url": "https://pakdd2025.org/accepted-papers/", "track": "Research", "start": "Main Track</h2>", "end": "<h2",
             "regex": r'<p class="font-medium">#\d+\s*(.*?)</p>'},
            {"url": "https://pakdd2025.org/accepted-papers/", "track": "LLM", "start": "Special Track on LLMs</h2>", "end": "<h2",
             "regex": r'<p class="font-medium">#\d+\s*(.*?)</p>'},
        ],
        "marks": [{"url": "https://pakdd.org/awards.html", "decision": "award", "add_missing": True,
                   "titles": [
                       ("Best Paper", "LiSA: Leveraging Link Recommender to Attack Graph Neural Networks via Subgraph Injection"),
                       ("Best Student Paper", "DiPPSI: Diffusion-based Pulsative Physiological Signal Imputation"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-02",
    },
    "pakdd2026": {
        "name": "PAKDD 2026",
        "pdf_from": "arxiv",
        "roster_pages": [
            {"url": "https://www.pakdd2026.org/accepted-papers", "track": "Research", "start": "Main Track</h2>", "end": "<h2",
             "regex": r'<tr class="[^"]*"><td[^>]*>\d+</td><td[^>]*>(.*?)</td>'},
            {"url": "https://www.pakdd2026.org/accepted-papers", "track": "LLM",
             "start": "Special Track on LLMs for Data Science</h2>", "end": "<h2",
             "regex": r'<tr class="[^"]*"><td[^>]*>\d+</td><td[^>]*>(.*?)</td>'},
        ],
        "marks": [{"url": "https://pakdd.org/awards.html", "decision": "award", "add_missing": True,
                   "titles": [
                       ("Best Paper", "From Soft Logic to Hard Rules: A Differentiable Boolean Framework for Interpretable and Balanced Classification"),
                       ("Best Student Paper", "Dodgersort: Uncertainty-Aware VLM-Guided Human-in-the-Loop Pairwise Ranking"),
                   ]}],
        "top": ["award"],
        "verified": "2026-12-02",
    },
    # COLT：PMLR の巻のページそのものを名簿にする（miniconf が無い。load_pmlr_volume）。Oral の区分は無く、
    # 最高評価は Best Paper と Best Student Paper（Mark Fulk Award）。著者が proceedings を辞退した論文は
    # 2–3 ページの要旨しか載らないので、min_pages で外し、受賞なら arXiv の版を別に探す（fetch --check colt）。
    # Open Problem の論文も外す。2025 年の受賞は公式の受賞のページが無く、受賞者の大学の発表から取った。
    "colt2024": {
        "name": "COLT 2024", "pdf_from": "pmlr", "index": "https://proceedings.mlr.press/v247/", "min_pages": 4,
        "marks": [{"url": "https://learningtheory.org/colt2024/awards.html", "decision": "award",
                   "titles": [
                       ("Best Paper", "The Price of Adaptivity in Stochastic Convex Optimization"),
                       ("Best Paper", "Smoothed Analysis for Learning Concepts with Low Intrinsic Dimension"),
                       ("Best Student Paper", "Improved Hardness Results for Learning Intersections of Halfspaces"),
                   ]}],
        "top": ["award"], "verified": "2026-12-02",
    },
    "colt2025": {
        "name": "COLT 2025", "pdf_from": "pmlr", "index": "https://proceedings.mlr.press/v291/", "min_pages": 4,
        "marks": [{"url": "https://engineering.yale.edu/ (Yale), https://www.cs.wisc.edu/ (UW-Madison), https://iiis.tsinghua.edu.cn/ (Tsinghua)",
                   "decision": "award",
                   "titles": [
                       ("Best Paper", "What Makes Treatment Effects Identifiable? Characterizations and Estimators Beyond Unconfoundedness (Extended Abstract)"),
                       ("Best Student Paper (Mark Fulk Award)", "Faster Algorithms for Agnostically Learning Disjunctions and their Implications"),
                       ("Best Student Paper", "Solving Convex-Concave Problems with $\\mathcal{O}(\\epsilon^{-4/7})$ Second-Order Oracle Complexity"),
                   ]}],
        "top": ["award"], "verified": "2026-12-02",
    },
    "colt2026": {
        "name": "COLT 2026", "pdf_from": "pmlr", "index": "https://proceedings.mlr.press/v336/", "min_pages": 4,
        "marks": [{"url": "https://learningtheory.org/colt2026/awards.html", "decision": "award",
                   "titles": [
                       ("Best Paper", "Optimal Reconstruction from Linear Queries"),
                       ("Best Student Paper (Mark Fulk Award)", "Minimax Limits of $k$-Fold Cross-Validation via Majority"),
                   ]}],
        "top": ["award"], "verified": "2026-12-02",
    },
    # AISTATS：区分は virtual.aistats.org の miniconf JSON、PDF は PMLR（v238 / v258 / v300、オープンアクセス）。
    # Oral は 2024 が 40 本、2025 が 37 本、2026 は 1 セッション 1 本の 8 本。受賞は公式の発表から書き写す
    # （2024 は Best Paper が無く、Oral から 7 本の Outstanding Student Paper Highlights）。Test of Time は 10 年前の論文なので入れない。
    "aistats2024": {
        "name": "AISTATS 2024",
        "miniconf": "https://virtual.aistats.org/static/virtual/data/aistats-2024-orals-posters.json",
        "index": "https://proceedings.mlr.press/v238/",
        "pdf_from": "pmlr",
        "decision_map": {"accept (oral)": "oral", "accept (poster)": "poster"}, "oral_event": True,
        "marks": [{"url": "https://aistats.org/aistats2024/awards.html", "decision": "award",
                   "titles": [
                       ("Outstanding Student Paper Highlight", "Learning-Based Algorithms for Graph Searching Problems"),
                       ("Outstanding Student Paper Highlight", "End-to-end Feature Selection Approach for Learning Skinny Trees"),
                       ("Outstanding Student Paper Highlight", "Online Learning of Decision Trees with Thompson Sampling"),
                       ("Outstanding Student Paper Highlight", "Learning to Defer to a Population: A Meta-Learning Approach"),
                       ("Outstanding Student Paper Highlight", "Mixed Models with Multiple Instance Learning"),
                       ("Outstanding Student Paper Highlight", "Functional Flow Matching"),
                       ("Outstanding Student Paper Highlight", "Deep Classifier Mimicry without Data Access"),
                   ]}],
        "top": ["award", "oral"], "verified": "2026-12-02",
    },
    "aistats2025": {
        "name": "AISTATS 2025",
        "miniconf": "https://virtual.aistats.org/static/virtual/data/aistats-2025-orals-posters.json",
        "index": "https://proceedings.mlr.press/v258/",
        "pdf_from": "pmlr",
        "decision_map": {"accept (oral)": "oral", "accept (poster)": "poster"}, "oral_event": True,
        "marks": [{"url": "https://aistats.org/aistats2025/awards.html", "decision": "award",
                   "titles": [
                       ("Best Paper", "Variational Inference in Location-Scale Families: Exact Recovery of the Mean and Correlation Matrix"),
                       ("Best Student Paper", "Pick-to-Learn and Self-Certified Gaussian Process Approximations"),
                   ]}],
        "top": ["award", "oral"], "verified": "2026-12-02",
    },
    "aistats2026": {
        "name": "AISTATS 2026",
        "miniconf": "https://virtual.aistats.org/static/virtual/data/aistats-2026-orals-posters.json",
        "index": "https://proceedings.mlr.press/v300/",
        "pdf_from": "pmlr",
        "decision_map": {"accept (oral)": "oral", "accept (poster)": "poster"}, "oral_event": True,
        "marks": [{"url": "https://virtual.aistats.org/virtual/2026/eventlistwithbios/Award (award names: UC Irvine and UBC news)",
                   "decision": "award",
                   "titles": [
                       ("Best Paper", "EventFlow: Forecasting Temporal Point Processes with Flow Matching"),
                       ("Best Student Paper", "We Still Don't Understand High-Dimensional Bayesian Optimization"),
                   ]}],
        "top": ["award", "oral"], "verified": "2026-12-02",
    },
    # UAI：miniconf が無いので、PMLR の巻（v244 / v286 / v337）を名簿にし（load_pmlr_volume）、Oral は公式の Schedule の
    # 発表枠から、受賞は公式の Best Papers のページ（2026 は Schedule の印）から付ける。採択論文はすべて Spotlight と Poster で
    # 発表し、選ばれた論文だけが Oral（2024 年 27 本、2025 年 19 本、2026 年 24 本）。
    "uai2024": {
        "name": "UAI 2024", "pdf_from": "pmlr",
        "abstracts_page": "https://auai.org/uai2024/accepted_papers", "abstracts_regex": r"<h4>\s*((?:(?!</h4>).)*?)\s*</h4>(?:(?!<h4>).)*?<div id=\"paper-\d+\" class=\"collapse\">\s*<p[^>]*>\s*<p>((?:(?!</p>).)*)</p>", "index": "https://proceedings.mlr.press/v244/", "min_pages": 4,
        "marks": [
            {"url": "https://auai.org/uai2024/schedule", "decision": "oral",
             "block": r"<b>Oral Session \d+:.*?</table>", "regex": r'<a href="accepted_papers#\d+"[^>]*>([^<]+)</a>'},
            {"url": "https://auai.org/uai2024/best_papers", "decision": "award",
             "titles": [("Outstanding Paper Award", "Approximate Bayesian Computation with Path Signatures"),
                        ("Outstanding Student Paper Award", "Learning Accurate and Interpretable Decision Trees")]},
        ],
        "top": ["award", "oral"], "verified": "2026-12-02",
    },
    "uai2025": {
        "name": "UAI 2025", "pdf_from": "pmlr",
        "abstracts_page": "https://auai.org/uai2025/accepted_papers", "abstracts_regex": r"<h4>\s*((?:(?!</h4>).)*?)\s*</h4>(?:(?!<h4>).)*?<div id=\"paper-\d+\" class=\"collapse\">\s*<p[^>]*>\s*<p>((?:(?!</p>).)*)</p>", "index": "https://proceedings.mlr.press/v286/", "min_pages": 4,
        "marks": [
            {"url": "https://auai.org/uai2025/schedule", "decision": "oral",
             "regex": r'<a[^>]*href="https://openreview\.net/forum\?id=[^"]+"[^>]*>([^<]+?)\s*\(\d+\)\s*</a>'},
            {"url": "https://auai.org/uai2025/best_papers", "decision": "award",
             "titles": [("Best Paper Award", "Probabilistic Explanations for Regression Models"),
                        ("Best Student Paper Award", "Proximal Interacting Particle Langevin Algorithms"),
                        ("Best Student Paper Runner-up Award", "A Probabilistic Neuro-symbolic Layer for Algebraic Constraint Satisfaction")]},
        ],
        "top": ["award", "oral"], "verified": "2026-12-02",
    },
    "uai2026": {
        "name": "UAI 2026", "pdf_from": "pmlr",
        "abstracts_page": "https://auai.org/uai2026/accepted_papers", "abstracts_regex": r"<h4>\s*((?:(?!</h4>).)*?)\s*</h4>(?:(?!<h4>).)*?<div id=\"paper-\d+\" class=\"collapse\">\s*<p[^>]*>\s*<p>((?:(?!</p>).)*)</p>", "index": "https://proceedings.mlr.press/v337/", "min_pages": 4,
        "marks": [
            {"url": "https://auai.org/uai2026/schedule", "decision": "oral",
             "regex": r'<a[^>]*href="https://openreview\.net/forum\?id=[^"]+"[^>]*>([^<]+?)\s*\(\d+\)\s*</a>'},
            {"url": "https://auai.org/uai2026/schedule (the '* Best Paper Award … *' marks)", "decision": "award",
             "titles": [("Best Paper Award", "Fundamental Limits and Optimal Methods for Sharp Analytical Causal Bounds in Instrumental Variable Models"),
                        ("Best Paper Award - Runner-up", "Nonlinear Axiomatic Attribution for Cooperative Games"),
                        ("Best Paper Award - Honorable Mention", "Gaussian Process Limit Reveals Structural Benefits of Graph Transformers")]},
        ],
        "top": ["award", "oral"], "verified": "2026-12-02",
    },
    # NeurIPS：miniconf JSON の sourceurl で track（Conference / Datasets_and_Benchmarks_Track /
    # Position_Paper_Track）が分かる。PDF は proceedings.neurips.cc（OpenReview はスクリプトを 403 で拒む）。
    # 2026 は proceedings が会議の後に出るので、出たら同じ形で足す。
    "neurips2025": {
        "name": "NeurIPS 2025",
        "miniconf": "https://neurips.cc/static/virtual/data/neurips-2025-orals-posters.json",
        "index": "https://proceedings.neurips.cc/paper_files/paper/2025/vol38-main-conference",
        "pdf_from": "neurips",
        "decision_map": {"accept (oral)": "oral", "accept (spotlight)": "spotlight",
                         "accept (poster)": "poster", "accept": "poster"},
        "top": ["oral", "spotlight"],
        "verified": "2026-12-01",
    },
    # CVPR：PDF は CVF Open Access。Oral / Highlight の記録が年で違う。
    #   2025：miniconf JSON の decision は空。Oral は発表枠（oral_event）、Highlight は Accepted Papers の
    #         ページのアイコン（<img title="Highlight">）で付ける。要旨は JSON にある。
    #   2026：miniconf JSON は一部の論文（200 件）しか含まないので、名簿は Open Access の一覧ページにする。
    #         Oral は Oral セッションのページ、Highlight は awards_detail のページで付ける。要旨は無い。
    "cvpr2025": {
        "name": "CVPR 2025",
        "miniconf": "https://cvpr.thecvf.com/static/virtual/data/cvpr-2025-orals-posters.json",
        "index": "https://openaccess.thecvf.com/CVPR2025?day=all",
        "pdf_from": "cvf",
        "decision_map": {"": "poster"},
        "oral_event": True,
        "marks": [{"url": "https://cvpr.thecvf.com/Conferences/2025/AcceptedPapers",
                   # タイトルの <strong> とアイコンの間に Project Page のリンクが入る行がある
                   "regex": r'<strong>((?:(?!</strong>).)*?)</strong>(?:(?!<strong>).){0,400}?<img title="Highlight"',
                   "decision": "highlight"}],
        "top": ["oral", "highlight"],
        "verified": "2026-12-01",
    },
    "cvpr2026": {
        "name": "CVPR 2026",
        "index": "https://openaccess.thecvf.com/CVPR2026?day=all",
        "pdf_from": "cvf",
        "marks": [{"url": "https://cvpr.thecvf.com/virtual/2026/awards_detail",
                   "regex": r'<div>([^<]+)</div>\s*</td>\s*<td>\s*<div class="displaycards[^"]*"[^>]*>\s*<div[^>]*>\s*'
                            r'<a href="/virtual/2026/poster/\d+"[^>]*>(.*?)</a>',
                   "decision": "highlight", "label": "Highlight"},
                  {"url": "https://cvpr.thecvf.com/virtual/2026/events/oral",
                   "regex": r'<a href="/virtual/2026/oral/\d+">(.*?)</a>', "decision": "oral"}],
        "top": ["oral", "highlight"],
        "verified": "2026-12-01",
    },
    # ICLR：proceedings.iclr.cc は proceedings.neurips.cc と同じ形なので "neurips" の取り方を使う。
    # miniconf JSON には TMLR・Blog Posts の発表も入っているので、list では --track Conference で絞る。
    # 2026 は Spotlight の区分が無い（Oral と Poster だけ）。要旨は別の abstracts JSON にある。
    "iclr2025": {
        "name": "ICLR 2025",
        "miniconf": "https://iclr.cc/static/virtual/data/iclr-2025-orals-posters.json",
        "index": "https://proceedings.iclr.cc/paper_files/paper/2025",
        "pdf_from": "neurips",
        "decision_map": {"accept (oral)": "oral", "accept (spotlight)": "spotlight",
                         "accept (poster)": "poster"},
        "top": ["oral", "spotlight"],
        "verified": "2026-12-01",
    },
    "iclr2026": {
        "name": "ICLR 2026",
        "miniconf": "https://iclr.cc/static/virtual/data/iclr-2026-orals-posters.json",
        "index": "https://proceedings.iclr.cc/paper_files/paper/2026",
        "pdf_from": "neurips",
        "decision_map": {"accept (oral)": "oral", "accept (poster)": "poster"},
        "abstracts": "https://iclr.cc/static/virtual/data/iclr-2026-abstracts.json",
        "top": ["oral"],
        "verified": "2026-12-01",
    },
    # ECCV：偶数年だけ開催。miniconf JSON の decision は空（2024）か "Accept Poster"（2026）で、
    # Oral / Spotlight は発表枠（eventtype）で決まる。PDF は JSON の paper_pdf_url
    # （2024 は ecva.net の公式の公開版、2026 はバーチャルサイトのメディアサーバー）。
    "eccv2024": {
        "name": "ECCV 2024",
        "miniconf": "https://eccv.ecva.net/static/virtual/data/eccv-2024-orals-posters.json",
        "pdf_from": "miniconf",
        "decision_map": {"": "poster"},
        "oral_event": True,
        "top": ["oral"],
        "verified": "2026-12-01",
    },
    "eccv2026": {
        "name": "ECCV 2026",
        "miniconf": "https://eccv.ecva.net/static/virtual/data/eccv-2026-orals-posters.json",
        "abstracts": "https://eccv.ecva.net/static/virtual/data/eccv-2026-abstracts.json",
        "pdf_from": "miniconf",
        "decision_map": {"accept poster": "poster", "": "poster"},
        "oral_event": True,
        "spotlight_event": True,
        "top": ["oral", "spotlight"],
        "verified": "2026-12-01",
    },
}


def fetch_bytes(url: str, retries: int = 3, timeout: int = 120) -> bytes:
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 * (i + 1))
    raise RuntimeError(f"取得できませんでした: {url} ({last})")


def norm_title(s: str) -> str:
    # LaTeX の命令（\mu、\mathcal）は落とす：片方が "$\mu$P"、もう片方が "$μ$P" と書く（AISTATS 2026 の PMLR）
    s = re.sub(r"\\[A-Za-z]+", "", html.unescape(s))
    s = unicodedata.normalize("NFKD", s).lower()
    return re.sub(r"[^a-z0-9]", "", s)


def load_venue(venue: dict) -> list[dict]:
    """学会の採択論文の一覧（タイトル・区分・要旨・PDF）を返す。"""
    if venue.get("anthology_xml"):
        rows = load_anthology(venue)
    elif venue.get("pdf_from") == "ijcai":
        rows = load_ijcai(venue)
    elif venue.get("pdf_from") == "arxiv":
        if venue.get("schedule_pdfs"):
            rows = load_schedule(venue)
        elif venue.get("roster_pages"):
            rows = load_roster(venue)
        else:
            rows = []
    elif venue.get("miniconf"):
        rows = load_miniconf(venue)
    elif venue.get("pdf_from") == "pmlr":
        rows = load_pmlr_volume(venue)
    else:
        rows = load_openaccess(venue)
    rows = apply_marks(rows, venue) if venue.get("marks") else rows
    if venue.get("abstracts_page"):
        # 名簿（PMLR の巻）に要旨が無い会議（UAI）は、公式の Accepted Papers のページの (タイトル, 要旨) で補う
        page = fetch_bytes(venue["abstracts_page"]).decode("utf-8", "ignore")
        by_key = {norm_title(r["title"]): r for r in rows}
        n_abs = 0
        for t, ab in re.findall(venue["abstracts_regex"], page, re.S):
            r = by_key.get(norm_title(re.sub(r"<.*?>", "", t)))
            if r is not None and not r.get("abstract"):
                r["abstract"] = html.unescape(re.sub(r"<.*?>|\s+", " ", ab)).strip()
                n_abs += 1
        print(f"  {venue['name']}: 要旨を {n_abs} 本に付けた（{venue['abstracts_page']}）", file=sys.stderr)
    for r in rows:  # COLT：proceedings を辞退した受賞論文（要旨だけ）は本文の標本に入れず、arXiv の版を別に探す
        if r["decision"] == "award" and r.get("pages") is not None and r["pages"] < venue.get("min_pages", 0):
            r["decision"] = "award_abstract_only"
    return rows


def load_pmlr_volume(venue: dict) -> list[dict]:
    """COLT：PMLR の巻のページ（proceedings.mlr.press/v<番号>/）を名簿にする。区分は poster とし、受賞は marks で付ける。
    各論文のページ範囲（"PMLR 336:75-105"）からページ数を取り、min_pages 未満（proceedings を辞退した論文の 1–3 ページの
    要旨）と "Open Problem" の論文は、"short" / "open_problem" の区分にして本文の標本から外す。要旨はこのページに無い。"""
    t = fetch_bytes(venue["index"]).decode("utf-8", "ignore")
    out, n_short, n_op = [], 0, 0
    for blk in re.findall(r'<div class="paper">(.*?)(?=<div class="paper">|$)', t, re.S):
        m = re.search(r'<p class="title">(.*?)</p>', blk, re.S)
        if not m:
            continue
        title = html.unescape(re.sub(r"<.*?>|\s+", " ", m.group(1))).strip()
        pdf = re.search(r'href="([^"]+\.pdf)"', blk)
        absu = re.search(r'href="([^"]+\.html)"', blk)
        pr = re.search(r"PMLR \d+:(\d+)-(\d+)", blk)
        pages = int(pr.group(2)) - int(pr.group(1)) + 1 if pr else None
        dec, track = "poster", "Main"
        if re.search(r"(?i)\bpreface\b|^Conference on Learning Theory \d{4}", title):
            dec, track = "front", "Front matter"
        elif re.match(r"(?i)(invited )?open problem", title):
            dec, track = "open_problem", "Open Problem"
            n_op += 1
        elif pages is not None and pages < venue.get("min_pages", 0):
            dec, track = "short", "Extended abstract"
            n_short += 1
        out.append({"title": title, "decision": dec, "abstract": "", "session": "", "track": track,
                    "pages": pages, "pdf": pdf.group(1) if pdf else "", "paper_url": absu.group(1) if absu else "",
                    "venue": venue["name"]})
    print(f"  {venue['name']}: {len(out)} 本（Open Problem {n_op}、{venue.get('min_pages', 0)} ページ未満 {n_short}）", file=sys.stderr)
    return out


def load_openaccess(venue: dict) -> list[dict]:
    """miniconf JSON が使えない年（CVPR 2026 は JSON が一部の論文しか含まない）は、CVF Open Access の
    一覧ページを全採択論文の名簿にする。区分は poster とし、Oral / Highlight は marks で付ける。要旨は無い。"""
    idx = fetch_bytes(venue["index"]).decode("utf-8", "ignore")
    titles = re.findall(r'<dt class="ptitle"><br><a href="[^"]+">(.*?)</a></dt>', idx, re.S)
    return [{"title": html.unescape(re.sub(r"<.*?>", "", t)).strip(), "decision": "poster", "abstract": "",
             "session": "", "track": "", "paper_url": "", "venue": venue["name"]} for t in titles]


def load_ijcai(venue: dict) -> list[dict]:
    """IJCAI の proceedings のページ（ijcai.org/proceedings/<year>/）から。論文は
    <div class="paper_wrapper paper-row"> に並び、トラックは section_title、分野は subsection_title に出る。
    venue["tracks"] に入っているトラックだけを残す（Main Track。2026 年は Search と Uncertainty in AI の
    分野が section_title として出るので、tracks に足す）。区分は poster とし、受賞は marks で付ける。
    要旨はこのページに無い（論文ごとのページにある）ので空にし、stats は本文の Abstract の節で数える。"""
    page = fetch_bytes(venue["index"]).decode("utf-8", "ignore")
    base = re.match(r"https?://[^/]+", venue["index"]).group(0)

    def clean(s):
        return html.unescape(re.sub(r"<.*?>|\s+", " ", s)).strip()

    heads = [(m.start(), "section", clean(m.group(1)))
             for m in re.finditer(r'<div class="section_title"[^>]*>(.*?)</div>', page, re.S)]
    heads += [(m.start(), "subsection", clean(m.group(1)))
              for m in re.finditer(r'<div class="subsection_title"[^>]*>(.*?)</div>', page, re.S)]
    heads.sort()
    out = []
    for m in re.finditer(r'<div class="paper_wrapper paper-row"', page):
        block = page[m.start():m.start() + 6000]
        t = re.search(r'<a class="title" href="([^"]+)">(.*?)</a>', block, re.S)
        pdf = re.search(r'href="([^"]+\.pdf)"', block)
        if not t or not pdf:
            continue
        sec = sub = ""
        for pos, kind, name in heads:
            if pos > m.start():
                break
            if kind == "section":
                sec, sub = name, ""
            else:
                sub = name
        if sec not in venue.get("tracks", ["Main Track"]):
            continue
        url = lambda h: h if h.startswith("http") else base + h  # noqa: E731
        out.append({"title": clean(t.group(2)), "decision": "poster", "abstract": "", "session": sub or sec,
                    "track": sec, "paper_url": url(t.group(1)), "pdf": url(pdf.group(1)),
                    "html": url(t.group(1)), "venue": venue["name"]})
    return out


def load_roster(venue: dict) -> list[dict]:
    """KDD・PAKDD：公式サイトの採択論文の一覧ページから名簿を作る。
    roster_pages は [{"url", "regex", "track", "start"?, "end"?}]。regex のグループ 1 がタイトル。
    start / end があれば、その間（1 ページに並ぶトラックの 1 つ）だけを使う。区分は poster とし、受賞は marks で付ける。"""
    out = []
    for rp in venue["roster_pages"]:
        page = fetch_bytes(rp["url"]).decode("utf-8", "ignore")
        if rp.get("start"):  # 1 ページに複数のトラックがあるとき（PAKDD）：start から次の end までだけを使う
            i = page.find(rp["start"])
            if i < 0:
                print(f"  {venue['name']}: {rp['start']!r} がページに無い", file=sys.stderr)
                continue
            j = page.find(rp["end"], i + len(rp["start"])) if rp.get("end") else -1
            page = page[i:j] if j > 0 else page[i:]
        titles = [html.unescape(re.sub(r"<.*?>|\s+", " ", t)).strip() for t in re.findall(rp["regex"], page, re.S)]
        for t in titles:
            out.append({"title": t, "decision": "poster", "abstract": "", "session": rp.get("track", ""),
                        "track": rp.get("track", ""), "paper_url": "", "venue": venue["name"]})
        print(f"  {venue['name']}: {rp.get('track', '')} {len(titles)} 本（{rp['url']}）", file=sys.stderr)
    return out


def load_schedule(venue: dict) -> list[dict]:
    """AAAI：公式の Oral の発表スケジュール（PDF の表：日時・セッション・Paper ID・タイトル・著者）から名簿を作る。
    mode "table"（2025）：PyMuPDF の find_tables で行を取り、セッションは結合セルなので前の行から引き継ぐ。
    mode "words"（2026）：表の罫線が無いので、1 ページ目の見出し（Session / Paper / Paper Title / Authors）の
    x で列を決め、Paper ID の y を行の上端としてタイトルの語を集める。セッションは一番近いブロック。
    タイトルがセルの高さで切れている年がある（2025）。arxiv サブコマンドが先頭一致で照合する。"""
    import fitz  # PyMuPDF

    out = []
    for sc in venue["schedule_pdfs"]:
        doc = fitz.open(stream=fetch_bytes(sc["url"]), filetype="pdf")
        rows = []
        if sc.get("mode") == "table":
            sess = ""
            for page in doc:
                for tb in page.find_tables().tables:
                    for r in tb.extract():
                        if not r or len(r) < 5:
                            continue
                        if r[1] and r[1].strip() and r[1].strip() != "Session Name":
                            sess = " ".join(r[1].split())
                        if r[2] and r[2].strip().isdigit():
                            rows.append((r[2].strip(), " ".join((r[3] or "").split()), sess))
        else:
            head = [w for w in doc[0].get_text("words") if w[1] < 50]
            paper_x = sorted(w[0] for w in head if w[4] == "Paper")
            id_x, title_x = paper_x[0], paper_x[1]
            sess_x = next(w[0] for w in head if w[4] == "Session")
            auth_x = next(w[0] for w in head if w[4] == "Authors")
            for page in doc:
                ws = page.get_text("words")
                top = 50 if page.number == 0 else 0
                ids = sorted((w for w in ws if id_x - 3 <= w[0] < title_x - 3 and w[4].isdigit() and w[1] > top),
                             key=lambda w: w[1])
                titles = [w for w in ws if title_x - 3 <= w[0] < auth_x - 3 and w[1] > top]
                blocks = [b for b in page.get_text("blocks") if sess_x - 3 <= b[0] < id_x - 3]
                ys = [w[1] for w in ids]
                for i, w in enumerate(ids):
                    lo, hi = ys[i] - 2, (ys[i + 1] - 2 if i + 1 < len(ys) else 1e9)
                    tw = sorted((t for t in titles if lo <= t[1] < hi), key=lambda t: (round(t[1]), t[0]))
                    cy = (w[1] + w[3]) / 2
                    best = min(blocks, default=None, key=lambda b: 0 if b[1] <= cy <= b[3]
                               else min(abs(b[1] - cy), abs(b[3] - cy)))
                    s = " ".join(best[4].split()) if best else ""
                    s = re.sub(r"\s*(Garnet|Peridot|Topaz|Room|Hall|Summit|Ballroom|Level|Simpor|Orchid)\b.*$", "", s)
                    rows.append((w[4], " ".join(t[4] for t in tw), s))
        doc.close()
        for pid, title, sess in rows:
            title = re.sub(r"(\w)- (\w)", r"\1-\2", title).strip()
            out.append({"title": title, "decision": sc["decision"], "abstract": "", "session": sess,
                        "track": "Main Track", "paper_url": "", "schedule_id": pid, "venue": venue["name"]})
        print(f"  {venue['name']}: {sc['decision']} {len(rows)} 本（{sc['url']}）", file=sys.stderr)
    return out


def apply_marks(rows: list[dict], venue: dict) -> list[dict]:
    """公式ページから Oral / Highlight などのタイトルを拾い、タイトルの照合で区分を付ける（CVPR）。
    marks は [{"url", "regex", "decision", "label"?}]。regex のグループが 2 つなら (ラベル, タイトル) で、
    label に一致する行だけを使う。後に書いた mark ほど優先する（Highlight の後に Oral を書く）。"""
    by_key = {norm_title(r["title"]): r for r in rows}

    def find(title: str):
        k = norm_title(re.sub(r"<.*?>", "", title))
        if k in by_key:
            return by_key[k]
        # LaTeX の残り（\texttt{…}）などで末尾が食い違うときは、先頭 40 字が一意に合えば同じ論文とみなす
        cand = [r for kk, r in by_key.items() if len(k) >= 40 and kk.startswith(k[:40])]
        if not cand:  # 名簿のタイトルがセルの高さで切れている（AAAI 2025 のスケジュール）
            cand = [r for kk, r in by_key.items() if len(kk) >= 30 and k.startswith(kk)]
        return cand[0] if len(cand) == 1 else None

    for mk in venue["marks"]:
        hit, missed = 0, []
        if "titles" in mk:
            # 受賞の記録が XML にもページの決まった形にも無いとき（NAACL）は、公式の発表から書き写した
            # (賞の名前, タイトル) の一覧を使う。出典は mk["url"] に書く。
            pairs = mk["titles"]
        else:
            page = fetch_bytes(mk["url"]).decode("utf-8", "ignore")
            if mk.get("block"):  # ページの一部（UAI 2024：Oral の発表枠の表）だけから拾う。Spotlight の枠も同じ形のリンクを持つ
                page = "\n".join(re.findall(mk["block"], page, re.S))
            pairs = []
            for m in re.findall(mk["regex"], page, re.S):
                label, title = (m if isinstance(m, tuple) else (None, m))
                if mk.get("label") and (label or "").strip() != mk["label"]:
                    continue
                pairs.append((label, title))
        for label, title in pairs:
            r = find(title)
            if r is None and mk.get("add_missing"):
                # 名簿（AAAI の Oral の一覧）に無い受賞論文（特別トラック、Oral でない年）は行を足す
                r = {"title": title, "decision": mk["decision"], "abstract": "", "session": label or "",
                     "track": "", "paper_url": "", "venue": venue["name"]}
                rows.append(r)
                by_key[norm_title(title)] = r
            if r is None:
                missed.append(title)
                continue
            if "titles" in mk and len(norm_title(r["title"])) < len(norm_title(title)):
                r["title"] = title  # 切れたタイトルを公式の全文に直す
            r["decision"] = mk["decision"]
            if "titles" in mk and label:
                r["session"] = label
            hit += 1
        print(f"  {venue['name']}: {mk['decision']} を {hit} 本に付けた（{mk['url']}）", file=sys.stderr)
        if "titles" in mk and missed:
            print(f"  照合できなかったタイトル {len(missed)} 本: {missed[:3]}", file=sys.stderr)
    return rows


def load_anthology(venue: dict) -> list[dict]:
    """ACL Anthology の XML から。受賞（<award>）のある論文の区分を "award"、それ以外を "poster" とする。"""
    import xml.etree.ElementTree as ET

    root = ET.fromstring(fetch_bytes(venue["anthology_xml"]))
    out = []
    for vol in root.findall("volume"):
        if vol.get("id") not in venue.get("volumes", ["long"]):
            continue
        for p in vol.findall("paper"):
            title = re.sub(r"\s+", " ", "".join(p.find("title").itertext())).strip()
            # 賞の名前は name 属性にある（ACL・EMNLP）。EACL の XML は name が無く、2026 年は本文に選考理由が入っている
            # ので、名前が無ければ "Award" とし、賞の名前は marks の titles で付ける
            awards = [x.get("name") or "Award" for x in p.findall("award")]
            ab = p.find("abstract")
            anth = f"{venue['anthology_prefix']}-{vol.get('id')}.{p.get('id')}"
            out.append({
                "title": title,
                "decision": "award" if awards else "poster",
                "abstract": re.sub(r"\s+", " ", "".join(ab.itertext())).strip() if ab is not None else "",
                "session": " / ".join(awards),
                "paper_url": f"https://aclanthology.org/{anth}/",
                "pdf": f"https://aclanthology.org/{anth}.pdf",
                "html": f"https://aclanthology.org/{anth}/",
                "venue": venue["name"],
            })
    return out


def load_miniconf(venue: dict) -> list[dict]:
    data = json.loads(fetch_bytes(venue["miniconf"]).decode("utf-8"))
    items = data["results"] if isinstance(data, dict) else data
    dmap = venue.get("decision_map", {})
    # 要旨が orals-posters JSON に無い年は、別の abstracts JSON（{id: 要旨}）から補う
    abs_by_id = json.loads(fetch_bytes(venue["abstracts"]).decode("utf-8")) if venue.get("abstracts") else {}
    oral_sessions, spot_sessions = {}, {}  # Oral / Spotlight の発表セッション名（層別の抽出に使う）
    for it in items:
        if it.get("eventtype") == "Oral":
            oral_sessions.setdefault(norm_title(it.get("name", "")), it.get("session") or "")
        elif it.get("eventtype") == "Spotlight":
            spot_sessions.setdefault(norm_title(it.get("name", "")), it.get("session") or "")
    out, seen = [], {}
    for it in items:
        raw = (it.get("decision") or "").strip().lower()
        dec = dmap.get(raw, raw)
        key = norm_title(it.get("name", ""))
        # track は OpenReview の group（sourceurl の末尾。例 Conference、Datasets_and_Benchmarks_Track）
        # （2 会場の年は Oral の枠に "-cdmx" のような会場の接尾辞が付くので落とす）
        track = re.sub(r".*[/=]", "", it.get("sourceurl") or "") if "openreview" in (it.get("sourceurl") or "") else ""
        track = re.sub(r"-[a-z]+$", "", track)
        abstract = (it.get("abstract") or abs_by_id.get(str(it.get("id")), "") or "").strip()
        if not key:
            continue
        if key in seen:  # 同じ論文の発表枠が複数ある（Poster と Oral など）：欠けている欄だけ補う
            row = seen[key]
            if track and not row["track"]:
                row["track"] = track
            if abstract and not row["abstract"]:
                row["abstract"] = abstract
            if it.get("paper_pdf_url") and not row["pdf_url"]:
                row["pdf_url"] = it["paper_pdf_url"]
            continue
        if venue.get("oral_event") and key in oral_sessions:
            dec = "oral"
        elif venue.get("spotlight_event") and key in spot_sessions:
            dec = "spotlight"  # ECCV 2026 のように decision が poster のまま Spotlight の発表枠で決まる年
        row = {
            "title": html.unescape(it.get("name", "")).strip(),
            "decision": dec,
            "abstract": abstract,
            "session": oral_sessions.get(key) or spot_sessions.get(key) or it.get("session"),
            "track": track,
            "paper_url": it.get("paper_url") or "",
            "pdf_url": it.get("paper_pdf_url") or "",  # miniconf の PDF（pdf_from: "miniconf" の学会で使う）
            "venue": venue["name"],
        }
        seen[key] = row
        out.append(row)
    return out


def neurips_index(url: str) -> dict:
    """proceedings.neurips.cc の巻のページから {正規化タイトル: (PDF の URL, 要旨ページの URL)} を作る。"""
    t = fetch_bytes(url).decode("utf-8", "ignore")
    base = re.match(r"https?://[^/]+", url).group(0)
    table = {}
    for path, h, track, title in re.findall(
            r'href="(/paper_files/paper/\d{4})/hash/([0-9a-f]+)-Abstract-([A-Za-z_]+)\.html">(.*?)</a>', t, re.S):
        table[norm_title(re.sub(r"<.*?>", "", title))] = (f"{base}{path}/file/{h}-Paper-{track}.pdf",
                                                          f"{base}{path}/hash/{h}-Abstract-{track}.html")
    return table


def pmlr_index(url: str) -> dict:
    """PMLR の巻のページから {正規化タイトル: PDF の URL} を作る。"""
    t = fetch_bytes(url).decode("utf-8", "ignore")
    table = {}
    for blk in re.findall(r'<div class="paper">(.*?)(?=<div class="paper">|$)', t, re.S):
        m = re.search(r'<p class="title">(.*?)</p>', blk, re.S)
        p = re.search(r'href="([^"]+\.pdf)"', blk)
        if m and p:
            table[norm_title(re.sub(r"<.*?>", "", m.group(1)))] = p.group(1)
    return table


# ---------------------------------------------------------------------------
# list
# ---------------------------------------------------------------------------
def cmd_list(a):
    v = VENUES[a.venue]
    rows = load_venue(v)
    decisions = set(a.decisions.split(",")) if a.decisions else set(v["top"])
    if v["pdf_from"] == "cvf":
        idx = fetch_bytes(v["index"]).decode("utf-8", "ignore")
        ents = re.findall(r'<dt class="ptitle"><br><a href="([^"]+)">(.*?)</a></dt>', idx, re.S)
        base = re.match(r"https?://[^/]+", v["index"]).group(0)
        table = {norm_title(t): base + h for h, t in ents}
        for r in rows:
            h = table.get(norm_title(r["title"]))
            r["html"] = h or ""
            r["pdf"] = h.replace("/html/", "/papers/").replace(".html", ".pdf") if h else ""
    elif v["pdf_from"] == "pmlr":
        table = pmlr_index(v["index"])
        for r in rows:
            p = table.get(norm_title(r["title"]), "")
            r["pdf"] = p
            r["html"] = p.replace("raw.githubusercontent.com/mlresearch/", "proceedings.mlr.press/") \
                         .replace("/main/assets/", "/").rsplit("/", 1)[0] + ".html" if p else ""
    elif v["pdf_from"] == "neurips":
        table = neurips_index(v["index"])
        for r in rows:
            r["pdf"], r["html"] = table.get(norm_title(r["title"]), ("", ""))
    elif v["pdf_from"] == "miniconf":  # バーチャルサイトの JSON の paper_pdf_url をそのまま使う（ECCV）
        for r in rows:
            r["pdf"] = r.get("pdf_url", "")
            r["html"] = r.get("paper_url") or r["pdf"]
    sel = [r for r in rows if r["decision"] in decisions]
    if a.track:  # 例：--track Conference（NeurIPS の main track だけ）
        sel = [r for r in sel if r.get("track") in a.track.split(",")]
    for r in sel:
        if v.get("font_heads"):
            r["font_heads"] = True
    if v["pdf_from"] == "arxiv":
        # PDF は arxiv サブコマンドで、選んだ論文だけ探す（全件を引くと arXiv に負担がかかる）
        missing = []
    else:
        missing = [r["title"] for r in sel if not r.get("pdf")]
        sel = [r for r in sel if r.get("pdf")]
    Path(a.o).parent.mkdir(parents=True, exist_ok=True)
    json.dump({"venue": v["name"], "decisions": sorted(decisions), "papers": sel},
              open(a.o, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    c = collections.Counter(r["decision"] for r in sel)
    print(f"{v['name']}: {dict(c)}（PDF が見つからない {len(missing)} 件）→ {a.o}")
    for t in missing:
        print("  見つからない:", t)


# ---------------------------------------------------------------------------
# PDF → テキスト
# ---------------------------------------------------------------------------
LIG = {"\ufb01": "fi", "\ufb02": "fl", "\ufb00": "ff", "\ufb03": "ffi", "\ufb04": "ffl",
       "\u2019": "'", "\u2018": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-", "\u2014": " - ",
       "\u00a0": " ", "\u2212": "-"}

HEAD_RE = re.compile(r"^(?:(\d{1,2}(?:\.\d{1,2}){0,2})\.?\s+)([A-Z][^\n]{1,90})$")
UNNUM_HEADS = {"abstract", "references", "bibliography", "acknowledgments", "acknowledgements", "acknowledgment",
               "acknowledgement", "appendix", "supplementary material", "impact statement",
               "broader impact", "broader impact statement", "ethics statement", "ethical considerations",
               "ethical statement", "ethics", "software and data",
               "limitations",
               # ICLR の番号なしの節（Reproducibility Statement、2026 の LLM 利用の開示など）
               "reproducibility statement", "reproducibility", "ethics and reproducibility statement",
               "the use of large language models (llms)", "the use of large language models",
               "use of large language models (llms)", "use of large language models", "llm usage",
               "llm usage statement", "llm usage disclosure", "usage of large language models",
               "author contributions"}


def clean(s: str) -> str:
    for k, v in LIG.items():
        s = s.replace(k, v)
    s = re.sub(r"(\w)-\n(\w)", r"\1\2", s)  # 行末ハイフンの結合
    s = re.sub(r"[ \t]*\n[ \t]*", "\n", s)
    return s


def looks_like_prose(t: str) -> bool:
    words = re.findall(r"[A-Za-z]{2,}", t)
    if len(words) < 6:
        return False
    toks = t.split()
    num = sum(bool(re.fullmatch(r"[\d.,%±()\-+×x/]+", w)) for w in toks)
    return num / max(len(toks), 1) < 0.3


BOILER = re.compile(
    r"Open Access version, provided by the Computer Vision Foundation|identical to the accepted version|"
    r"^\W?\d?\s*(Equal contribution|Corresponding author|Project lead|Work done (during|while))|"
    r"@[a-z0-9\-]+\.[a-z]{2,}|^(https?://|www\.)\S+$|"
    r"^(Published as a conference paper at|Under review as a conference paper at) ICLR \d{4}$|"
    # AAAI の 1 ページ目の著作権表示と、arXiv の版の左余白の識別子
    r"Association for the Advancement of Artificial\s+Intelligence \(www\.aaai\.org\)|^arXiv:\d{4}\.\d{4,5}|"
    # LNCS（PAKDD・ECCV）の要旨の後のキーワードの行
    r"^(Keywords|Key words)\s*[:.]", re.I)


ACM_BOILER = re.compile(
    # ACM の sigconf（KDD）の 1 ページ目の CCS Concepts・ACM Reference Format・ライセンス・著作権の表示と、各ページの柱
    r"^•\s*[A-Z][\w ,&-]+\s*→|^ACM Reference Format|This work is licensed under a Creative Commons|"
    r"Permission to make digital or hard copies|Copyright held by the owner|ACM ISBN|doi\.org/10\.1145|doi\.org/XXXXXXX|"
    r"Proceedings of the \d+(st|nd|rd|th) ACM SIGKDD|KDD\s*['’`]\s*\d\d,?\s+(August|Aug\.?|Toronto|Jeju|San Jose|Barcelona)|"
    r"contributed equally|[Ii]nternship at|^[∗*†‡]?\s*Corresponding author")


def is_keyword_list(t: str) -> bool:
    """キーワードの並び（"Graph Mining, Graph Transformers, …"）。文の終わりが無く、短い項目をカンマかセミコロンで 3 つ以上並べる。"""
    if t.rstrip().endswith(".") or ". " in t or len(t.split()) > 30:
        return False
    parts = [x for x in re.split(r"[,;]", t) if x.strip()]
    return len(parts) >= 3 and sum(len(x.split()) for x in parts) / len(parts) <= 5


def is_boilerplate(t: str) -> bool:
    if BOILER.search(t):
        return True
    if ACM_BOILER.search(t) or is_keyword_list(t):
        return True
    if len(t.split()) < 30 and re.match(
            r"^[\d∗*†‡§]+\s?[A-Z].{0,80}(University|Universit|Institute|Lab|Laboratory|Inc\b|Research|College|School|Academy|Center|Centre|Company|Ltd|GmbH|Corporation)", t):
        return True  # 所属の脚注
    if re.match(r"^\([a-h]\)\s", t) and len(t.split()) < 40:
        return True  # 小図のキャプション
    return False


def pdf_to_struct(pdf_path: str, font_heads: bool = False, _banned: set | None = None) -> dict:
    """PDF を節と段落に分ける。font_heads=True なら、番号の無い見出し（AAAI の aaai.sty の既定）を、
    ブロック全体が太字で本文より大きい字の短い行として拾う（本文より 1.5pt 以上大きければ節、それ未満なら小節）。"""
    import fitz  # PyMuPDF

    doc = fitz.open(pdf_path)
    blocks_all = []
    size_chars = collections.Counter()
    # 2 ページ目以降の上端にある短い行のうち、ページ番号を除くと 2 ページ以上で同じものは柱とみなす
    # （LNCS の偶数ページの「番号 + 著者名の一覧」や "Authors Suppressed Due to Excessive Length"。PAKDD で必要になった）
    head_seen = collections.Counter()
    for pno, page in enumerate(doc):
        if pno == 0:
            continue
        for b in page.get_text("blocks"):
            t = re.sub(r"\s+", " ", clean(b[4])).strip()
            if b[6] == 0 and t and b[3] < 0.14 * page.rect.height and len(t.split()) <= 25:
                head_seen[re.sub(r"^\d{1,3}\s+|\s+\d{1,3}$", "", t)] += 1
    run_heads = {k for k, v in head_seen.items() if v >= 2 and len(k) >= 4}
    for pno, page in enumerate(doc):
        W = page.rect.width
        fonts = {}
        # ページ下の脚注（本文より 1pt 以上小さい字のブロック）。LNCS（PAKDD）では脚注の番号が行頭に付いて
        # "2 RECA incorporates ..." のように抽出され、番号つきの見出しと取り違えていた
        small_boxes = []
        _sz = collections.Counter()
        _dbl = [b for b in page.get_text("dict")["blocks"] if b.get("type") == 0]
        for b in _dbl:
            for ln in b["lines"]:
                for sp in ln["spans"]:
                    _sz[round(sp["size"])] += len(sp["text"])
        if _sz:
            _body = _sz.most_common(1)[0][0]
            for b in _dbl:
                _sizes = [sp["size"] for ln in b["lines"] for sp in ln["spans"] if sp["text"].strip()]
                if _sizes and max(_sizes) <= _body - 1.0 and b["bbox"][1] > 0.6 * page.rect.height:
                    small_boxes.append(b["bbox"])
        dict_bl = []
        if font_heads:
            # ブロックの文字と字の情報を同じ dict から作る（get_text("blocks") と dict ではブロックの番号がずれることがある）
            for b in page.get_text("dict")["blocks"]:
                if b.get("type") != 0:
                    continue
                spans = [s for ln in b["lines"] for s in ln["spans"] if s["text"].strip()]
                if not spans:
                    continue
                # 太字の判定：flags の bold か、フォント名（Times 系の太字は NimbusRomNo9L-Medi のように "Medi" になる）
                isb = lambda s: (s["flags"] & 16) or re.search(r"bold|medi|black|heavy|demi", s["font"].lower())  # noqa: E731
                bold = all(isb(s) for s in spans)
                # 行ごとの (文字, 最大の字の大きさ, 全部太字か)：見出しと段落が 1 つのブロックに入っているときに切り分ける
                lines_f = []
                for ln in b["lines"]:
                    ss = [s for s in ln["spans"] if s["text"].strip()]
                    if ss:
                        lines_f.append((clean("".join(s["text"] for s in ln["spans"])).strip(), max(s["size"] for s in ss),
                                        all(isb(s) for s in ss)))
                fonts[b["number"]] = (max(s["size"] for s in spans), bold, lines_f)
                dict_bl.append((*b["bbox"], "\n".join("".join(s["text"] for s in ln["spans"]) for ln in b["lines"]),
                                b["number"], 0))
                if not bold:
                    for s in spans:
                        size_chars[round(s["size"], 1)] += len(s["text"])
        bl = dict_bl if font_heads else [b for b in page.get_text("blocks") if b[6] == 0]
        # 最初の 4 ページの目次（COLT の長い論文："1 Introduction 3"、"2 Preliminaries 5"）。番号 + 題 + ページ番号の
        # 行が 5 行以上あるページを目次とみなし、その行のブロックを落とす（落とさないと目次の行が節の見出しになる）
        toc_re = re.compile(r"^(?:\d{1,2}|[A-Z])(?:\.\d{1,2}){0,2}\.?\s+\S.{0,150}?[\s.]\d{1,3}$")

        def toc_join(t):  # 目次の 1 項目は「番号」「題」「ページ」が別の行になり、点線の引き出しが付くことがある
            return re.sub(r"(\s*\.){3,}", " ", " ".join(ln.strip() for ln in str(t).splitlines() if ln.strip())).strip()

        is_toc_page = pno < 4 and sum(1 for b in bl if toc_re.match(toc_join(b[4]))) >= 5
        items = []
        for x0, y0, x1, y1, txt, bno, _ in bl:
            txt = clean(txt).strip()
            if not txt:
                continue
            if is_toc_page and (toc_re.match(toc_join(txt)) or re.fullmatch(r"(?i)(table of )?contents", toc_join(txt))):
                continue
            # 2 ページ目以降の柱（LNCS の ECCV など：奇数ページは「短いタイトル + ページ番号」、偶数ページは
            # 「ページ番号 + 著者名 et al.」）をページ上端の短い行として落とす
            #   節の見出し（"3 Method"）と取り違えないよう、番号が先なら著者の頭文字が続く形だけを柱とみなす
            one_line = re.sub(r"\s+", " ", txt)
            if pno > 0 and y1 < 0.14 * page.rect.height and re.sub(r"^\d{1,3}\s+|\s+\d{1,3}$", "", one_line) in run_heads:
                continue
            if (small_boxes and y0 > 0.6 * page.rect.height and re.match(r"(\d{1,2}|[*†‡§¶⋆])\s*\S", one_line)
                    and any(a <= (x0 + x1) / 2 <= c and b_ <= (y0 + y1) / 2 <= d for a, b_, c, d in small_boxes)):
                if not re.search(r"https?://|github|www\.", one_line):
                    continue  # 脚注は落とす。URL を含むもの（コードの公開先など）は番号を外して段落として残す
                txt = re.sub(r"^(\d{1,2}|[*†‡§¶⋆])\s*", "", txt)
            if (pno > 0 and y1 < 0.14 * page.rect.height and len(one_line.split()) <= 16
                    and (re.fullmatch(r"(?!\d{1,2}(\.\d)*\s).*\S\s+\d{1,3}", one_line)
                         or re.fullmatch(r"\d{1,3}\s+(?:[A-Z]\.\s?(?:-?[A-Z]\.\s?)*)[A-Z][\w\-']+.*", one_line)
                         or re.fullmatch(r"\d{1,3}\s+[A-Z][\w\-']+(?:\s+[A-Z][\w\-']+)?\s+et al\.?", one_line))):
                continue
            wide = (x1 - x0) > 0.6 * W
            col = 0 if wide else (0 if (x0 + x1) / 2 < W / 2 else 1)
            items.append((pno, col, y0, x0, txt, wide, x1, fonts.get(bno)))
        # 2 段組のページ（左右の段に本文の段落がある）：ページ上部の横長ブロック → 左段 → 右段 → ページ下部の横長ブロック。
        # 1 段組のページ（NeurIPS など）：上から順。段落は横長、見出しは幅が狭いので、2 段組の並べ方だと見出しが段落より先に来てしまう
        long_ = [t for t in items if not t[5] and len(t[4].split()) > 15]
        # IJCAI の 1 ページ目は右段が 1 つの長いブロックになるので、ブロックの数に加えて語数でも判定する。
        # 語数で数えるのは、ページの左半分か右半分に収まるブロックだけ（LNCS の中央寄せの 1 段組を 2 段組と誤認しない）
        words_l = sum(len(t[4].split()) for t in long_ if t[1] == 0 and t[6] <= 0.55 * W)
        words_r = sum(len(t[4].split()) for t in long_ if t[1] == 1 and t[3] >= 0.45 * W)
        two_col = ((sum(t[1] == 1 for t in long_) >= 2 and sum(t[1] == 0 for t in long_) >= 2)
                   or (words_l >= 100 and words_r >= 100))
        if two_col:
            items.sort(key=lambda t: (t[0], 0 if (t[5] and t[2] < 0.25 * page.rect.height) else 1 + t[1] if not t[5] else 3, t[2], t[3]))
        else:
            items.sort(key=lambda t: (t[0], t[2], t[3]))
        blocks_all.extend(items)
    doc.close()
    body_size = size_chars.most_common(1)[0][0] if size_chars else 10.0

    def font_heading(one: str, size: float, bold: bool) -> str:
        """番号の無い見出しの行なら "U"（節）か "U.1"（小節）を、そうでなければ "" を返す。"""
        if not font_heads or not bold or size < body_size + 0.5:
            return ""
        if (len(one.split()) > 12 or not re.match(r"[A-Z0-9]", one) or one.endswith((",", ";"))
                or re.search(r"[=<>≤≥∑@]|\d{3,}", one)):
            return ""
        return "U" if size >= body_size + 1.5 else "U.1"

    def font_heads_of(font) -> tuple[list, list]:
        """ブロックの先頭の見出しの行（続く同じ階層の行は 1 つの見出しにまとめる）と、残りの行を返す。"""
        if not font_heads or not font:
            return [], []
        lines_f, heads, i = font[2], [], 0
        while i < len(lines_f):
            lvl = font_heading(*lines_f[i])
            if not lvl:
                break
            text, j = lines_f[i][0], i + 1
            while (j < len(lines_f) and font_heading(*lines_f[j]) == lvl
                   and len((text + " " + lines_f[j][0]).split()) <= 12):
                text += " " + lines_f[j][0]
                j += 1
            text = re.sub(r"\s+", " ", text).strip().rstrip(".")
            m = re.match(r"^(\d{1,2}(?:\.\d{1,2}){0,2})\.?\s+([A-Z].*)$", text)
            if m:  # 番号つきの見出し（secnumdepth を変えた論文）は、その番号を使う
                lvl, text = m.group(1), m.group(2)
            heads.append((lvl, text))
            i = j
        return heads, [ln[0] for ln in lines_f[i:]]

    sections, captions = [], []
    cur = {"num": "", "title": "_front", "paras": []}
    last = (0,)

    def next_ok(num: str) -> bool:
        """節番号は前の見出しの「次」でなければならない（数式番号などの誤検出を防ぐ）。"""
        t = tuple(int(x) for x in num.split("."))
        if t[0] in (last[0] + 1, last[0] + 2) and all(x == 1 for x in t[1:]):
            return True
        if t[0] == last[0] and len(t) >= 2:
            lp = last + (0,) * (len(t) - len(last))
            return t[:-1] == lp[:len(t) - 1] and t[-1] == lp[len(t) - 1] + 1
        if len(t) == 2 and t[0] == last[0] and len(last) == 3:
            return t[1] == last[1] + 1
        return False

    def heading_of(line: str):
        """見出しなら (節番号, 見出し) を返す。"""
        line = line.strip()
        if not line or len(line.split()) > 12:
            return None
        if line.lower().rstrip(".") in UNNUM_HEADS:
            return ("", line.rstrip("."))
        m = HEAD_RE.match(line)
        if not m:
            return None
        num, title = m.group(1), m.group(2).strip()
        if _banned and (num, title) in _banned:
            return None
        if (re.search(r"\(\d+\)$|[=<>≤≥∑]", line) or not re.match(r"[A-Z][A-Za-z0-9(\-]", title)
                # 1 ページ目の所属の脚注（"1 Max Planck Institute for …"）
                or re.search(r"\b(Institute|University|Universit\w+|Laboratory|Inc\.|Corporation|GmbH|College|"
                             r"School of|Department of|Faculty of|Academy)\b", title)
                or re.search(r"\d{3,}", title) or line.endswith((",", ";"))
                or re.search(r",\s+we\b|\bwe\s+[a-z]+", title)
                or re.match(r"(We|Our|This|These|It|They|In this|To) [a-z]", title)  # 番号つきの箇条書きの項目
                # 行の途中で切れた箇条書きの項目（COLT："2. The adversary replies with an … satisfying"）。見出しは機能語で終わらない
                or re.search(r"\b(the|a|an|of|to|and|or|for|in|on|by|with|that|which|where|satisfying|such|is|are|be)$", title, re.I)
                # 段落の見出しつきの箇条書きの項目（AISTATS："2 Negative feedback. The user disengages or re-"、
                # "3 Empirical Validation (Section 5): We conduct …"、"2 Explaining the … for the mean."）
                or title.endswith("-") or re.search(r"[a-z]\.\s+[A-Z][a-z]+\s+\w", title)
                or re.search(r":\s+(We|Our|This|These|It|They|In this|To) [a-z]", title)
                or re.match(r"(However|Moreover|Furthermore|Thus|Hence|Therefore|Similarly|Finally|Instead|Indeed|"
                            r"For example|For instance|In particular|In contrast|Note that|Then|Now|Here),? ", title)
                or ("." not in num and title.endswith(".") and len(title.split()) >= 5)
                or not next_ok(num)):
            return None
        if cur["title"] == "_front" and not re.match(r"(?i)in\w?troduction|overview|motivation|background", title):
            return None  # 1 ページ目の所属・脚注を見出しと誤認しない
        return (num, title)

    def add_para(one: str):
        if not one or is_boilerplate(one) or not looks_like_prose(one):
            return
        # 段・ページをまたいで切れた段落はつなげる
        if cur["paras"] and not re.search(r"[.!?:]\"?$", cur["paras"][-1]) and re.match(r"^[a-z(\[]", one):
            cur["paras"][-1] += " " + one
        else:
            cur["paras"].append(one)

    for pno, col, y, x, txt, wide, _x1, font in blocks_all:
        one = re.sub(r"\s+", " ", txt).strip()
        if re.match(r"^(Figure|Fig\.|Table|Tab\.)\s*\d+[.:]", one):
            captions.append({"page": pno + 1, "text": one})
            continue
        lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
        whole = heading_of(one)
        if not whole and font_heads:
            fh, rest = font_heads_of(font)
            # 1 ページ目のタイトル・所属を見出しと誤認しない（最初の見出しは序論の類か Abstract）
            if fh and (cur["title"] != "_front" or re.match(r"(?i)in\w?troduction|overview|motivation|background", fh[0][1])):
                stop = False
                for lvl, t in fh:
                    if t.lower().startswith(("references", "bibliography")):
                        stop = True
                        break
                    if t.lower() in UNNUM_HEADS:
                        lvl = ""
                    if lvl[:1].isdigit():
                        last = tuple(int(v) for v in lvl.split("."))
                    sections.append(cur)
                    cur = {"num": lvl, "title": t, "paras": []}
                if stop:
                    break
                add_para(re.sub(r"\s+", " ", " ".join(rest)).strip())
                continue
        h = whole or (heading_of(lines[0]) if len(lines) > 1 else None)
        rest_from = 1
        # 節番号と見出しが別の行になっている（"1" の次の行に "Introduction"。ACL の PDF に多い）
        if not h and len(lines) > 2 and re.fullmatch(r"\d{1,2}(\.\d{1,2}){0,2}\.?", lines[0]):
            h = heading_of(lines[0].rstrip(".") + " " + lines[1])
            rest_from = 2
        if h:
            num, title = h
            if title.lower().startswith(("references", "bibliography")):  # AISTATS 2026 に "Bibliography" の論文がある
                break
            if num and not num.startswith("U"):
                last = tuple(int(v) for v in num.split("."))
            sections.append(cur)
            cur = {"num": num, "title": title, "paras": []}
            if not whole:  # 見出しと本文が 1 つのブロックに入っている
                add_para(re.sub(r"\s+", " ", " ".join(lines[rest_from:])).strip())
            continue
        # "Abstract" が段落の先頭に付いている場合
        if one.startswith("Abstract") and cur["title"] == "_front" and len(one.split()) > 30:
            sections.append(cur)
            cur = {"num": "", "title": "Abstract", "paras": []}
            add_para(one[len("Abstract"):].strip(" .:-"))
            continue
        add_para(one)
    sections.append(cur)
    sections = [s for s in sections if s["paras"] or s["title"] != "_front"]
    # 節の見出しを大文字で書く論文（AISTATS のスタイル）で、大文字でない節の見出しが混じっていたら、
    # 番号つきの箇条書きの項目を見出しと誤認したもの（"2 Heterogeneous Agents with Diverse Action"）。
    # その見出しを退けてもう一度読む（本物の "2 …" が next_ok で落とされていたのを拾い直す）。
    def upper_ratio(t: str) -> float:
        letters = [ch for ch in t if ch.isalpha()]
        return sum(ch.isupper() for ch in letters) / max(1, len(letters))
    top = [s for s in sections if s["num"][:1].isdigit() and "." not in s["num"] and s["title"].lower() not in UNNUM_HEADS]
    caps = [s for s in top if upper_ratio(s["title"]) >= 0.8]
    fakes = {(s["num"], s["title"]) for s in top if upper_ratio(s["title"]) < 0.8}
    if _banned is None and fakes and len(caps) >= 3 and len(fakes) <= 2:
        # 退けた番号に大文字の見出しが現れたものだけを偽物とする（本物の小文字の見出しは残す）
        alt = pdf_to_struct(pdf_path, font_heads=font_heads, _banned=fakes)
        got = {s["num"] for s in alt["sections"] if s["num"][:1].isdigit() and "." not in s["num"] and upper_ratio(s["title"]) >= 0.8}
        good = {f for f in fakes if f[0] in got}
        if good == fakes:
            return alt
        if good:
            return pdf_to_struct(pdf_path, font_heads=font_heads, _banned=good)
    return {"sections": sections, "captions": captions}


def format_problem(pdf_path: str, rule: str, meta: dict) -> str:
    """取得した PDF が学会の採択版の書式か確かめる。問題があれば理由を、無ければ "" を返す。
    aaai：arXiv の版には拡張版（付録つき・1 段組）や別の会議の書式のものがあるので、
    US レター判で、参考文献が 10 ページ目までに始まり、1 ページ目の AAAI の著作権表示か AAAI の記載
    （arXiv のコメントか 1 ページ目）があるものだけを残す。"""
    import fitz  # PyMuPDF

    doc = fitz.open(pdf_path)
    try:
        p1 = doc[0].get_text()
        if rule == "colt":
            # COLT（PMLR の jmlr 形式、1 段組）：proceedings を辞退した受賞論文の arXiv の版を使うときに、COLT の書式かを見る。
            # 1 ページ目に Conference on Learning Theory か PMLR の表示があり、参考文献が 25 ページ目までに始まり、2 段組でない版
            if not (re.search(r"Conference on Learning Theory|Proceedings of Machine Learning Research|\bCOLT\b", p1)
                    or re.search(r"\bCOLT\b", meta.get("arxiv_comment") or "")):
                return "COLT の表示が無い"
            ref_page = next((i for i, pg in enumerate(doc) if i < 40 and re.search(
                r"(?m)^\s*(\d+\s+)?(References|REFERENCES|Bibliography)\s*$", pg.get_text())), None)
            if ref_page is None or ref_page > 24:
                return "参考文献が 25 ページ目までに始まらない"
            w = doc[0].rect.width
            for pg in list(doc)[1:4]:
                for b in pg.get_text("blocks"):
                    if len(b[4].split()) >= 15 and b[0] > 0.45 * w:
                        return "2 段組（COLT の書式でない）"
            return ""
        if rule == "pakdd":
            # PAKDD（Springer の LNCS/LNAI、1 段組）：採択版は参考文献・付録を含めて 12 ページ。arXiv の版は付録を
            # 足すことがあるので、参考文献が 13 ページ目までに始まること、1 ページ目に Keywords があること（LNCS）、
            # 2–4 ページ目に右の段から始まる段落が無いこと（2 段組でない）を見る
            ref_page = next((i for i, pg in enumerate(doc) if i < 16 and re.search(
                r"(?m)^\s*(\d+\s+)?(References|REFERENCES|Bibliography)\s*$", pg.get_text())), None)
            if ref_page is None or ref_page > 12:
                return "参考文献が 13 ページ目までに始まらない（拡張版か別の書式）"
            if not re.search(r"Key\s*words|Keywords", p1):
                return "1 ページ目に Keywords が無い（LNCS の書式でない）"
            w = doc[0].rect.width
            for pg in list(doc)[1:4]:
                for b in pg.get_text("blocks"):
                    if len(b[4].split()) >= 15 and b[0] > 0.45 * w:
                        return "2 段組（LNCS の書式でない）"
            return ""
        if rule not in ("aaai", "kdd"):
            return ""
        r = doc[0].rect
        if not (abs(r.width - 612) < 4 and abs(r.height - 792) < 4):
            return "US レター判でない"
        if rule == "kdd":
            # KDD（ACM の sigconf）：採択版は本文 9 ページ + 参考文献・付録 3 ページ。1 ページ目の ACM Reference Format か
            # 左下の会議の表示（"KDD '25, August 3–7, 2025, Toronto"）に KDD の年がある版だけを残す
            ref_page = next((i for i, pg in enumerate(doc) if i < 14 and re.search(r"(?m)^\s*REFERENCES\s*$|^\s*References\s*$", pg.get_text())), None)
            if ref_page is None or ref_page > 9:
                return "参考文献が 10 ページ目までに始まらない（拡張版か別の書式）"
            if not (re.search(r"KDD\s*['’`]\s*2[4-7]|SIGKDD Conference on Knowledge Discovery and Data Mining", p1)
                    or re.search(r"\bKDD\b", meta.get("arxiv_comment") or "")):
                return "KDD の表示が無い"
            if not re.search(r"ACM Reference Format|CCS Concepts|CCS CONCEPTS", p1):
                return "ACM の書式でない"
            return ""
        # 採択版は本文 7 ページ + 謝辞・参考文献 2 ページで、本文を 2 ページまで買い足せる（本文 9 ページなら参考文献は 10 ページ目から）
        ref_page = next((i for i, pg in enumerate(doc) if i < 12 and re.search(r"(?m)^\s*References\s*$", pg.get_text())), None)
        if ref_page is None or ref_page > 9:
            return "参考文献が 10 ページ目までに始まらない（拡張版）"
        if not (re.search(r"Association\s+for\s+the\s+Advancement\s+of\s+Artificial\s+Intelligence", p1)
                or re.search(r"\bAAAI", (meta.get("arxiv_comment") or "") + " " + p1)):
            return "AAAI の著作権表示も記載も無い"
        return ""
    finally:
        doc.close()


ARXIV_AREAS = [  # AAAI のセッション名 → 分野（抽出を分野で層に分けるため）
    ("CV", r"computer vision|^cv\b|\bcv:"), ("NLP", r"natural language|^nlp\b|nlp:|speech"),
    ("KR", r"knowledge representation|reasoning|logic|uncertainty"),
    ("PS", r"planning|search|constraint|scheduling|optimization"),
    ("MAS", r"multi-?agent|game theory|social choice|fair division|voting|economic"),
    ("DM", r"data mining|dmkm|recommend|graph mining|spatiotemporal"),
    ("ML", r"machine learning|^ml\b|\bml:|reinforcement|federated|generative|graph-based"),
]


def area_of(session: str) -> str:
    s = (session or "").lower()
    for name, pat in ARXIV_AREAS:
        if re.search(pat, s):
            return name
    return "Other"


def arxiv_lookup(title: str) -> dict | None:
    """タイトルで arXiv の API を引く（タイトルの語の AND）。一致の基準：正規化して同じ、語の Jaccard が 0.8 以上、
    または名簿のタイトルが切れている（30 字以上）ときは arXiv のタイトルがそれで始まる。"""
    import urllib.parse
    import xml.etree.ElementTree as ET

    ns = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
    stop = {"with", "from", "that", "this", "into", "using", "toward", "towards", "via"}
    words_ = [w for w in re.findall(r"[A-Za-z0-9]+", title) if len(w) > 3 and w.lower() not in stop]
    if not words_:
        return None
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": " AND ".join(f"ti:{w}" for w in words_[:8]), "max_results": 10})
    root = ET.fromstring(fetch_bytes(url))
    k = norm_title(title)
    for e in root.findall("a:entry", ns):
        et = " ".join((e.find("a:title", ns).text or "").split())
        ek = norm_title(et)
        a_, b_ = set(re.findall(r"[a-z0-9]+", et.lower())), set(re.findall(r"[a-z0-9]+", title.lower()))
        if ek == k or len(a_ & b_) / max(1, len(a_ | b_)) >= 0.8 or (len(k) >= 30 and ek.startswith(k)):
            c = e.find("x:comment", ns)
            aid = e.find("a:id", ns).text.rsplit("/abs/", 1)[-1]
            return {"arxiv_id": aid, "arxiv_title": et, "pdf": f"https://arxiv.org/pdf/{aid}",
                    "arxiv_comment": " ".join(c.text.split()) if c is not None and c.text else ""}
    return None


def cmd_arxiv(a):
    """名簿から論文を選び、arXiv にある版を探して PDF の URL を付ける（AAAI）。
    受賞は --award（all か本数）、Oral は --oral 本数を、セッションから決めた分野（area_of）の大きさに比例させて
    （各分野 2 本以上）選ぶ。分野ごとに、見つかるまで無作為の順に引く（1 本あたり上限 4 回まで多めに引く）。
    arXiv の API の求めに従い、問い合わせの間を 3 秒以上あける。書式の点検は fetch --check aaai で行う。"""
    found, misses = [], []
    for fi, path in enumerate(a.papers):
        meta = json.load(open(path, encoding="utf-8"))
        papers = meta["papers"]
        rng = random.Random(a.seed + fi)
        plan = []
        aw = [p for p in papers if p["decision"] == "award"]
        plan.append(("award", aw, len(aw) if a.award == "all" else int(a.award)))
        orals = [p for p in papers if p["decision"] == "oral"]
        n = int(a.oral)
        if n and orals:
            by = collections.defaultdict(list)
            for p in orals:
                by[area_of(p.get("session", ""))].append(p)
            quota = {k: max(2, round(n * len(v) / len(orals))) for k, v in by.items()}
            while sum(quota.values()) > n and max(quota.values()) > 2:
                quota[max(quota, key=quota.get)] -= 1
            for k in sorted(by):
                plan.append((f"oral/{k}", by[k], quota[k]))
        if int(a.poster):
            plan.append(("poster", [p for p in papers if p["decision"] == "poster"], int(a.poster)))
        for label, pool, want in plan:
            pool = list(pool)
            if not label.startswith("award"):
                rng.shuffle(pool)
            got = 0
            for p in pool[: max(want * 4, want)]:
                if got >= want:
                    break
                try:
                    hit = arxiv_lookup(p["title"])
                except Exception as ex:  # noqa: BLE001
                    hit = None
                    print(f"  失敗：{p['title'][:60]}（{ex}）", file=sys.stderr)
                time.sleep(3.5)
                if hit:
                    q = dict(p, **hit, area=area_of(p.get("session", "")), venue=p.get("venue") or meta["venue"])
                    found.append(q)
                    got += 1
                else:
                    misses.append(p["title"])
            print(f"{meta['venue']} {label}: {got}/{want} 本を arXiv で見つけた", flush=True)
    json.dump({"venue": " + ".join(dict.fromkeys(json.load(open(p_, encoding="utf-8"))["venue"] for p_ in a.papers)),
               "papers": found, "not_on_arxiv": misses}, open(a.o, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"→ {a.o}：{len(found)} 本（arXiv で見つからない {len(misses)} 本）")


def cmd_fetch(a):
    # 複数の一覧（例：2 年分）を渡したときは、一覧ごとに同じ本数ずつ抽出する
    chosen, venues = [], []
    for fi, path in enumerate(a.papers):
        meta = json.load(open(path, encoding="utf-8"))
        venues.append(meta["venue"])
        papers = meta["papers"]
        for p in papers:
            p.setdefault("venue", meta["venue"])
        rng = random.Random(a.seed + fi)
        for dec, n in (("oral", a.oral), ("highlight", a.highlight), ("spotlight", a.spotlight), ("award", a.award),
                       ("poster", a.poster)):
            pool = [p for p in papers if p["decision"] == dec]
            if n == "all":
                chosen += pool
            elif int(n) > 0:
                chosen += rng.sample(pool, min(int(n), len(pool)))
    out = Path(a.out)
    (out / "pdf").mkdir(parents=True, exist_ok=True)
    (out / "json").mkdir(parents=True, exist_ok=True)

    def one(p):
        pid = Path(p["pdf"]).stem.replace("_paper", "")
        if pid.isdigit():  # IJCAI の PDF 名は番号だけ（0225.pdf）で、年をまたぐとぶつかるので年を付ける
            year = re.search(r"/(\d{4})/", p["pdf"])
            pid = f"{year.group(1) if year else 'x'}_{pid}"
        if "arxiv.org/pdf/" in p["pdf"]:  # arXiv の id（2412.08457v2）は Path.stem で切れるので作り直す
            year = re.search(r"\d{4}", p.get("venue", ""))
            pid = f"{year.group(0) if year else 'x'}_" + re.sub(r"[^0-9A-Za-z]", "_", p["pdf"].rsplit("/", 1)[-1])
        skip = out / "json" / f"{pid}.skip"
        if skip.exists():  # 書式の点検で外した論文は取り直さない
            return {"id": pid, "title": p["title"], "decision": p["decision"], "skipped": skip.read_text(encoding="utf-8")}
        if len(pid) > 80:  # CVF の PDF 名はタイトルを含み長い。Windows のパス長の上限（260 字）を超えないよう短くする
            import hashlib
            pid = pid[:60] + "_" + hashlib.sha1(pid.encode("utf-8")).hexdigest()[:8]
        jpath = out / "json" / f"{pid}.json"
        if not jpath.exists():
            pdf = out / "pdf" / f"{pid}.pdf"
            for attempt in range(2):
                if not pdf.exists() or attempt:
                    tmp = pdf.with_suffix(".part")
                    tmp.write_bytes(fetch_bytes(p["pdf"]))
                    tmp.replace(pdf)
                    time.sleep(a.sleep)
                try:
                    if a.check:
                        why = format_problem(str(pdf), a.check, p)
                        if why:
                            skip.write_text(why, encoding="utf-8")
                            pdf.unlink(missing_ok=True)
                            return {"id": pid, "title": p["title"], "decision": p["decision"], "skipped": why}
                    st = pdf_to_struct(str(pdf), font_heads=bool(p.get("font_heads")))
                    break
                except Exception:  # noqa: BLE001  壊れた PDF は取り直す
                    if attempt:
                        raise
            st.update({"id": pid, "title": p["title"], "decision": p["decision"], "venue": p.get("venue", ""),
                       "session": p.get("session") or "", "track": p.get("track", ""),
                       "abstract_official": p.get("abstract", ""), "pdf": p["pdf"]})
            if p.get("arxiv_comment") is not None:
                st["arxiv_comment"] = p["arxiv_comment"]
            json.dump(st, open(jpath, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            if not a.keep_pdf:
                pdf.unlink(missing_ok=True)
        return {"id": pid, "title": p["title"], "decision": p["decision"], "venue": p.get("venue", ""),
                "session": p.get("session") or "", "track": p.get("track", ""), "pdf": p["pdf"]}

    from concurrent.futures import ThreadPoolExecutor
    manifest, skipped = [], []
    with ThreadPoolExecutor(max_workers=max(1, a.workers)) as ex:
        for i, m in enumerate(ex.map(one, chosen), 1):
            if m.get("skipped"):
                skipped.append(m)
                print(f"[{i}/{len(chosen)}] 外した    {m['title'][:60]}（{m['skipped']}）", flush=True)
                continue
            manifest.append(m)
            print(f"[{i}/{len(chosen)}] {m['decision']:9s} {m['title'][:70]}", flush=True)
    if skipped:
        print(f"書式の点検で外した：{len(skipped)} 本", flush=True)
    # 同じ --out に何回かに分けて取ったとき（track ごとに本数を変えるなど）は、前の manifest に足す
    mpath = out / "manifest.json"
    if mpath.exists():
        old = json.load(open(mpath, encoding="utf-8"))
        ids = {m["id"] for m in manifest}
        manifest = [m for m in old.get("papers", []) if m["id"] not in ids] + manifest
        venues = [v_ for v_ in old.get("venue", "").split(" + ") if v_ and v_ not in venues] + venues
    json.dump({"venue": " + ".join(dict.fromkeys(venues)), "seed": a.seed, "papers": manifest},
              open(mpath, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"完了：{len(manifest)} 本（manifest の合計）→ {out}")


# ---------------------------------------------------------------------------
# 文分割と語彙の指標
# ---------------------------------------------------------------------------
ABBR = ["e.g.", "i.e.", "et al.", "Fig.", "Figs.", "Eq.", "Eqs.", "Sec.", "Secs.", "Tab.", "vs.", "etc.",
        "cf.", "w.r.t.", "resp.", "approx.", "No.", "Ref.", "Refs.", "Alg.", "Def.", "Thm.", "Prop.", "Appx.", "Supp."]


def split_sentences(text: str) -> list[str]:
    t = text
    for i, ab in enumerate(ABBR):
        t = t.replace(ab, ab.replace(".", f"\u0000{i}\u0000"))
    t = re.sub(r"(\d)\.(\d)", "\\1\u0001\\2", t)
    # 箇条書きの項目は、句点が無くても別の文として扱う
    parts = [q for seg in re.split(r"\s*[•●▪◦]\s*", t) for q in re.split(r"(?<=[.!?])\s+(?=[A-Z\[\(\"'])", seg)]
    out = []
    for p in parts:
        p = re.sub(r"\u0000\d+\u0000", ".", p).replace("\u0001", ".").strip()
        if len(re.findall(r"[A-Za-z]+", p)) >= 3:
            out.append(p)
    return out


def words(s: str) -> list[str]:
    return re.findall(r"[A-Za-z][A-Za-z\-']*", s)


CANON = [  # 上から順に照合する
    ("abstract", r"^abstract"),
    ("acknowledgments", r"^acknowledg"),
    # ICLR の Reproducibility Statement と LLM 利用の開示（本文の節名と混ざらないよう、見出し全体で照合する）
    ("llm_usage", r"^(the )?(use|usage) of (large )?language models( \(llms?\))?$|^llm (usage|use)( statement| disclosure)?$"),
    ("reproducibility", r"^reproducibility( statement)?$"),
    ("impact",r"impact statement|broader impact|societal impact|ethics statement|ethical (considerations|statement)|^ethics$"),
    ("introduction", r"^in\w?troduction"),
    ("related", r"related work|background|prior work|literature"),
    ("preliminaries", r"preliminar|problem (formulation|setup|statement|definition)|notation"),
    ("conclusion", r"conclusion|concluding|summary"),
    ("limitations", r"limitation|failure|broader impact"),
    ("experiments", r"experiment|evaluation|results|benchmark|implementation detail|setup"),
    ("ablation", r"ablation|analysis|discussion|study|insight"),
    ("method", r"method|approach|framework|our model|proposed|architecture|pipeline|formulation"),
]


def canon_section(title: str) -> str:
    t = title.lower()
    for name, pat in CANON:
        if re.search(pat, t):
            return name
    return "other"


def canon_sections(titles: list[str]) -> list[str]:
    """大節の見出しの並びから節の種類を決める。手法名だけの見出し（"RayZer" など）は位置で決める：
    序論・関連研究の後で実験より前なら手法、実験の後で結論より前なら分析。"""
    labs = [canon_section(t) for t in titles]
    first_exp = next((i for i, l in enumerate(labs) if l == "experiments"), len(labs))
    for i, l in enumerate(labs):
        if l == "other":
            labs[i] = "method" if i < first_exp else "ablation"
    return labs


HEDGES = ["may", "might", "could", "likely", "possibly", "potentially", "suggest", "suggests", "appear", "appears",
          "seem", "seems", "arguably", "presumably", "to some extent", "in part"]
BOOSTERS = ["significantly", "substantially", "remarkably", "dramatically", "clearly", "consistently", "notably",
            "considerably", "greatly", "drastically", "largely", "vastly", "markedly", "superior", "state-of-the-art",
            "first", "novel", "unprecedented", "effectively", "efficiently", "robust"]
CONNECTIVES = ["However,", "Moreover,", "Furthermore,", "Additionally,", "In addition,", "Specifically,", "Concretely,",
               "In contrast,", "Notably,", "Importantly,", "Therefore,", "Thus,", "Hence,", "Consequently,", "As a result,",
               "To this end,", "To address", "Instead,", "Meanwhile,", "Nevertheless,", "Nonetheless,", "In particular,",
               "Overall,", "Finally,", "First,", "Second,", "Third,", "Inspired by", "Unlike", "Despite", "While",
               "Although", "Interestingly,", "Surprisingly,", "Intuitively,", "Formally,", "In practice,", "In summary,",
               "In this paper,", "In this work,", "Recently,", "Recent", "Given", "With", "By"]
WATCH = {
    "we propose": r"\bwe propose\b", "we present": r"\bwe present\b", "we introduce": r"\bwe introduce\b",
    "in this paper": r"\bin this paper\b", "in this work": r"\bin this work\b", "to this end": r"\bto this end\b",
    "our key insight": r"\bkey (insight|idea|observation)\b", "we observe": r"\bwe (observe|find|found|notice)\b",
    "simple yet effective": r"\bsimple (yet|but) effective\b", "state-of-the-art": r"state-of-the-art|\bSOTA\b",
    "novel": r"\bnovel\b", "first": r"\b(the )?first\b", "training-free": r"\btraining-free\b",
    "plug-and-play": r"\bplug-and-play\b", "zero-shot": r"\bzero-shot\b", "scalab": r"\bscalab",
    "code release": r"code (and [a-z ]+ )?(is|are|will be) (publicly )?(available|released)|project page",
    "contributions": r"\bcontributions?\b", "in summary": r"\bin summary\b",
    "limitation": r"\blimitation", "future work": r"\bfuture (work|research|direction)",
    "Fig.": r"\bFig\.\s*\d", "Figure": r"\bFigure\s*\d", "Tab.": r"\bTab\.\s*\d", "Table": r"\bTable\s*\d",
    "Sec.": r"\bSec\.\s*\d", "Section": r"\bSection\s*\d", "Eq.": r"\bEq\.\s*\(?\d", "Equation": r"\bEquation\s*\(?\d",
}
# 語の選び方の指標（本文の 1,000 語あたりの頻度と、要旨での使用率を「最高評価 vs それ以外」で比べる）
LEXICON = {
    "utilize / employ": r"\b(utiliz|utilis|employ)\w*",
    "crucial / pivotal / vital": r"\b(crucial|pivotal|vital)\b",
    "intricate / nuanced": r"\b(intricate|nuanced)\b",
    "paradigm": r"\bparadigms?\b",
    "framework": r"\bframeworks?\b",
    "module": r"\bmodules?\b",
    "mechanism": r"\bmechanisms?\b",
    "strategy": r"\bstrateg(y|ies)\b",
    "enhance": r"\benhanc\w*",
    "Specifically,": r"\bSpecifically,",
    "extensive experiments": r"\bextensive experiment",
    "superiority": r"\bsuperiority\b",
    "demonstrate the effectiveness": r"\bdemonstrat\w* the (effectiveness|efficacy|superiority)",
    "to the best of our knowledge": r"to the best of our knowledge",
    "novel": r"\bnovel\b",
    "state-of-the-art / SOTA": r"state-of-the-art|state of the art|\bSOTA\b",
    "significantly": r"\bsignificantly\b",
    "seamless(ly)": r"\bseamless",
    "remarkable": r"\bremarkabl",
    "delve": r"\bdelv(e|es|ing)\b",
    "very / quite / really": r"\b(very|quite|really)\b",
    "in order to": r"\bin order to\b",
    "However,": r"\bHowever,",
    "we present": r"\bwe present\b",
    "we show (that)": r"\bwe show\b",
    "we derive / derived": r"\b(we derive|derived?)\b",
    "fundamental": r"\bfundamental",
    "in-depth / thorough": r"\b(in-depth|thorough)\b",
    "approach": r"\bapproach(es)?\b",
    "we propose": r"\bwe propose\b",
    "achieves": r"\bachiev(e|es|ing)\b",
    "code link / code is available": r"github|code (is|will be) (publicly )?(available|released)|https?://",
    "we prove / theorem": r"\bwe (prove|establish)\b|\btheorem\b",
    "surprisingly": r"\bsurprising",
}
PASSIVE = re.compile(r"\b(is|are|was|were|be|been|being)\s+(\w+ly\s+)?\w+(ed|en)\b", re.I)


def ngram_docfreq(docs: list[list[str]], nmin=3, nmax=6, min_df=5):
    df = collections.Counter()
    for sents in docs:
        seen = set()
        for s in sents:
            toks = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z\-']*|[,;:]", s)]
            for n in range(nmin, nmax + 1):
                for i in range(len(toks) - n + 1):
                    g = toks[i:i + n]
                    if g[0] in ",;:" or g[-1] in ",;:":
                        continue
                    seen.add(" ".join(g))
        df.update(seen)
    items = [(g, c) for g, c in df.items() if c >= min_df]
    # 長い句に吸収される短い句を落とす（同じ件数なら長い方を残す）
    items.sort(key=lambda t: (-len(t[0].split()), -t[1]))
    kept = []
    for g, c in items:
        if any(g in k and abs(c - kc) <= max(1, 0.1 * c) for k, kc in kept):
            continue
        kept.append((g, c))
    STOP = {"the", "of", "and", "to", "a", "in", "is", "for", "on", "with", "that", "as", "by", "we", "are", "this", "be"}
    kept = [(g, c) for g, c in kept if sum(w not in STOP for w in g.split()) >= 1]
    kept.sort(key=lambda t: -t[1])
    return kept


def pct(xs, q):
    if not xs:
        return None
    xs = sorted(xs)
    k = (len(xs) - 1) * q
    f, c = math.floor(k), math.ceil(k)
    return xs[f] if f == c else xs[f] + (xs[c] - xs[f]) * (k - f)


def summarize(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return {}
    return {"n": len(xs), "mean": round(statistics.mean(xs), 2), "median": round(pct(xs, .5), 2),
            "p10": round(pct(xs, .1), 2), "p25": round(pct(xs, .25), 2), "p75": round(pct(xs, .75), 2),
            "p90": round(pct(xs, .9), 2)}


# PDF の 1 ページ目の脚注（会議名・ライセンス）が段落に混ざったものを消す
FOOTER_RE = re.compile(
    r"\d*\s*Proceedings of the \d+\s*(st|nd|rd|th)? International Conference on Machine Learning[^.]*\.?"
    r"|PMLR \d+, \d{4}\.?|Copyright \d{4} by the author\(s\)\.?|Correspondence to:[^.]*\.?"
    r"|Proceedings of the \d+\s*(st|nd|rd|th)? Annual Meeting of the Association for Computational Linguistics[^©]*©\s*\d{4} Association for Computational Linguistics"
    r"|©\s*\d{4} Association for Computational Linguistics"
    r"|\d+\s*(st|nd|rd|th) Conference on Neural Information Processing Systems \(NeurIPS \d{4}\)\.?"
    r"( Track on Datasets and Benchmarks\.?| Position Paper Track\.?)?"
    r"|(Published as a conference paper at|Under review as a conference paper at) ICLR \d{4}"
    # IJCAI の各ページの柱（段落の頭に付いて抽出される）。2026 年は IJCAI-ECAI の合同開催
    r"|Proceedings of the [A-Z][a-z]+(?:-[A-Z][a-z]+)? International Joint Conference on Artificial Intelligence"
    r"(?: and the [A-Z][a-z]+(?:-[A-Z][a-z]+)? European Conference on Artificial Intelligence)? \((?:IJCAI|IJCAI-ECAI)-\d{2}\)"
    r"(?:\s*Special Track on [^.]{3,60}?(?=[A-Z][a-z]|$))?", re.I)


def scrub(p: str) -> str:
    return re.sub(r"\s{2,}", " ", FOOTER_RE.sub(" ", p)).strip()


ACK_RE = re.compile(r"^(Acknowledg\w*\.?|This (work|research|project|study) (was|is|has been) (partially |partly |in part )?(supported|funded|sponsored))", re.I)


def label_sections(sections: list[dict]) -> list[tuple[dict, str]]:
    """各節（小節を含む）に、属する大節の種類を付ける。謝辞と _front は除く。"""
    body = [s for s in sections if s["title"] != "_front"]
    special = ("abstract", "acknowledgments", "impact")
    tops = [s for s in body if s["num"].count(".") == 0 and canon_section(s["title"]) not in special]
    labs = dict(zip(map(id, tops), canon_sections([s["title"] for s in tops])))
    out, cur = [], "other"
    for s in body:
        c = canon_section(s["title"])
        if s["num"].count(".") == 0:
            cur = c if c in special else labs[id(s)]
        # 序論の小節に置かれた関連研究（ICML に多い "1.1 Related Work"）は関連研究として数える
        lab = "related" if (s["num"].count(".") >= 1 and c == "related") else cur
        if lab != "acknowledgments":
            out.append((s, lab))
    return out


def _abs_text(d: dict) -> str:
    """公式の要旨。無ければ本文から抽出した Abstract の節の段落。"""
    if d.get("abstract_official"):
        return d["abstract_official"]
    return " ".join(scrub(p) for s in d.get("sections", []) if s["title"].lower() == "abstract" for p in s["paras"])


def paper_metrics(sections: list[dict]) -> dict:
    labeled = label_sections(sections)
    heads = [{"num": s["num"], "title": s["title"], "canon": lab} for s, lab in labeled if s["title"] != "Abstract"]
    by2 = collections.defaultdict(list)
    for s, lab in labeled:
        by2[lab].extend(q for q in (scrub(p) for p in s["paras"]) if q and not ACK_RE.match(q))
    m = {"headings": heads, "sections": {}}
    allsent = []
    for sec, paras in by2.items():
        text = " ".join(paras)
        sents = split_sentences(text)
        lens = [len(words(x)) for x in sents]
        allsent += sents
        m["sections"][sec] = {"words": sum(lens), "sentences": len(sents), "paragraphs": len(paras),
                              "sent_len": lens}
    body = " ".join(allsent)
    nw = max(len(words(body)), 1)
    m["words"] = nw
    m["we_per_1k"] = round(1000 * len(re.findall(r"\b[Ww]e\b", body)) / nw, 2)
    m["our_per_1k"] = round(1000 * len(re.findall(r"\b[Oo]ur\b", body)) / nw, 2)
    m["passive_per_1k"] = round(1000 * len(PASSIVE.findall(body)) / nw, 2)
    low = body.lower()
    m["hedge_per_1k"] = round(1000 * sum(len(re.findall(rf"\b{re.escape(h)}\b", low)) for h in HEDGES) / nw, 2)
    m["booster_per_1k"] = round(1000 * sum(len(re.findall(rf"\b{re.escape(h)}\b", low)) for h in BOOSTERS) / nw, 2)
    m["watch"] = {k: len(re.findall(p, body, re.I if k not in ("Fig.", "Figure", "Tab.", "Table", "Sec.", "Section", "Eq.", "Equation") else 0)) for k, p in WATCH.items()}
    m["connectives"] = {c: sum(s.startswith(c) for s in allsent) for c in CONNECTIVES}
    m["sentences"] = allsent
    m["by_section_sentences"] = {k: split_sentences(" ".join(v)) for k, v in by2.items()}
    return m


def intro_features(paras: list[str]) -> dict:
    text = " ".join(paras)
    # LNCS（ECCV）の箇条書きの記号は "–"（clean() で "-" になる）。段落の頭にあるものだけを数える
    bullets = len(re.findall(r"(^|\s)[•●▪◦]\s", text)) + sum(bool(re.match(r"[-–]\s[A-Z]", p)) for p in paras)
    contrib = re.search(r"(our|main|key) contributions?|contributions (are|of this|can be)|in summary, (we|our)|to summarize", text, re.I)
    return {"paragraphs": len(paras), "bullets": bullets, "has_contrib_statement": bool(contrib),
            "mentions_fig1": bool(re.search(r"\b(Fig\.|Figure)\s*1\b", text))}


def cmd_stats(a):
    corp = Path(a.corpus)
    files = sorted((corp / "json").glob("*.json"))
    per = []
    sec_sent_len = collections.defaultdict(list)
    sec_words = collections.defaultdict(list)
    sec_share = collections.defaultdict(list)
    sec_sd = collections.defaultdict(list)
    docs_by_sec = collections.defaultdict(list)
    first_sent_by_sec = collections.defaultdict(list)
    heads_counter = collections.Counter()
    order_counter = collections.Counter()
    starters = collections.Counter()
    starters2 = collections.Counter()
    conn_df = collections.Counter()
    watch_df = collections.Counter()
    watch_tot = collections.Counter()
    cap_lens, cap_first = [], collections.Counter()
    intro = []
    n_fig1_page1 = 0
    lex_rates = collections.defaultdict(list)
    sec_mean_len = collections.defaultdict(list)
    for f in files:
        d = json.load(open(f, encoding="utf-8"))
        m = paper_metrics(d["sections"])
        if m["words"] < 1500:  # 抽出に失敗したものは除く
            print("  抽出が短いので除外:", d["title"][:60], m["words"], file=sys.stderr)
            continue
        tot = sum(v["words"] for v in m["sections"].values()) or 1
        for sec, v in m["sections"].items():
            sec_sent_len[sec] += v["sent_len"]
            sec_words[sec].append(v["words"])
            sec_share[sec].append(100 * v["words"] / tot)
            if len(v["sent_len"]) >= 5:
                sec_sd[sec].append(statistics.pstdev(v["sent_len"]))
        for sec, ss in m["by_section_sentences"].items():
            docs_by_sec[sec].append(ss)
        order = []
        for h in m["headings"]:
            if h["num"] and "." not in h["num"]:
                heads_counter[h["title"].strip().rstrip(".")] += 1
                order.append(h["canon"])
        order_counter[" > ".join(dict.fromkeys(order))] += 1
        seen_s, seen_s2 = set(), set()
        for s in m["sentences"]:
            w = s.split()
            if w:
                seen_s.add(w[0].strip(",").lower())
                if len(w) > 1:
                    seen_s2.add((w[0] + " " + w[1]).strip(",").lower())
        starters.update(seen_s)
        starters2.update(seen_s2)
        for c, k in m["connectives"].items():
            if k:
                conn_df[c] += 1
        for k, v in m["watch"].items():
            if v:
                watch_df[k] += 1
            watch_tot[k] += v
        for c in d.get("captions", []):
            cap_lens.append(len(words(c["text"])))
            if c["page"] == 1 and re.match(r"^(Figure|Fig\.)\s*1\b", c["text"]):
                n_fig1_page1 += 1
        intro_paras = []
        cur = None
        for s in d["sections"]:
            if s["num"].count(".") == 0 and s["title"] != "_front":
                cur = canon_section(s["title"])
            if cur == "introduction":
                intro_paras += s["paras"]
        intro.append(intro_features([scrub(p) for p in intro_paras]))
        body = " ".join(m["sentences"])
        for k, pat in LEXICON.items():
            lex_rates[k].append(1000 * len(re.findall(pat, body, re.I)) / m["words"])
        for sec, v in m["sections"].items():
            if len(v["sent_len"]) >= 5:
                sec_mean_len[sec].append(statistics.mean(v["sent_len"]))
        per.append({"id": d["id"], "decision": d["decision"], "words": m["words"],
                    "we_per_1k": m["we_per_1k"], "our_per_1k": m["our_per_1k"],
                    "passive_per_1k": m["passive_per_1k"], "hedge_per_1k": m["hedge_per_1k"],
                    "booster_per_1k": m["booster_per_1k"],
                    # 公式の要旨が無い年（CVPR 2026）は、本文から抽出した Abstract の節で数える
                    "abstract_words": len(words(_abs_text(d))),
                    "abstract_sentences": len(split_sentences(_abs_text(d))),
                    "n_sections": sum(1 for h in m["headings"] if h["num"] and "." not in h["num"]),
                    "n_subsections": sum(1 for h in m["headings"] if h["num"] and "." in h["num"]),
                    "n_captions": len(d.get("captions", []))})
        for sec, ss in m["by_section_sentences"].items():
            if ss:
                first_sent_by_sec[sec].append(ss[0])
    N = len(per)
    out = {"n_papers": N, "decisions": dict(collections.Counter(p["decision"] for p in per))}
    for k in ["words", "we_per_1k", "our_per_1k", "passive_per_1k", "hedge_per_1k", "booster_per_1k",
              "abstract_words", "abstract_sentences", "n_sections", "n_subsections", "n_captions"]:
        out[k] = summarize([p[k] for p in per])
    out["section_words"] = {k: summarize(v) for k, v in sec_words.items() if len(v) >= 5}
    out["section_share_pct"] = {k: summarize(v) for k, v in sec_share.items() if len(v) >= 5}
    out["section_sentence_length"] = {k: summarize(v) for k, v in sec_sent_len.items() if len(v) >= 50}
    out["section_sentence_length_sd"] = {k: summarize(v) for k, v in sec_sd.items() if len(v) >= 5}
    out["section_mean_sentence_length"] = {k: summarize(v) for k, v in sec_mean_len.items() if len(v) >= 10}
    out["lexicon_per_1k"] = {k: summarize([round(x, 3) for x in v]) | {"papers_pct": round(100 * sum(x > 0 for x in v) / max(len(v), 1), 1)}
                             for k, v in lex_rates.items()}
    for k, v in sec_sent_len.items():
        if len(v) >= 50:
            out.setdefault("section_short_long_pct", {})[k] = {
                "lt12": round(100 * sum(x < 12 for x in v) / len(v), 1),
                "gt35": round(100 * sum(x > 35 for x in v) / len(v), 1)}
    out["top_headings"] = heads_counter.most_common(40)
    out["section_orders"] = order_counter.most_common(15)
    out["sentence_starters_df"] = [(w, c) for w, c in starters.most_common(60)]
    out["sentence_starters2_df"] = [(w, c) for w, c in starters2.most_common(80)]
    out["connectives_df"] = sorted(conn_df.items(), key=lambda t: -t[1])
    out["watch_df"] = {k: watch_df[k] for k in WATCH}
    out["watch_total"] = {k: watch_tot[k] for k in WATCH}
    out["caption_words"] = summarize(cap_lens)
    out["fig1_on_page1_pct"] = round(100 * n_fig1_page1 / max(N, 1), 1)
    out["intro"] = {
        "paragraphs": summarize([x["paragraphs"] for x in intro if x["paragraphs"]]),
        "has_bullets_pct": round(100 * sum(x["bullets"] >= 2 for x in intro) / max(N, 1), 1),
        "bullets": summarize([x["bullets"] for x in intro if x["bullets"] >= 2]),
        "has_contrib_statement_pct": round(100 * sum(x["has_contrib_statement"] for x in intro) / max(N, 1), 1),
        "mentions_fig1_pct": round(100 * sum(x["mentions_fig1"] for x in intro) / max(N, 1), 1),
    }
    min_df = max(4, int(a.min_df_frac * N))
    out["ngrams"] = {sec: ngram_docfreq(docs, min_df=min_df)[:150] for sec, docs in docs_by_sec.items() if len(docs) >= 10}
    out["section_opening_ngrams"] = {sec: ngram_docfreq([[s] for s in ss], nmin=2, nmax=5, min_df=max(3, int(0.03 * N)))[:40]
                                     for sec, ss in first_sent_by_sec.items() if len(ss) >= 10}
    out["per_paper"] = per
    if a.venue_name:
        out["venue"] = a.venue_name
    out["built"] = time.strftime("%Y-%m-%d")
    # check が使う要旨の比較と move の集計を同梱する（任意）
    if a.abstracts:
        ab = json.load(open(a.abstracts, encoding="utf-8"))
        out["abstracts_all_accepted"] = ab
    if a.families:
        out["families"] = json.load(open(a.families, encoding="utf-8"))
    json.dump(out, open(a.o, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{N} 本を集計 → {a.o}")


# ---------------------------------------------------------------------------
# abstracts：全採択論文の要旨で、最高評価とそれ以外を比べる
# ---------------------------------------------------------------------------
def abstract_feats(ab: str) -> dict:
    ss = split_sentences(ab)
    w = words(ab)
    first = ss[0] if ss else ""
    low = ab.lower()
    opening = ("we-first" if re.match(r"^(We|In this (paper|work)|This (paper|work))\b", first)
               else "problem-first" if re.search(r"\b(challeng|remain|struggl|limited|suffer|lack|fail|difficult|hinder|bottleneck|however)", first, re.I)
               else "context-first")
    return {
        "words": len(w), "sentences": len(ss),
        "mean_sent_len": (len(w) / len(ss)) if ss else 0,
        "opening": opening,
        "has_number": bool(re.search(r"\d+(\.\d+)?\s?(%|x|×|times|dB|fps|FPS)|\b\d+(\.\d+)?\s?(points?|pp|mAP|AP|PSNR)", ab)),
        "has_name": bool(re.search(r"\b(?:[A-Z][a-z]+[A-Z][A-Za-z0-9]*|[A-Z]{2,}[a-z]*[A-Z0-9]*[A-Za-z0-9\-]*)\b", ab)),
        "we_propose": "we propose" in low, "we present": "we present" in low, "we introduce": "we introduce" in low,
        "novel": bool(re.search(r"\bnovel\b", low)), "first": bool(re.search(r"\bthe first\b", low)),
        "sota": bool(re.search(r"state-of-the-art|\bsota\b", low)),
        "outperform": bool(re.search(r"outperform", low)),
        "code": bool(re.search(r"\bcode\b|github|project page|available at", low)),
        "however": bool(re.search(r"\bhowever\b", low)),
        "key_insight": bool(re.search(r"key (insight|idea|observation)|we (observe|find|show) that", low)),
        "simple": bool(re.search(r"\bsimple\b", low)),
    }


def log_odds(top_docs, rest_docs, min_count=15, k=40):
    """Monroe et al. (2008) の informative Dirichlet prior つき log-odds（z 値）。語は文書頻度で数える。"""
    def df(docs):
        c = collections.Counter()
        for d in docs:
            c.update(set(w.lower() for w in words(d)))
        return c
    a, b = df(top_docs), df(rest_docs)
    prior = a + b
    a0, b0, p0 = sum(a.values()), sum(b.values()), sum(prior.values())
    res = []
    for w, pc in prior.items():
        if pc < min_count:
            continue
        ya, yb = a[w], b[w]
        alpha = pc / p0 * 500
        la = math.log((ya + alpha) / (a0 + 500 - ya - alpha))
        lb = math.log((yb + alpha) / (b0 + 500 - yb - alpha))
        var = 1 / (ya + alpha) + 1 / (yb + alpha)
        res.append((w, round((la - lb) / math.sqrt(var), 2), ya, yb))
    res.sort(key=lambda t: -t[1])
    return res[:k], res[-k:][::-1]


def cmd_abstracts(a):
    vs = [VENUES[x] for x in a.venue]
    v = {"name": " + ".join(x["name"] for x in vs), "top": vs[0]["top"]}
    rows = [r for x in vs for r in load_venue(x) if r["abstract"]]
    if a.exclude_title_prefix:  # 例：ICML の Position 論文（"Position: …"）は要旨の型が違うので比較から外す
        rows = [r for r in rows if not r["title"].lower().startswith(a.exclude_title_prefix.lower())]
    if a.track:  # 例：ICLR の miniconf JSON に入っている TMLR・Blog Posts を外す（--track Conference）
        rows = [r for r in rows if r.get("track") in a.track.split(",")]
    top =[r for r in rows if r["decision"] in v["top"]]
    rest = [r for r in rows if r["decision"] not in v["top"]]
    out = {"venue": v["name"], "n_top": len(top), "n_rest": len(rest),
           "decisions": dict(collections.Counter(r["decision"] for r in rows))}
    groups = [("top", top), ("rest", rest)] + [(d, [r for r in rows if r["decision"] == d]) for d in v["top"]]
    for name, grp in groups:
        if not grp:
            continue
        fs = [abstract_feats(r["abstract"]) for r in grp]
        g = {"n": len(fs)}
        for k in ("words", "sentences", "mean_sent_len"):
            g[k] = summarize([f[k] for f in fs])
        g["opening_pct"] = {o: round(100 * sum(f["opening"] == o for f in fs) / len(fs), 1)
                            for o in ("we-first", "problem-first", "context-first")}
        for k in ("has_number", "has_name", "we_propose", "we present", "we introduce", "novel", "first", "sota",
                  "outperform", "code", "however", "key_insight", "simple"):
            g[k + "_pct"] = round(100 * sum(bool(f[k]) for f in fs) / len(fs), 1)
        out[name] = g
    hi, lo = log_odds([r["abstract"] for r in top], [r["abstract"] for r in rest])
    out["words_more_in_top"] = hi
    out["words_less_in_top"] = lo
    lex = {}
    for k, pat in LEXICON.items():
        x = sum(bool(re.search(pat, r["abstract"], re.I)) for r in top)
        y = sum(bool(re.search(pat, r["abstract"], re.I)) for r in rest)
        n1, n2 = len(top), len(rest)
        p = (x + y) / (n1 + n2)
        se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2)) or 1
        lex[k] = {"top_pct": round(100 * x / n1, 1), "rest_pct": round(100 * y / n2, 1),
                  "z": round((x / n1 - y / n2) / se, 2)}
    out["lexicon_abstract"] = lex
    json.dump(out, open(a.o, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"要旨：最高評価 {len(top)} 本 / その他 {len(rest)} 本 → {a.o}")


# ---------------------------------------------------------------------------
# check：原稿と学会の統計を比べる
# ---------------------------------------------------------------------------
def draft_to_sections(path: str) -> list[dict]:
    raw = open(path, encoding="utf-8", errors="ignore").read()
    secs, cur = [], {"num": "", "title": "_front", "paras": []}
    if path.endswith(".tex"):
        raw = re.sub(r"(?<!\\)%.*", "", raw)
        # \TODO{...} の中身は本文ではないので、統計から外す（入れ子の {} を 1 段まで許す）
        raw = re.sub(r"\\TODO\{(?:[^{}]|\{[^{}]*\})*\}", " ", raw)
        ab = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", raw, re.S)
        if ab:
            secs.append({"num": "", "title": "Abstract", "paras": [ab.group(1)]})
            raw = raw.replace(ab.group(0), "")
        raw = re.sub(r"\\begin\{(figure\*?|table\*?|equation\*?|align\*?)\}.*?\\end\{\1\}", " ", raw, flags=re.S)
        raw = re.sub(r"\\(cite[pt]?|ref|eqref|autoref|cref|Cref|label)\{[^}]*\}", "[R]", raw)
        n = 0
        for part in re.split(r"(\\(?:sub)*section\*?\{[^}]*\})", raw):
            m = re.match(r"\\((?:sub)*)section\*?\{([^}]*)\}", part)
            if m:
                secs.append(cur)
                depth = len(m.group(1)) // 3
                if depth == 0:
                    n += 1
                cur = {"num": str(n) + (".1" * depth), "title": m.group(2), "paras": []}
            else:
                txt = re.sub(r"\\item\s*", "\n• ", part)
                txt = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{([^{}]*)\})?", lambda mm: mm.group(3) or "", txt)
                txt = re.sub(r"[{}$~]", " ", txt)
                for p in re.split(r"\n\s*\n", txt):
                    if looks_like_prose(p):
                        cur["paras"].append(re.sub(r"\s+", " ", p).strip())
    else:
        n = 0
        for line_block in re.split(r"\n\s*\n", raw):
            b = line_block.strip()
            m = re.match(r"^(#{1,3})\s+(.*)$", b) or (re.match(r"^(\d+(?:\.\d+)*)\.?\s+([A-Z].{1,80})$", b) if len(b.split()) <= 10 else None)
            if m:
                secs.append(cur)
                title = m.group(2).strip()
                if m.group(1).startswith("#"):
                    depth = len(m.group(1)) - 1
                    n += depth == 0
                    num = "" if title.lower() == "abstract" else str(n) + (".1" * depth)
                else:
                    num = m.group(1)
                cur = {"num": num, "title": title, "paras": []}
            elif looks_like_prose(b):
                cur["paras"].append(re.sub(r"\s+", " ", b))
    secs.append(cur)
    return [s for s in secs if s["paras"] or s["title"] != "_front"]


def band(x, s, lo="p10", hi="p90"):
    if not s or x is None:
        return "—"
    if x < s[lo]:
        return f"低い（{lo} {s[lo]} 未満）"
    if x > s[hi]:
        return f"高い（{hi} {s[hi]} 超）"
    return "範囲内"


def cmd_check(a):
    st = json.load(open(a.stats, encoding="utf-8"))
    secs = draft_to_sections(a.draft)
    m = paper_metrics(secs)
    rows = []
    ab = next((s for s in secs if s["title"].lower().startswith("abstract")), None)
    if ab:
        aw = len(words(" ".join(ab["paras"])))
        rows.append(("要旨の語数", aw, st["abstract_words"]["median"], band(aw, st["abstract_words"])))
        asn = len(split_sentences(" ".join(ab["paras"])))
        rows.append(("要旨の文数", asn, st["abstract_sentences"]["median"], band(asn, st["abstract_sentences"])))
    for k, lab in (("we_per_1k", "we（1,000 語あたり）"), ("passive_per_1k", "受動態の目安（1,000 語あたり）"),
                   ("hedge_per_1k", "ヘッジ語（1,000 語あたり）"), ("booster_per_1k", "強調語（1,000 語あたり）")):
        rows.append((lab, m[k], st[k]["median"], band(m[k], st[k])))
    tot = sum(v["words"] for v in m["sections"].values()) or 1
    full = sum(1 for k in ("introduction", "method", "experiments", "conclusion") if k in m["sections"]) >= 3
    for sec, v in m["sections"].items():
        ref = st.get("section_mean_sentence_length", {}).get(sec)
        if ref and len(v["sent_len"]) >= 3:
            mean = round(statistics.mean(v["sent_len"]), 1)
            rows.append((f"{sec} の平均文長（語）", mean, ref["median"], band(mean, ref)))
        sh = st["section_share_pct"].get(sec)
        if sh and full:  # 分量の比較は論文全体があるときだけ
            share = round(100 * v["words"] / tot, 1)
            rows.append((f"{sec} の分量（本文の %）", share, sh["median"], band(share, sh)))
    print(f"# 原稿チェック：{a.draft}（{st.get('venue', '')} コーパス {st['n_papers']} 本と比較）\n")
    print("p10–p90 の外を「低い／高い」とする。外れていても内容上必要なら直さなくてよい。\n")
    print("| 指標 | 原稿 | コーパス中央値 | 判定 |\n| --- | --- | --- | --- |")
    for r in rows:
        print(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} |")
    # 語彙の注意
    body = " ".join(m["sentences"])
    flags = []
    abs_text = " ".join(ab["paras"]) if ab else ""
    lab = st.get("abstracts_all_accepted", {}).get("lexicon_abstract", {})
    for k, pat in LEXICON.items():
        r = lab.get(k)
        if abs_text and r and r["z"] <= -2.0 and re.search(pat, abs_text, re.I):
            flags.append(f"- 要旨に「{k}」：最高評価の要旨では {r['top_pct']}%、それ以外では {r['rest_pct']}%（z = {r['z']}）。より具体的な語にできないか検討")
        ref = st.get("lexicon_per_1k", {}).get(k)
        cnt = len(re.findall(pat, body, re.I))
        if ref and (cnt >= 3 or (cnt >= 2 and m["words"] >= 1500)) and 1000 * cnt / max(m["words"], 1) > ref["p90"]:
            flags.append(f"- 本文の「{k}」が多い：{cnt} 回（1,000 語あたり {round(1000 * cnt / m['words'], 1)}、コーパスの p90 は {ref['p90']}）")
    for pat, msg in WORD_FLAGS:
        hits = re.findall(pat, body, re.I)
        if hits:
            flags.append(f"- {msg}：{len(hits)} 回（例：{hits[0] if isinstance(hits[0], str) else hits[0][0]}）")
    # 検定・区間の無い "significant(ly)"（統計の裏づけが無いなら substantially か数値で書く）
    sig = re.findall(r"\bsignificant(?:ly)?\b", body, re.I)
    if sig and not re.search(r"\bp\s*[<=≤]|p-value|confidence interval|\bCI\b|t-test|bootstrap|Wilcoxon|Mann-Whitney"
                             r"|chi-squared|χ2|ANOVA|permutation test|McNemar|statistical(?:ly)? significan", body, re.I):
        flags.append(f"- 検定・区間の記述が無いのに「significant(ly)」を {len(sig)} 回使っている。検定を書くか、substantially・数値に言い換える")
    # コーパスのほぼ全論文にある節（ACL の Limitations、ICML の Impact Statement、ICLR の Reproducibility Statement）が無い
    for sec, lab_ in (("limitations", "Limitations"), ("impact", "Impact Statement / Ethics"),
                      ("reproducibility", "Reproducibility Statement"), ("llm_usage", "LLM 利用の開示")):
        ref = st.get("section_words", {}).get(sec)
        if full and ref and ref["n"] / st["n_papers"] >= 0.8 and sec not in m["sections"]:
            flags.append(f"- {lab_} の節が無い（コーパスでは {round(100 * ref['n'] / st['n_papers'])}% が持つ。学会の規定で必須かどうかを profile.md で確かめる）")
    long_s = [s for s in m["sentences"] if len(words(s)) > 45]
    if long_s:
        flags.append(f"- 45 語を超える文：{len(long_s)} 文（最初の例：{long_s[0][:120]}…）")
    starts = collections.Counter(s.split()[0] for s in m["sentences"] if s.split())
    for w, c in starts.most_common(3):
        if len(m["sentences"]) >= 20 and c / len(m["sentences"]) > 0.12:
            flags.append(f"- 文頭の「{w}」が多い：{c} 文（{round(100 * c / len(m['sentences']))}%）")
    intro_secs = [s for s in secs if canon_section(s["title"]) == "introduction"]
    if intro_secs:
        f = intro_features(intro_secs[0]["paras"])
        if not f["has_contrib_statement"] and st["intro"]["has_contrib_statement_pct"] > 50:
            flags.append(f"- 序論に貢献のまとめ（contributions）が見当たらない（コーパスでは {st['intro']['has_contrib_statement_pct']}% が持つ）")
        if f["bullets"] < 2 and st["intro"]["has_bullets_pct"] > 50:
            flags.append(f"- 序論に貢献の箇条書きが無い（コーパスでは {st['intro']['has_bullets_pct']}% が箇条書き）")
    print("\n## 語彙・文の注意\n")
    print("\n".join(flags) if flags else "- 目立つ問題なし")


WORD_FLAGS = [  # コーパスの頻度と関係なく、学術文で避けたいもの
    (r"\b(a lot of|lots of|huge|tremendous|super)\b", "口語的な語"),
    (r"\b(don't|can't|won't|isn't|aren't|doesn't|it's)\b", "短縮形"),
    (r"\b(obviously|of course|needless to say)\b", "自明さを押し付ける語"),
    (r"\b(perfect|perfectly|completely solve[sd]?)\b", "言い過ぎの可能性"),
    (r"\b(firstly|secondly|thirdly)\b", "Firstly / Secondly（コーパスでは First, / Second, が多数派）"),
    (r"\b(etc\.)", "etc.（列挙を閉じる方が明確）"),
    (r"\bby a (large|huge|significant) margin\b", "by a large margin（最高評価論文では少数派。差は数値で示す）"),
    (r"\b(In|Following|Unlike|As in|see) \((?:[A-Z][A-Za-z\-]+(?: et al\.)?,? \d{4}[a-z]?(?:; )?)+\)", "括弧の引用を名詞として使っている（著者・年の引用なら \\citet{} で \"Author et al. (2024)\" にする）"),
]


# ---------------------------------------------------------------------------
# families：働き（move）ごとの言い回しを、論文単位の件数で数える
# ---------------------------------------------------------------------------
FAMILIES = {
    "提案の導入": {
        "In this paper, we": r"\bIn this paper, we\b", "In this work, we": r"\bIn this work, we\b",
        "We present": r"(^|\. )We present\b", "We propose": r"(^|\. )We propose\b",
        "We introduce": r"(^|\. )We introduce\b", "This paper (verb)": r"(^|\. )This (paper|work) (presents|proposes|introduces|studies|addresses|investigates)\b",
        "Here, we": r"(^|\. )Here,? we\b", "we take a step": r"\bwe take a (first )?step\b",
    },
    "課題・gap": {
        "However, (these|existing|such|current) ...": r"\bHowever, (these|existing|such|current|prior|most)\b",
        "remain(s) (challenging|an open|unclear|underexplored)": r"\bremains? (challenging|an open|unclear|under-?explored|elusive|difficult|limited)",
        "suffer(s) from": r"\bsuffers? from\b", "struggle(s) (to|with)": r"\bstruggles? (to|with)\b",
        "fail(s) to": r"\bfails? to\b", "(is|are) limited (to|by|in)": r"\b(is|are) limited (to|by|in)\b",
        "(largely) overlooked / unexplored": r"\b(largely |often |been )?(overlooked|unexplored|underexplored|neglected)\b",
        "it is unclear (whether|how)": r"\bit (is|remains) (unclear|not clear) (whether|how|if|what)\b",
        "a key challenge / bottleneck": r"\b(a|the) (key|main|major|central|fundamental) (challenge|bottleneck|limitation|obstacle)\b",
        "rely (heavily) on": r"\brel(y|ies) (heavily |primarily |solely )?on\b",
    },
    "洞察・観察": {
        "Our key (insight|idea|observation)": r"\b[Oo]ur key (insight|idea|observation)\b",
        "The key (insight|idea) (is|of)": r"\b[Tt]he key (insight|idea|observation) (is|of|behind)\b",
        "We observe that": r"\b[Ww]e (observe|notice) that\b", "We find that": r"\b[Ww]e (find|found) that\b",
        "We show that": r"\b[Ww]e show that\b", "we argue that": r"\b[Ww]e argue that\b",
        "we hypothesize that": r"\b[Ww]e hypothesi[sz]e that\b", "Interestingly,": r"\bInterestingly,",
        "Surprisingly,": r"\bSurprisingly,", "Intuitively,": r"\bIntuitively,",
        "This (observation|insight) (motivates|suggests|leads)": r"\b[Tt]his (observation|insight|finding|analysis) (motivates|suggests|leads|implies|reveals)\b",
    },
    "手法への橋渡し": {
        "To this end,": r"\bTo this end,", "To address (this|these)": r"\bTo address (this|these|the)\b",
        "To (tackle|overcome|mitigate|alleviate|bridge)": r"\bTo (tackle|overcome|mitigate|alleviate|bridge|resolve|remedy)\b",
        "Inspired by": r"\bInspired by\b", "Motivated by": r"\bMotivated by\b",
        "Building (on|upon)": r"\bBuilding (on|upon)\b", "Based on this (observation|insight)": r"\bBased on (this|these) (observation|insight|finding|analysis)",
        "Instead,": r"\bInstead,", "In contrast,": r"\bIn contrast,", "Unlike": r"\bUnlike\b",
    },
    "詳細化": {
        "Specifically,": r"\bSpecifically,", "Concretely,": r"\bConcretely,", "In particular,": r"\bIn particular,",
        "More specifically,": r"\bMore specifically,", "Formally,": r"\bFormally,", "In practice,": r"\bIn practice,",
        "Note that": r"\bNote that\b", "i.e.,": r"\bi\.e\.,", "e.g.,": r"\be\.g\.,",
    },
    "結果の主張": {
        "achieve(s) state-of-the-art": r"\bachiev\w* (new )?state-of-the-art\b", "outperform(s)": r"\boutperform",
        "consistently (outperforms|improves)": r"\bconsistently (outperform|improv|surpass)",
        "by a (large|significant|clear|wide) margin": r"\bby a (large|significant|clear|wide|substantial) margin\b",
        "on par with / comparable to": r"\b(on par with|comparable to|competitive with)\b",
        "N× faster / fewer": r"\d+(\.\d+)?\s?(×|x)\s(faster|fewer|less|smaller|speed)",
        "% (relative) improvement / reduction": r"\d+(\.\d+)?\s?%\s(relative\s)?(improvement|reduction|gain|lower|higher|fewer)",
        "Extensive experiments (show|demonstrate)": r"\bExtensive experiments (show|demonstrate|on|across)\b",
        "demonstrate(s) the effectiveness": r"\bdemonstrat\w+ the (effectiveness|superiority|efficacy)\b",
    },
    "貢献の導入": {
        "(Our|The) (main )?contributions are": r"\b(Our|The) (main |key |primary )?contributions (are|of this|can be|include)\b",
        "In summary, (our|we)": r"\bIn summary, (our|we|the)\b", "To summarize,": r"\bTo summari[sz]e,",
        "contributions (are|can be) summarized as follows": r"\bsummari[sz]ed as follows\b",
        "threefold / three-fold": r"\b(three|two|four)-?fold\b",
    },
    "結論": {
        "We (have )?(presented|introduced|proposed)": r"\b[Ww]e (have )?(presented|introduced|proposed|developed)\b",
        "This paper (presents|introduces)": r"\bThis (paper|work) (presents|introduces|proposes|presented)\b",
        "We believe": r"\b[Ww]e believe\b", "We hope": r"\b[Ww]e hope\b",
        "future work": r"\bfuture (work|research|direction)", "Limitations": r"\b[Ll]imitations?\b",
        "One limitation / A limitation": r"\b(One|A|The main|A key) limitation\b",
    },
    "図表の参照": {
        "as shown in Fig.": r"\b[Aa]s (shown|illustrated|depicted) in (Fig|Figure)", "(see Fig.)": r"\(see (Fig|Figure)",
        "Fig. N shows / illustrates": r"\b(Fig\.|Figure) ?\d+[a-z]?\)? (shows|illustrates|presents|compares|visualizes|depicts)",
        "as shown in Tab.": r"\b[Aa]s (shown|reported|listed|summarized) in (Tab|Table)",
        "Tab. N (shows|reports|summarizes)": r"\b(Tab\.|Table) ?\d+ (shows|reports|summarizes|presents|compares|lists)",
        "in the supplementary": r"\b(in|see) (the )?(supplementary|supplemental|appendix|Supp)",
    },
}


def cmd_families(a):
    corp = Path(a.corpus)
    files = sorted((corp / "json").glob("*.json"))
    df = collections.defaultdict(collections.Counter)      # family -> variant -> 論文数
    sec_df = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    runin = collections.Counter()
    bullets_first = collections.Counter()
    n = 0
    for f in files:
        d = json.load(open(f, encoding="utf-8"))
        labeled = label_sections(d["sections"])
        if sum(len(p.split()) for s, _ in labeled for p in s["paras"]) < 1500:
            continue
        n += 1
        seen, seen_sec, seen_run, seen_b = set(), set(), set(), set()
        for s, lab in labeled:
            for p in s["paras"]:
                p = scrub(p)
                if not p or ACK_RE.match(p):
                    continue
                m = re.match(r"^([A-Z][A-Za-z0-9\-]*(?: [A-Za-z0-9\-&/]+){0,5})\. [A-Z(]", p)
                if m and not re.match(r"^(We|The|This|Our|In|It|As|For|To|A|An|These|Here|Note|Fig|Table|Tab|Eq|Sec)\b", m.group(1)):
                    seen_run.add(m.group(1).lower())
                for b in re.findall(r"[•●▪◦]\s*([A-Z][a-z]+(?: [a-z\-]+)?)", p) + re.findall(r"^[-–]\s([A-Z][a-z]+(?: [a-z\-]+)?)", p):
                    seen_b.add(b)
                for fam, vs in FAMILIES.items():
                    for v, pat in vs.items():
                        if re.search(pat, p):
                            seen.add((fam, v))
                            seen_sec.add((fam, v, lab))
        for fam, v in seen:
            df[fam][v] += 1
        for fam, v, lab in seen_sec:
            sec_df[fam][v][lab] += 1
        runin.update(seen_run)
        bullets_first.update(seen_b)
    out = {"n_papers": n,
           "families": {fam: [{"variant": v, "papers": c, "pct": round(100 * c / n, 1),
                               "by_section": dict(sec_df[fam][v].most_common(4))}
                              for v, c in sorted(cnt.items(), key=lambda t: -t[1])]
                        for fam, cnt in df.items()},
           "runin_heads": runin.most_common(60),
           "contribution_bullet_first_words": bullets_first.most_common(25)}
    json.dump(out, open(a.o, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{n} 本 → {a.o}")


# ---------------------------------------------------------------------------
# search
# ---------------------------------------------------------------------------
def cmd_search(a):
    corp = Path(a.corpus)
    pat = re.compile(a.pattern, re.I)
    n = 0
    for f in sorted((corp / "json").glob("*.json")):
        d = json.load(open(f, encoding="utf-8"))
        for s in d["sections"]:
            for p in s["paras"]:
                for sent in split_sentences(p):
                    if pat.search(sent):
                        print(f"[{d['decision']}] {d['title'][:50]} §{s['num']} {s['title'][:30]}\n    {sent[:300]}\n")
                        n += 1
                        if n >= a.n:
                            return


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("list"); p.add_argument("--venue", required=True, choices=sorted(VENUES))
    p.add_argument("--decisions", default=""); p.add_argument("-o", required=True)
    p.add_argument("--track", default="", help="track で絞る（NeurIPS：Conference / Datasets_and_Benchmarks_Track / Position_Paper_Track。カンマ区切り）")
    p.set_defaults(f=cmd_list)
    p = sp.add_parser("fetch"); p.add_argument("papers", nargs="+"); p.add_argument("--out", required=True)
    p.add_argument("--oral", default="all"); p.add_argument("--highlight", default="0"); p.add_argument("--spotlight", default="0")
    p.add_argument("--award", default="0", help="受賞論文（ACL など、区分が award の学会）の本数。all で全部")
    p.add_argument("--poster", default="0", help="通常の採択論文の本数（最高評価が少ない学会で、標準の型を測るために足す。IJCAI）")
    p.add_argument("--seed", type=int, default=0); p.add_argument("--sleep", type=float, default=1.0)
    p.add_argument("--workers", type=int, default=4, help="同時に取得する本数（相手のサーバーに負担をかけないよう 4 程度まで）")
    p.add_argument("--check", default="", help="採択版の書式の点検（aaai / kdd / pakdd / colt：arXiv の版から採択版の書式のものだけを残す）")
    p.add_argument("--keep-pdf", action="store_true"); p.set_defaults(f=cmd_fetch)
    p = sp.add_parser("arxiv", help="名簿から選んだ論文の arXiv の版を探す（AAAI）")
    p.add_argument("papers", nargs="+"); p.add_argument("-o", required=True)
    p.add_argument("--award", default="all"); p.add_argument("--oral", default="0")
    p.add_argument("--poster", default="0", help="通常の採択論文から無作為に探す本数（KDD のように Oral の区分が無い学会）")
    p.add_argument("--seed", type=int, default=0); p.set_defaults(f=cmd_arxiv)
    p = sp.add_parser("stats"); p.add_argument("corpus"); p.add_argument("-o", required=True)
    p.add_argument("--min-df-frac", type=float, default=0.06)
    p.add_argument("--venue-name", default="", help="stats.json に書く学会名（例: 'ICCV 2025 (Oral + Highlight)'）")
    p.add_argument("--abstracts", default="", help="abstracts の出力（同梱すると check が要旨の語を比べる）")
    p.add_argument("--families", default="", help="families の出力（同梱する）")
    p.set_defaults(f=cmd_stats)
    p = sp.add_parser("families"); p.add_argument("corpus"); p.add_argument("-o", required=True); p.set_defaults(f=cmd_families)
    p = sp.add_parser("abstracts"); p.add_argument("--venue", required=True, nargs="+", choices=sorted(VENUES))
    p.add_argument("--exclude-title-prefix", default="", help="このタイトルの接頭辞の論文を比較から外す（例：'Position:'）")
    p.add_argument("--track", default="", help="track で絞る（ICLR：Conference で TMLR・Blog Posts を外す。カンマ区切り）")
    p.add_argument("-o", required=True); p.set_defaults(f=cmd_abstracts)
    p = sp.add_parser("check"); p.add_argument("draft"); p.add_argument("--stats", required=True); p.set_defaults(f=cmd_check)
    p = sp.add_parser("search"); p.add_argument("corpus"); p.add_argument("pattern"); p.add_argument("-n", type=int, default=10)
    p.set_defaults(f=cmd_search)
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    a.f(a)


if __name__ == "__main__":
    main()
