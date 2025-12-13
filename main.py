import json
from datetime import datetime
import os

class Workout:
    def __init__(self, type, duration, intensity, notes):
        self.type = type
        self.duration = duration
        self.intensity = intensity
        self.notes = notes
        self.date = datetime.now().isoformat()

    def to_dict(self):
        return {"type": self.type, "duration": self.duration, "intensity": self.intensity, "notes": self.notes, "date": self.date}


class WorkoutRepository:
    FILE = "./workouts.json"

    @staticmethod
    def load_data():
        if not os.path.exists(WorkoutRepository.FILE):
            return []
        with open(WorkoutRepository.FILE, "r") as f:
            return json.load(f)

    @staticmethod
    def save(workout):
        data = WorkoutRepository.load_data()
        data.append(workout.to_dict())
        with open(WorkoutRepository.FILE, "w") as f:
            json.dump(data, f, indent=4)

    @staticmethod
    def get_all():
        return WorkoutRepository.load_data()


def add_workout(type, duration, intensity, notes):
    if not type or not duration or not intensity:
        print("Please fill all required fields.")
        return

    workout = Workout(type, duration, intensity, notes)
    WorkoutRepository.save(workout)
    print("Workout Saved!")

add_workout("Running", "1 hour", "Moderate", "Felt Good")
add_workout("Lifting", "1 hour", "", "")
add_workout("MMA", "1 hour", "Intense", "Great sparring session!")