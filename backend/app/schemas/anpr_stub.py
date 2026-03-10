import random

REGIONS = ["77", "99", "178", "50"]


def fake_recognize_plate() -> str:
    letters = "ABEKMHOPCTYX"
    plate = (
        random.choice(letters) +
        f"{random.randint(100,999)}" +
        random.choice(letters) * 2 +
        random.choice(REGIONS)
    )
    return plate
