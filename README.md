# CropGuard: AI Crop Disease Diagnosis and Advisory System

**Student:** Md. Abid Hasan — BSc in Software Engineering (Data Science Major), Daffodil International University  
**Supervisor:** [To be added]  
**Timeline:** 8 Weeks (56 Active Days + 4-Day Buffer)

## Overview

CropGuard is a mobile-friendly web application (PWA) that helps farmers and students diagnose crop leaf diseases from smartphone photos. Given a leaf image, CropGuard validates photo quality, rejects non-leaf/out-of-distribution inputs, predicts the disease with calibrated confidence, estimates lesion severity (Low/Medium/High), displays a Grad-CAM heatmap, and provides cited Bangla or English treatment advice with voice playback ("Listen in Bangla") and multi-day plant progress tracking.

## Project Scope

- **Primary Crop:** Rice (trained and evaluated across Bangladeshi field datasets).
- **Secondary Crop:** Tomato (from PlantDoc and PlantVillage to demonstrate multi-crop support and lab-to-field generalization).
- **Evaluation:** Cross-domain generalization, background-removal ablation, calibration (ECE), severity MAE, RAGAS + manual Bangla audit, guardrail rejection rate, and a held-out field set of 300–500 self-collected photos.

## System Architecture

`React PWA (Client-side Compression)` → `PHP REST API (JWT, PDO, Uploads)` → `FastAPI ML & RAG Service (OpenCV, ONNX Runtime, Grad-CAM, BGE-M3 + FAISS/Chroma, TTS)`  
- **Database:** MySQL (via XAMPP/phpMyAdmin locally; containerized in Docker Compose for deployment).
- **Model Training:** Google Colab (PyTorch → exported to ONNX for <500 ms CPU inference).

## Repository Structure

- `docs/` — Scope lock, dataset license logs, API contracts, and report drafts.
- `ml/` — Colab preprocessing/training notebooks, unified class maps, and ONNX export artifacts.
- `rag/` — Curated Bangla/English agricultural extension documents and vector indexing scripts.
- `services/fastapi_ml/` — OpenCV quality/non-leaf gate, ONNX inference, calibration, Grad-CAM, severity, RAG, and TTS endpoints.
- `services/php_api/` — JWT auth, upload validation, plant/scan CRUD, and cURL bridge to FastAPI.
- `services/database/` — MySQL schema and seed/migration scripts.
- `frontend/` — React PWA interface with Bangla/English toggle, voice playback, and severity trend charts.

## Branching Workflow

- `main` — Stable, presentation-ready releases.
- `develop` — Integration branch for weekly milestones.
- `feat/*` — Feature branches (`feat/ml-pipeline`, `feat/fastapi-service`, `feat/rag-advisor`, `feat/php-api`, `feat/react-pwa`, `feat/docker-ci`).

## Responsible-Use Notice

CropGuard is a decision-support tool and does not replace a certified agricultural officer. It must not provide unverified AI-generated chemical dosages; pesticide guidance must quote retrieved extension text verbatim or refer users to the product label or Upazila Agriculture Officer.
