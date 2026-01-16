from models.profile import UserProfile
from storage.user_storage import MemoryUserStorage


class ProfileService:
    def __init__(self, storage: MemoryUserStorage) -> None:
        self._storage = storage

    def save_user_profile(self, user_id: int, data: dict) -> None:
        profile = UserProfile(
            weight=data["weight"],
            height=data["height"],
            age=data["age"],
            city=data["city"],
            activity_minutes=data["activity_minutes"],
        )

        self._storage.save_profile(user_id, profile)

    def get_user_profile(self, user_id: int) -> UserProfile:
        return self._storage.get_profile(user_id)