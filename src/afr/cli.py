from typer import Typer, Option
from rich import print
from pathlib import Path
import json
from .ingest import load_trial_balance, load_facts
from .features import compute_features
from .generate import generate_mdna
from .tagging import tag_and_export
from .audit import write_audit_log

app = Typer(help="AutoFinReport-LLM CLI")

@app.command()
def demo(input: str = Option(..., help="Path to trial_balance.csv"),
         out: str = Option("artifacts/demo", help="Output directory"),
         facts: str = Option("data/sample/facts.json", help="Facts JSON"),
         config: str = Option("configs/pipeline.yaml", help="Pipeline config path")):
    outp = Path(out); outp.mkdir(parents=True, exist_ok=True)
    tb = load_trial_balance(input)
    facts_json = load_facts(facts)
    feats = compute_features(tb)
    mdna = generate_mdna(facts_json, feats)
    outputs = tag_and_export(facts_json, mdna, outp)
    write_audit_log(outp, {"input": input, "facts": facts, "outputs": outputs})
    print(f"[bold green]Done.[/bold green] Artifacts in {outp}")

if __name__ == "__main__":
    app()
