from fastapi import FastAPI
from app.api import sessions


app = FastAPI(title="Transport Weight Control MVP")

app.include_router(sessions.router)
