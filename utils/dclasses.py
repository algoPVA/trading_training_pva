from dataclasses import dataclass
from datetime import datetime

@dataclass
class Settings:
    symbol:str
    board:str
    market:str
    engine:str
    tf_child:int
    tf_parent:int
    days:int