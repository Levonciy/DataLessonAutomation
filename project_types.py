"""## Типы, необходимые для работы с `урокцифры` для получения сертификата
"""

import datetime
from pydantic import BaseModel


class StartInfo(BaseModel):
    token: str
    cookies: dict
    
class SessionInfo(BaseModel):
    id: int
    id_lesson: int
    id_user: int
    id_trainer: int
    session_id: str
    code: str
    type: str
    id_region: int
    id_city: int
    grades: list
    score: int
    time_spent: None
    challenge_level: str
    challenge_type: str
    attempts_num: int
    additional_info: None
    passed: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    id_country: int
    first_task: int
    grade: int
    achievements: list
    not_from_russia: int