from contextlib import asynccontextmanager
from fastapi import FastAPI
from .db import engine, create_db_and_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.engine = engine
    create_db_and_tables()
    try:
        yield
    finally:
        app.state.engine.dispose()


app = FastAPI()
app = FastAPI(lifespan=lifespan)
