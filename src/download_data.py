import kagglehub
from pathlib import Path
from src.config import DATA_DIR

def download_dataset() -> Path:
    path = kagglehub.dataset_download("rikdifos/credit-card-approval-prediction")
    print("Downloaded dataset path:", path)
    return Path(path)

if __name__ == "__main__":
    download_dataset()