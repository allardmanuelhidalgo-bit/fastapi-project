from fastapi import APIRouter, HTTPException
from sqlalchemy import select, insert, update, delete
from sqlalchemy.engine import Result
from api.database.database import engine, ct 
from api.schemas.schemas import ConversionTemperaturaSchema
from typing import List

#router exclusivo para las rutas de conversion de temperatura
temperatura_router = APIRouter()

#ruta para obtener data (get), se crear ruta /api/ para evitar cambios pruebas futuro
@temperatura_router.get("/api/conversiones/temperatura", response_model=List[ConversionTemperaturaSchema])#read
def get_conversion_temperatura():
    try:
        with engine.connect() as connection:
            query = select(ct)
            result: Result = connection.execute(query)
            resultados = []
            for row in result:
                row_dict = dict(zip(result.keys(), row))
                # Convertir strings de latin-1 a UTF-8 correctamente
                for key, value in row_dict.items():
                    if isinstance(value, str):
                        # Intenta decodificar si es latin-1
                        try:
                            row_dict[key] = value.encode('latin-1').decode('utf-8')
                        except:
                            row_dict[key] = value
                resultados.append(ConversionTemperaturaSchema(**row_dict))
            return resultados
    except Exception as e:
        print(f"Error inesperado: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Error al consultar la base de datos: {str(e)}")
    
@temperatura_router.get("/api/conversiones/temperatura/{conversion_id}", response_model=ConversionTemperaturaSchema)
def get_ConvTemp(conversion_id):
    try:
        with engine.connect() as connection:
            query = select(ct).where(ct.c.id == conversion_id)
            result: Result = connection.execute(query)
            connection.commit()
            row = result.fetchone()

            if row is None:
                raise HTTPException(status_code=404, detail="Error: Registro no encontrado")
            
            # Se transforma para colocar el valor en el select de la vista
            convType = ''
            if row.tipo == "Fahrenheit to Celsius":
                convType = "C"
            elif row.tipo == "Celsius to Fahrenheit":
                convType = "F"
            else:
                convType = ''  

            # Devuelve los valores de la fila como un diccionario
            return {
                "id": row.id,
                "temperatura_original": row.temperatura_original,
                "resultado": row.resultado,
                "tipo": row.tipo,
                "created_at": row.created_at
            }
    except Exception as e:
        print(f"Hubo un error inesperado. Detalles: {e}")
        raise HTTPException(status_code=500, detail="Error al consultar la base de datos")


@temperatura_router.post("/api/conversiones/temperatura", response_model=ConversionTemperaturaSchema) #post / create
def post_conversion_temperatura(conversion:ConversionTemperaturaSchema):
    try:
        with engine.connect() as connection:
            #query = select(ct)
            stmt=insert(ct).values(temperatura_original=conversion.temperatura_original, resultado= conversion.resultado, tipo=conversion.tipo)
            result: Result = connection.execute(stmt)
            connection.commit()
            conversion.id = result.inserted_primary_key[0] #asume q el id es autoincrementable
            return conversion
            #result: Result = connection.execute(query)
            #resultados = [ConversionTemperaturaSchema(**dict(zip(result.keys(), row)))for row in result]
            #return resultados
    except Exception as e:
        print(f"Error inesperado:{e}")
        raise HTTPException(status_code=500, detail="Error al insertar en la base de datos")
    


@temperatura_router.put("/api/conversiones/temperatura/{conversion_id}", response_model=ConversionTemperaturaSchema) #put /update

def put_conversion_temperatura(conversion_id: int, conversion:ConversionTemperaturaSchema):
    try:
        with engine.connect() as connection:
            #query = select(ct)
            stmt=update(ct).where(ct.c.id==conversion_id).values(temperatura_original=conversion.temperatura_original, resultado= conversion.resultado, tipo=conversion.tipo)
            #stmt=insert(ct).values(temperatura_original=conversion.temperatura_original, resultado= conversion.resultado, tipo=conversion.tipo)
            result: Result = connection.execute(stmt)
            connection.commit()
            if result.rowcount==0:
                raise HTTPException(status_code=404,detail="Registro no Encontrado")
            return conversion
            #result: Result = connection.execute(query)
            #resultados = [ConversionTemperaturaSchema(**dict(zip(result.keys(), row)))for row in result]
            #return resultados
    except Exception as e:
        print(f"Error inesperado:{e}")
        raise HTTPException(status_code=500, detail="Error al Actualizar en la base de datos")
    


@temperatura_router.delete("/api/conversiones/temperatura/{conversion_id}") #delete /delete

def delete_conversion_temperatura(conversion_id: int):
    try:
        with engine.connect() as connection:
            #query = select(ct)
            stmt=delete(ct).where(ct.c.id==conversion_id)
            #stmt=update(ct).where(ct.c.id==conversion_id).values(temperatura_original=conversion.temperatura_original, resultado= conversion.resultado, tipo=conversion.tipo)
            #stmt=insert(ct).values(temperatura_original=conversion.temperatura_original, resultado= conversion.resultado, tipo=conversion.tipo)
            result: Result = connection.execute(stmt)
            connection.commit()
            if result.rowcount==0:
                raise HTTPException(status_code=404,detail="Registro no Encontrado")
            return {"message":"Este registro fue eliminado correctamente"}
            #result: Result = connection.execute(query)
            #resultados = [ConversionTemperaturaSchema(**dict(zip(result.keys(), row)))for row in result]
            #return resultados
    except Exception as e:
        print(f"Error inesperado:{e}")
        raise HTTPException(status_code=500, detail="Error al Eliminar en la base de datos")