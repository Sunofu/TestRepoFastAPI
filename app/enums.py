from enum import Enum

class GroundsTypeEnum(str, Enum):
    volleyball = "volleyball"
    basketball = "basketball"
    football = "football"
    tennis = "tennis"


class LocationEnum(str, Enum):
    minsk = "minsk"
    grodno = "grodno"
    vitebsk = "vitebsk"
    brest = "brest"
    mogilev = "mogilev"
