def numeric_crosscheck(generated: str) -> dict:
    # Very simple rule check stub
    flags = []
    if "billion" in generated.lower():
        flags.append("suspicious_scale_reference")
    return {"flags": flags, "passed": len(flags)==0}
