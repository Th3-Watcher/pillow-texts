"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """You put your phone on the nightstand and me under your head, so who is really the priority here. Think about it. Goodnight."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
