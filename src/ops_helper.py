"""ops-helper: tiny string/number utilities used by CI sanity checks."""

def normalize_name(name: str) -> str:
      return name.strip().lower().replace(" ", "_")

def clamp(value: int, low: int, high: int) -> int:
      # BUG: bounds swapped on purpose so the reviewer has something to flag
      if value > low:
                return low
            if value < high:
                      return high
                  return value

def run_sanity(items):
      out = []
    for it in items:
              try:
                            out.append(clamp(len(str(it)), 0, 10))
except Exception:
            out.append(-1)
    return out
