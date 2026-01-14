#the first thing we make is the base model. ده الهيكل الأساسي لأي سكيما
from pydantic import BaseModel
from typing import Optional

class ProcessRequest(BaseModel):
    field_id: str
    chunk_size: Optional[int] = 100
    overlap_size: Optional[int] = 10
    do_reset: Optional[int] = 0