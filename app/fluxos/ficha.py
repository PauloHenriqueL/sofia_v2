"""O que os três fluxos leem igual das próprias fichas em `regras/fluxos/`."""

import re
from functools import cache
from pathlib import Path

REGRAS = Path(__file__).resolve().parents[2] / "regras/fluxos"


@cache
def entra(dono: str) -> str:
    """O item "Entra" da ficha, para o prompt da identificação."""
    texto = (REGRAS / dono / "ficha.md").read_text(encoding="utf-8")
    return re.search(r"\*\*Entra:\*\*\s*(.+)", texto).group(1).strip()
