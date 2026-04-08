from pydantic import BaseModel

# ---------------- USER ----------------
class UserCreate(BaseModel):
    email: str
    password: str


# ---------------- TASK ----------------
class TaskCreate(BaseModel):
    title: str
    description: str


class TaskUpdate(BaseModel):
    title: str
    description: str


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    user_id: int

    class Config:
        from_attributes = True