from datetime import datetime

print("Cine Shot Planner")
print("-" * 40)

scene = input("Scene title: ").strip() or "Untitled Scene"
location = input("Location: ").strip() or "Unknown"
time_of_day = input("Time of day (Day/Night): ").strip() or "Day"

shots = [
    "Wide shot",
    "Medium shot",
    "Close-up",
    "Over-the-shoulder",
    "Insert shot"
]

print("\nGenerated Shot List")
print("-" * 40)
print(f"Scene: {scene}")
print(f"Location: {location}")
print(f"Time: {time_of_day}")
print(f"Created: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")

for index, shot in enumerate(shots, start=1):
    print(f"{index}. {shot}")

print("\nTip: Replace these placeholder shots with your actual storyboard plan.")
