"""Os fluxos da Sofia: terapia, neuro e parceiros, cada um pela porta do núcleo."""

from app.fluxos.neuro.api import Neuro
from app.fluxos.parceiros.api import Parceiros
from app.fluxos.terapia.api import Terapia
from app.nucleo import api as nucleo


def registrar() -> None:
    for fluxo in (Terapia(), Neuro(), Parceiros()):
        nucleo.registrar_fluxo(fluxo)
