# edu_tools.py
def safe_float(value):
    try:
        return float(value)
    except Exception:
        return 0.0
