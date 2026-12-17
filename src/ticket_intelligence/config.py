"""Central configuration helpers."""
from pathlib import Path
import os

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / os.getenv("DATA_DIR", "data")
MODEL_DIR = PROJECT_ROOT / os.getenv("MODEL_DIR", "artifacts/models")
VECTOR_INDEX_DIR = PROJECT_ROOT / os.getenv("VECTOR_INDEX_DIR", "artifacts/vector_index")
