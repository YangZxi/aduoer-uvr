#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Stage immutable GitHub Release assets without checking weights into Git."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil


def main():
    root = Path(__file__).resolve().parents[1]
    configurations = json.loads((root / "models" / "catalog.json").read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--tag", help="Release tag (defaults to 0.1.0 when no models are specified)")
    parser.add_argument("--model", action="append", choices=configurations)
    args = parser.parse_args()
    if args.model and not args.tag:
        parser.error("--model requires an explicit --tag")

    tag = args.tag or "0.1.0"
    releases = {path.stem: path for path in (root / "models" / "releases").glob("*.json")}
    if tag in releases:
        published = json.loads(releases[tag].read_text())
        identifiers = [model["id"] for model in published["models"]]
        if args.model and sorted(args.model) != sorted(identifiers):
            parser.error(f"{tag} is pinned to: {', '.join(identifiers)}")
    else:
        if not args.model:
            parser.error("a new release tag requires at least one --model")
        identifiers = args.model
        if len(set(identifiers)) != len(identifiers):
            parser.error("specify each model only once")

    args.output.mkdir(parents=True, exist_ok=False)
    base = f"https://github.com/YangZxi/aduoer-uvr/releases/download/{tag}"
    catalog = {"schemaVersion": 1, "release": tag, "baseURL": base, "models": []}
    for identifier in identifiers:
        package = args.model_dir / configurations[identifier]["package"]
        model = {"id": identifier, "version": tag, "packageName": package.name, "files": []}
        for relative, suffix in [("Manifest.json", "manifest.json"),
                                 ("Data/com.apple.CoreML/model.mlmodel", "model.mlmodel"),
                                 ("Data/com.apple.CoreML/weights/weight.bin", "weights.bin")]:
            source = package / relative
            asset = f"{package.stem}-{suffix}"
            shutil.copyfile(source, args.output / asset)
            model["files"].append({"path": relative, "asset": asset,
                                   "bytes": source.stat().st_size,
                                   "sha256": hashlib.sha256(source.read_bytes()).hexdigest()})
        catalog["models"].append(model)
    (args.output / "models.json").write_text(json.dumps(catalog, indent=2) + "\n")
    shutil.copyfile(root / "models" / "MODEL_NOTICES.md", args.output / "MODEL_NOTICES.md")
    print(json.dumps({"output": str(args.output), "release": tag,
                      "assetBytes": sum(p.stat().st_size for p in args.output.iterdir())}))


if __name__ == "__main__":
    main()
