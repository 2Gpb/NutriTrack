from dataclasses import dataclass

@dataclass
class UserProgress:
    logged_water_ml: int = 0
    logged_calories: float = 0.0
    burned_calories: float = 0.0