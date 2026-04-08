from fastapi import FastAPI
from database import engine, Base
import routes.user # type: ignore
from routes.task import router as task_router
from models import User # type: ignore

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(routes.user.router)
app.include_router(task_router)

@app.get("/")
def home():
    return {"message": "Backend running clean"}