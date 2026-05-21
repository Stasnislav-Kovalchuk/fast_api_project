from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from api import views
from database_handler import engine, metadata, database

metadata.create_all(engine)

app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Hello World"}


@app.on_event("startup")
async def startup():
    await database.connect()


@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()


app.include_router(views.router, prefix="/posts", tags=["posts"])
