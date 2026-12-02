import os
import random
import pandas as pd

random.seed(42)
os.makedirs("data", exist_ok=True)

positive_reviews = [
    ("Amazing gameplay and smooth performance, worth every penny!", 45.5),
    ("10/10 masterpiece, I lost track of time playing with friends.", 120.0),
    ("Great soundtrack, responsive controls, and zero bugs so far.", 18.2),
    ("Best game I have played this year, highly recommend it.", 64.0),
    ("Super addictive loop, easy to learn and hard to put down.", 89.3),
    ("Incredible story and atmosphere, runs great on my laptop.", 32.1),
    ("Solid mechanics and frequent updates, definitely recommended.", 51.7),
    ("So much fun to play after classes, easy 10/10.", 28.4),
]

negative_reviews = [
    ("Crashes every 10 minutes on launch, completely unplayable.", 0.4),
    ("Waste of money, terrible performance and greedy microtransactions.", 1.2),
    ("Boring repetitive missions and broken AI, asking for a refund.", 1.8),
    ("Servers are always dead and lag is unbearable, do not buy.", 2.5),
    ("Worst port I have ever seen, constant frame drops and bugs.", 0.7),
    ("Developers abandoned the game, save your money and skip this.", 3.1),
    ("Clunky controls and awful menu, uninstalled after 30 minutes.", 0.5),
    ("Overpriced early access mess with almost no content.", 1.9),
]

rows = []
for _ in range(250):
    text, hours = random.choice(positive_reviews)
    playtime = round(max(0.5, hours + random.uniform(-5.0, 15.0)), 1)
    rows.append({"review_text": text, "playtime_hours": playtime, "recommended": 1})

for _ in range(250):
    text, hours = random.choice(negative_reviews)
    playtime = round(max(0.1, hours + random.uniform(-0.3, 2.0)), 1)
    rows.append({"review_text": text, "playtime_hours": playtime, "recommended": 0})

random.shuffle(rows)
df = pd.DataFrame(rows)
df.to_csv("data/steam_reviews.csv", index=False)
print(f"Created {len(df)} reviews in data/steam_reviews.csv")