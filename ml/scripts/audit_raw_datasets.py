import json
from collections import defaultdict
from pathlib import Path

from PIL import Image

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
RAW_ROOT = Path("raw_data/rice")
OUTPUT_LOG = Path("ml/data_logs/rice_raw_audit.json")


def audit_dataset(dataset_dir: Path) -> dict:
    class_counts = defaultdict(int)
    corrupted = []
    extensions = defaultdict(int)
    total_valid = 0

    for file_path in dataset_dir.rglob("*"):
        if not file_path.is_file():
            continue
        ext = file_path.suffix.lower()
        if ext not in IMAGE_EXTS:
            continue

        # Use immediate parent folder as raw class label
        raw_label = file_path.parent.name
        try:
            with Image.open(file_path) as img:
                img.verify()
            class_counts[raw_label] += 1
            extensions[ext] += 1
            total_valid += 1
        except Exception as exc:
            corrupted.append({"file": str(file_path), "error": str(exc)})

    return {
        "total_valid_images": total_valid,
        "num_raw_folders": len(class_counts),
        "raw_class_counts": dict(sorted(class_counts.items())),
        "extensions": dict(extensions),
        "corrupted_count": len(corrupted),
        "corrupted_samples": corrupted[:10],
    }


def main():
    if not RAW_ROOT.exists():
        raise FileNotFoundError(f"Directory not found: {RAW_ROOT.resolve()}")

    report = {}
    grand_total = 0

    for subdir in sorted(p for p in RAW_ROOT.iterdir() if p.is_dir()):
        stats = audit_dataset(subdir)
        report[subdir.name] = stats
        grand_total += stats["total_valid_images"]
        print(
            f"[OK] {subdir.name}: {stats['total_valid_images']} valid images | "
            f"{stats['num_raw_folders']} folders | {stats['corrupted_count']} corrupted"
        )

    OUTPUT_LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_LOG, "w", encoding="utf-8") as f:
        json.dump(
            {"grand_total_rice_images": grand_total, "datasets": report},
            f,
            indent=2,
            ensure_ascii=False,
        )

    print(f"\nAudit saved to {OUTPUT_LOG} (Grand total: {grand_total} images)")


if __name__ == "__main__":
    main()
