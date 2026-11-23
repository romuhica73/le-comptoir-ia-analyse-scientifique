"""Registre des quatre modeles retenus. Inference non integree en v0.1."""
from dataclasses import dataclass


@dataclass(frozen=True)
class ModelInfo:
    name: str
    role: str
    hugging_face: str
    licence: str
    status: str = "A integrer"


MODELS = (
    ModelInfo("Time-RCD", "Detection d'anomalies temporelles", "https://huggingface.co/thu-sail-lab/Time-RCD", "Apache-2.0"),
    ModelInfo("Granite TinyTimeMixer", "Prevision de series temporelles", "https://huggingface.co/ibm-granite/granite-timeseries-ttm-r2", "Apache-2.0"),
    ModelInfo("MOMENT-1 Small", "Reconstruction et analyse de signaux", "https://huggingface.co/AutonLab/MOMENT-1-small", "MIT"),
    ModelInfo("TabICLv2", "Classification ou regression tabulaire", "https://huggingface.co/jingang/TabICL", "BSD-3-Clause"),
)
