
def analyze_context(lines):
    out = []
    seen_decode = False

    for i, l in enumerate(lines):
        if "base64" in l:
            seen_decode = True
        if seen_decode and ("exec" in l or "eval" in l):
            out.append(("CONTEXT","HIGH",f"decode -> exec at line {i+1}"))
            seen_decode = False

    return out
