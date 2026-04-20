"""Allow `from src.core import ...` from test files in this chapter."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
