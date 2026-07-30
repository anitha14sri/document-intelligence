# Document Intelligence System — Roadmap

An end-to-end pipeline: scanned document → OCR → classify → embed → hybrid search.

## Phase 1 — Setup
- [x] Download dataset (Tobacco3482)
- [x] Sample it (40 images x 10 classes)
- [x] Create venv
- [ ] Install OCR + ML tools

## Phase 2 — OCR (extract text from images)
- [ ] Extract text from one image with OCR
- [ ] Run OCR on all sample images, save text
- [ ] Check OCR quality, handle bad cases

## Phase 3 — Classification (predict document type)
- [ ] Turn text into features
- [ ] Train a classifier
- [ ] Evaluate (accuracy, precision, recall)

## Phase 4 — Embeddings + Search
- [ ] Convert text into vectors (embeddings)
- [ ] Set up OpenSearch, store text + vectors
- [ ] Keyword search (exact matching)
- [ ] Semantic search (meaning-based)
- [ ] Hybrid search (combine both)

## Phase 5 — Serve it
- [ ] FastAPI endpoint
- [ ] Streamlit demo UI

## Phase 6 — Polish (resume-ready)
- [ ] Tests
- [ ] README + architecture diagram
- [ ] Clean structure + requirements.txt
- [ ] Push to GitHub + write resume bullets
