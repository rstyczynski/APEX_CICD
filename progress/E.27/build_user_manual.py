"""Rebuild the shared Foundation lesson and both sprint entry points."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parents[1] / 'E.27.1/build_user_manual.py'))
