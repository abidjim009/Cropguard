# CropGuard Scope Lock

This scope lock fixes CropGuard's feature boundaries for the full eight-week implementation period.

## Primary Crop (Core Focus)

Rice, supported by six Bangladeshi field datasets:

- `RiceLeafDisease-BD5`
- `RiceLeafDiseaseBD`
- `RiceLeafBD`
- `RiceyLeafDisease`
- `BanglaRiceLeaf`
- `Dhan-Shomadhan`

## Secondary Crop (Multi-Crop Proof)

Tomato, sourced from `PlantDoc` and `PlantVillage` to demonstrate multi-crop capability and lab-to-field generalization.

## Held-Out Field Evaluation Set

- Collect 300–500 self-collected smartphone photos, never used in training, verified by an agriculture officer, teacher, or farmer.
- Photograph 3–5 real plants (potted tomato or local rice plots) every 2–3 days starting in Weeks 1–2 for authentic treatment-progress tracking.

## Core In-Scope Features (Must Ship)

- Curated multi-source dataset split by source to prevent leakage, with distinct diseases kept separate (for example, Narrow Brown Spot separate from Brown Spot).
- Training and comparison of at least five models: SVM/Random Forest baseline, custom small CNN, MobileNetV3, EfficientNet-B0, ResNet50, and ViT-small or ConvNeXt-tiny.
- Best model selected by cross-domain macro-F1 under 500 ms CPU inference latency, exported to ONNX (optionally INT8 quantized), and served via ONNX Runtime.
- OpenCV photo-quality gate (Laplacian blur, brightness, and leaf coverage), plus a leaf-vs.-non-leaf guardrail (green ratio plus binary classifier) and energy/entropy out-of-distribution (OOD) rejection for soil, hands, or unsupported crops.
- Top-3 diagnosis with temperature-scaling calibration and an abstain ("retake photo") threshold.
- Grad-CAM visual heatmap overlay and lesion-area severity score (Low, Medium, High), validated against approximately 50 manually annotated images.
- Bilingual (Bangla/English) RAG advisor using multilingual embeddings (for example, BGE-M3) and FAISS/Chroma with citations and strict pesticide-dosage rules: quote dosages verbatim from retrieved extension text or refer to the label/Upazila Agriculture Officer.
- "Listen in Bangla" voice playback via Web Speech API with a FastAPI server-side TTS fallback (`gTTS` or `edge-tts`).
- Full-stack web app: React installable PWA (with client-side approximately 1024 px image compression), PHP REST API (XAMPP, JWT, PDO, cURL bridge), MySQL (`users`, `plants`, `scans`, `predictions`, `advice`, `feedback`, `model_versions`), FastAPI ML/RAG service, and final Docker Compose containerization.
- Per-plant scan history, severity trend chart, and follow-up advice rules (continue, change treatment, or consult expert).

## Stretch Goals (Only if Core Schedule Permits)

- Top-two model ensemble.
- Diagnosis confirm/correct user feedback loop.
- Optional weather-aware spraying tip (Open-Meteo using stored plant latitude/longitude).
- Additional crops beyond Rice and Tomato.

## Explicitly Out of Scope

- Native Android/iOS apps (covered by the installable PWA).
- Unverified AI-generated chemical dosages.
- Replacing certified agricultural officers.
