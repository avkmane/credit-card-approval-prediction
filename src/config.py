from pathlib import Path

# Project root folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Project directories
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = PROJECT_ROOT / "models"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"

# Create folders if they don't exist
for folder in [DATA_DIR, MODELS_DIR, OUTPUTS_DIR]:
    folder.mkdir(parents=True, exist_ok=True)