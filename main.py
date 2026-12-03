import os

PLAN = """7-Day Desk-Break Plan (5 min/day, no equipment)
Day 1 - Neck & shoulders, 10:00: chin tucks x10 (hold 3s), shoulder rolls x10 each way, ear-to-shoulder stretch 15s each side.
Day 2 - Eyes, 11:00: look 6m away 20s x3, slow blinks x10, trace a big figure-8 with eyes x3 each way.
Day 3 - Posture, 13:00: sit tall, squeeze shoulder blades 5s x8, seated spinal twist 20s each side, chest opener 20s.
Day 4 - Back, 15:00: seated cat-cow x8, reach arms up 10s, stand, gentle side bends 15s each side.
Day 5 - Hands & wrists, 10:30: wrist circles x10 each way, finger spreads x10, prayer stretch 15s, shake hands 10s.
Day 6 - Legs & hips, 14:00: seated marches x20, ankle circles x10 each way, stand, calf raises x12, hip circles x8 each way.
Day 7 - Breathing reset, 16:00: inhale 4s, hold 4s, exhale 6s x5; shoulder rolls x5; look far away 20s."""

# The gate wants 1-1000 chars and one routine per day; bail out loudly otherwise.
days = [l for l in PLAN.split("\n") if l[:4] == "Day "]
if len(days) != 7 or not 0 < len(PLAN) <= 1000:
    raise SystemExit("plan fails the gate")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PLAN + "\n")
print(PLAN)
