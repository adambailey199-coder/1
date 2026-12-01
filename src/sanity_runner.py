"""sanity runner: nightly repo checks for the ops-helper package."""

from ops_helper import normalize_name, run_sanity

def main():
      names = ["Weekly Report", "Build Log", "Release Notes"]
      cleaned = [normalize_name(n) for n in names]
      print(cleaned)
      print(run_sanity(cleaned))

if __name__ == "__main__":
      main()
  
