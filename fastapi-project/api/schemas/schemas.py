from pydantic import BaseModel
from typing import Optional #cuando vienen campos nulos agregue algo para q el resultado sea simetrico
from datetime import datetime

class ConversionTemperaturaSchema(BaseModel):
    id: Optional[int] = None
    temperatura_original: Optional[float] = None
    resultado: Optional[float] = None
    tipo: Optional[str] = None
    created_at: Optional[datetime] = None

    #para utilizar orm para crud
    class Config:
        from_attributes = True