from src.download_data import download_dataset

def main():
    dataset_path = download_dataset()
    print("Dataset path:", dataset_path)

    files = sorted([p.name for p in dataset_path.glob("*")])
    print("\nFiles found:")
    for f in files:
        print(" -", f)

if __name__ == "__main__":
    main()