from fastapi import FastAPI
from api.routes.routes import temperatura_router

app = FastAPI()

#crear una categoria visual de la api con docs
app.include_router(temperatura_router, tags=["conversiones de temperatura"])

if __name__ == "__main__":
    import uvicorn #fastapi necesita como webserv
    uvicorn.run(app, host="127.0.0.1", port=8000)#agarra el ip previo

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)