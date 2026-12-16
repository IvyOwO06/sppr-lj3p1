from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import engine, Base
from routes.players import router as player_router
from routes.scores import router as score_router
from routes.auth import router as auth_router

import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://samdelhaye.nl", "https://www.samdelhaye.nl"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "ok", "service": "sppr"}


app.include_router(auth_router)
app.include_router(player_router)
app.include_router(score_router)