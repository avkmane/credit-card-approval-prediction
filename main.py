print("main.py started...")

try:
    from src.download_data import download_dataset
    print("Imported download_dataset ✅")
except Exception as e:
    print("Import error ❌:", e)
    raise

if __name__ == "__main__":
    print("Calling download_dataset()...")
    path = download_dataset()
    print("Dataset downloaded to:", path)
    print("Project setup complete ✅")