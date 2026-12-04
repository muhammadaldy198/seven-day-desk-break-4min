#!/usr/bin/env python3
"""Write the seven-day desk-break plan to /output/entry.txt."""
import os

# One self-contained routine per day; E and B are defined in the plan itself.
PLAN = """7-Day Desk-Break Plan: 4:00 a Day, No Equipment
Stable chair, feet flat, sit tall. Gentle only; never pull, bounce or hold breath. Stop for pain, dizziness, numbness, tingling. E=eyes far 20s+10 blinks. B=breathe in4/out6 x6, jaw loose. 4:00 incl. transitions.
Mon 10:30 after focus: E; slide chin back 8x3s; ear-shoulder 30s/side, shoulder down; shrug-drop x8; B.
Tue 14:30 after lunch: E; pinch blades 8x3s; rolls back x10; arms wide, thumbs back 30s x2; B.
Wed 13:30 before calls: E; slide chin back 8x3s; seated twist, hips forward, 30s/side; round/arch x8; B.
Thu 16:00 after typing: E; pinch blades 8x3s; palm up, fingers ease down 25s/hand; palm down, same; spreads x10; B.
Fri 11:00 before meeting: E; slide chin back 8x3s; stand holding desk, march 60s; calf raises x15; B.
Sat 10:00 slow start: E; pinch blades 8x3s; side bend 30s/side; sit-to-stand x6; reach up 30s; B.
Sun 17:00 shutdown: E; slide chin back 8x3s; ear-shoulder 20s/side; arms wide, thumbs back 30s; twist 20s/side; B.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
