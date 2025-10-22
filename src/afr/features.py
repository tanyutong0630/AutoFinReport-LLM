import pandas as pd

def compute_features(tb: pd.DataFrame) -> dict:
    rev = float(tb.loc[tb['account']=="Revenue","amount"].sum())
    cogs = float(tb.loc[tb['account']=="COGS","amount"].sum())
    opex = float(tb.loc[tb['account']=="Operating Expenses","amount"].sum())
    gross_profit = rev - cogs
    op_income = gross_profit - opex
    margins = {
        "gross_margin": gross_profit / rev if rev else 0.0,
        "operating_margin": op_income / rev if rev else 0.0,
    }
    return {"gross_profit": gross_profit, "operating_income": op_income, "margins": margins}
