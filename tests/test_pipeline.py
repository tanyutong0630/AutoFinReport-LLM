from pathlib import Path
from afr.cli import demo

def test_demo(tmp_path: Path):
    out = tmp_path / "artifacts"
    demo.callback = None  # appease typer
    # Use sample data paths
    demo(input="data/sample/trial_balance.csv", out=str(out), facts="data/sample/facts.json")
    assert (out / "mdna_draft.md").exists()
    assert (out / "facts_tagged.json").exists()
