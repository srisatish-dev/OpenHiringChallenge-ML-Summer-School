challenge_id = 62
completion_rate = 100.0
challenge_name = "ML Summer School"
is_active = True
notes = None

raw_score = "88"
numeric_score = int(raw_score)
weighted_score = float(numeric_score) * 1.05

print("challenge_id:", challenge_id, type(challenge_id).__name__)
print("completion_rate:", completion_rate, type(completion_rate).__name__)
print("challenge_name:", challenge_name, type(challenge_name).__name__)
print("is_active:", is_active, type(is_active).__name__)
print("notes:", notes, type(notes).__name__)
print("weighted_score:", round(weighted_score, 2), type(weighted_score).__name__)
