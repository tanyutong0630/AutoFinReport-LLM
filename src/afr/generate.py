import json, yaml
from jinja2 import Template

def _load_yaml(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def generate_mdna(facts_json: dict, features: dict, config_path: str = "configs/pipeline.yaml"):
    cfg = _load_yaml(config_path)
    prompts = _load_yaml(cfg["generation"]["prompt_set"])
    template_path = cfg["generation"]["template"]
    with open(template_path, "r", encoding="utf-8") as f:
        template = Template(f.read())

    # Offline, rule-based pseudo-generation using facts + features
    overview = (
        f"{facts_json['company']} reported revenues of ${_fmt(find_fact(facts_json,'Revenues'))} "
        f"with gross profit of ${_fmt(features['gross_profit'])}. "
        f"Operating margin reached {features['margins']['operating_margin']:.1%}. (F001)"
    )
    operating_results = (
        "Revenue growth was primarily driven by core product performance and stable demand. "
        "Cost discipline improved year over year, supporting profitability. (F001, F002, F003)"
    )
    liquidity = "Liquidity remains adequate with positive operating cash contributions and manageable payables."
    risks = "Key risks include demand volatility, supply disruptions, and regulatory changes."

    draft = template.render(
        overview=overview,
        operating_results=operating_results,
        liquidity=liquidity,
        risks=risks,
        disclaimer="This MD&A is AI-assisted and subject to human review."
    )
    return {"mdna_markdown": draft, "facts_json": json.dumps(facts_json)}

def find_fact(facts_json, name):
    for f in facts_json.get("facts", []):
        if f["name"] == name:
            return f["value"]
    return 0.0

def _fmt(x):
    return f"{x:,.0f}"
