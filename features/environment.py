"""Make project source available to the BDD runner."""
import sys
from pathlib import Path

def before_all(context):
    root = str(Path(__file__).resolve().parents[1])
    if root not in sys.path:
        sys.path.insert(0, root)
