import json, os, yaml
from pathlib import Path

def tag_and_export(facts_json: dict, draft: dict, out_dir: Path, config_path: str = "configs/pipeline.yaml"):
    with open(config_path,"r",encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    with open(cfg["tagging"]["schema"],"r",encoding="utf-8") as f:
        schema = json.load(f)

    # Very light "tagging": verify required elements exist in facts
    required = list(schema["elements"].keys())
    present = [f["name"] for f in facts_json.get("facts",[])]
    missing = [r for r in required if r not in present]

    out_dir.mkdir(parents=True, exist_ok=True)
    md_path = out_dir / "mdna_draft.md"
    json_path = out_dir / "facts_tagged.json"
    with open(md_path,"w",encoding="utf-8") as f:
        f.write(draft["mdna_markdown"])
    with open(json_path,"w",encoding="utf-8") as f:
        json.dump({"facts": facts_json["facts"], "missing_required": missing}, f, indent=2)

    return {"md": str(md_path), "json": str(json_path), "missing_required": missing}
