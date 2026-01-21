def analyze_manifest(text):
    out = []
    if "android.permission.SEND_SMS" in text:
        out.append(("APK","MEDIUM","SEND_SMS permission"))
    if "exported=\"true\"" in text:
        out.append(("APK","LOW","Exported component"))
    return out
