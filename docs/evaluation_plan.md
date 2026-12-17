# Evaluation Plan

## Classification
Use a stratified split where appropriate. Report macro-F1, per-class precision/recall, confusion matrix, and error analysis. Compare simple baselines before selecting a final model.

## Resolution-time regression
Only proceed with reliable created/resolved timestamps. Define target in a documented unit, remove invalid/negative durations, use a time-aware split where appropriate, and report MAE plus median absolute error. Prevent target leakage.

## Retrieval
Create a manually reviewed query set. Report Recall@K, MRR, and nDCG. Check duplicate/self-retrieval and relevance by ticket category.

## RAG
Review correctness, groundedness, completeness, relevance, source support, refusal/fallback quality, and unsafe or unsupported claims. Use human review.

## System
Test request validation, missing model artifacts, provider failures, latency, logging, and privacy controls. Do not publish metrics until experiments have actually been run.
