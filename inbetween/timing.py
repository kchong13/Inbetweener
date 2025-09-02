from pathlib import Path
from pydantic import BaseModel, Field
from typing import List
import json

class PanelTiming(BaseModel):
    panel_id: int
    start: int
    end: int
    keys: List[int] = Field(min_items=2, max_items=2)
    inbetweens: int | str = "auto"
    ease: str = "linear"
    smear: bool = False

class ShotTiming(BaseModel):
    fps: int = 24
    panels: List[PanelTiming]

def load_timing(path: Path) -> ShotTiming:
    data = json.loads(Path(path).read_text())
    return ShotTiming(**data)
