import pandas as pd
import json
from pydantic import BaseModel, Field

class Fact(BaseModel):
    id: str
    name: str
    value: float
    unit: str = Field(default="USD")

def load_trial_balance(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    assert {"account","amount"}.issubset(df.columns), "trial_balance must have account,amount"
    return df

def load_facts(path: str):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    _ = [Fact(**fact) for fact in data.get("facts", [])]
    return data
