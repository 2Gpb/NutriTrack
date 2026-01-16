from typing import Optional

from models.profile import UserProfile
from models.progress import UserProgress


class MemoryUserStorage:
    def __init__(self) -> None:
        self._profiles: dict[int, UserProfile] = {}
        self._progress: dict[int, UserProgress] = {}

    def get_profile(self, user_id: int) -> Optional[UserProfile]:
        return self._profiles.get(user_id)

    def save_profile(self, user_id: int, profile: UserProfile) -> None:
        self._profiles[user_id] = profile

    def get_progress(self, user_id: int) -> UserProgress:
        if user_id not in self._progress:
            self._progress[user_id] = UserProgress()
        return self._progress[user_id]

    def reset_progress(self, user_id: int) -> None:
        self._progress[user_id] = UserProgress()

    def add_water(self, user_id: int, ml: int) -> int:
        p = self.get_progress(user_id)
        p.logged_water_ml += ml
        return p.logged_water_ml

    def add_calories(self, user_id: int, kcal: float) -> float:
        p = self.get_progress(user_id)
        p.logged_calories += kcal
        return p.logged_calories

    def add_burned(self, user_id: int, kcal: float) -> float:
        p = self.get_progress(user_id)
        p.burned_calories += kcal
        return p.burned_calories