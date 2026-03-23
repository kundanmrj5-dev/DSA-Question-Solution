# ============================================================
# Q27. Determine Season from Month Number
# March–May: Spring | June–Aug: Summer
# Sep–Nov: Autumn  | Dec–Feb: Winter
# Input: 6  Output: Season: Summer
# ============================================================

def get_season(month):
    if not (1 <= month <= 12):
        return "Invalid Month Entered"
    if month in [3, 4, 5]:
        return "Spring"
    elif month in [6, 7, 8]:
        return "Summer"
    elif month in [9, 10, 11]:
        return "Autumn"
    else:  # 12, 1, 2
        return "Winter"

# Tests
for month in [6, 1, 3, 9, 12, 0, 13]:
    season = get_season(month)
    if "Invalid" in season:
        print(f"Month {month}: {season}")
    else:
        print(f"Month {month}: Season: {season}")
