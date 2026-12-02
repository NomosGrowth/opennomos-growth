#!/usr/bin/env python3
"""Compatibility wrapper for skills/opennomos-playbook/scripts/render_preview.py."""
from __future__ import annotations

import runpy
import sys
from pathlib import Path

TARGET = Path(__file__).resolve().parents[1] / "skills" / "opennomos-playbook" / "scripts" / "render_preview.py"
sys.path.insert(0, str(TARGET.parent))
runpy.run_path(str(TARGET), run_name="__main__")
