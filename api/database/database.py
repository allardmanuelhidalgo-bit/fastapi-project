import os
#traer variables de sistema operativo

from sqlalchemy import create_engine, MetaData, Table

DATABASE_URL = os.getenv("DATABASEURL", 'postgresql://postgres:Admin123@localhost:5432/conversiones')

#conexion
engine =create_engine(DATABASE_URL, echo=True) #en produccion se cambia a false

#metadata tabla, todas las columnas de la db y su estructura de datos

metadata = MetaData()

#llama tablas a mostrar, ct conversiones tabla
ct =Table('conversiones', metadata, autoload_with=engine) #no se cierra sesión, se muestra data en tiempo real
