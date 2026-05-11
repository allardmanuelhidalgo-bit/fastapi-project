from pydantic import BaseModel, condecimal
from typing import Optional #cuando vienen campos nulos agregue algo para q el resultado sea simetrico
from datetime import datetime

class ConversionTemperaturaSchema(BaseModel):
    id: Optional[int] = None
    temperatura_original: Optional[condecimal(decimal_places=2)] = None
    resultado: Optional[condecimal(decimal_places=2)] = None
    tipo: Optional[str] = None
    created_at: Optional[datetime] = None

    #para utilizar orm para crud
    class Config:
        from_attributes = True