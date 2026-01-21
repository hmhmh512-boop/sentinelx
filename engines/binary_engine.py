from utils.entropy import entropy

def analyze_binary(data):
    if entropy(data) > 7.5:
        return [("BINARY","MEDIUM","High entropy binary")]
    return []
