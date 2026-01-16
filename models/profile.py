from dataclasses import dataclass
from typing import Optional

@dataclass(slots=True)
class UserProfile:
    weight: float
    height: int
    age: int
    activity_minutes: int
    city: str
    water_goal_ml: Optional[int] = None
    calorie_goal: Optional[int] = None