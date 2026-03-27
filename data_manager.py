import json
import os

SAVE_FILE = "kana_save.json"

def load_data():
    if not os.path.exists(SAVE_FILE):
        return {
            "stats": {},
            "active_session": None
        }
    with open(SAVE_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {
                "stats": {},
                "active_session": None
            }

def save_data(data):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def update_stat(data, character, is_correct):
    if character not in data["stats"]:
        data["stats"][character] = {"correct": 0, "total": 0}
    
    data["stats"][character]["total"] += 1
    if is_correct:
        data["stats"][character]["correct"] += 1

def get_winrate(data, character):
    if character not in data["stats"]:
        return "New (0/0)"
    
    stats = data["stats"][character]
    if stats["total"] == 0:
        return "0%"
        
    pct = (stats["correct"] / stats["total"]) * 100
    return f"{pct:.0f}% ({stats['correct']}/{stats['total']})"

def set_active_session(data, deck_name, remaining_chars):
    data["active_session"] = {
        "deck_name": deck_name,
        "remaining": remaining_chars
    }

def clear_active_session(data):
    data["active_session"] = None

def get_active_session(data):
    return data.get("active_session")
