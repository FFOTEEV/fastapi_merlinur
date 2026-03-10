from typing import Optional

from pydantic import BaseModel


class STaskAdd(BaseModel):
    name: str
    description: Optional[str] = None


class STask(STaskAdd):
    id: int

    model_config = {
        "from_attributes": True  # обязательно для from_orm
    }

class STaskId(BaseModel):
    ok: bool = True
    task_id: int

