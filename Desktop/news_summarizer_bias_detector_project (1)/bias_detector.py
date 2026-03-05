import re

left_keywords = [
    "progressive","equality","climate justice","social reform",
    "environmental protection","workers rights","welfare"
]

right_keywords = [
    "traditional values","national security","tax cuts",
    "free market","border security","economic freedom"
]

def detect_bias(text):

    words = text.lower().split()

    left_keywords = ["inequality","climate","regulation","corporations","progressive"]
    right_keywords = ["free market","tax cuts","government overreach","economic freedom"]

    left_count = 0
    right_count = 0

    for word in words:
        if word in left_keywords:
            left_count += 1
        elif word in right_keywords:
            right_count += 1


    # ---------- ADD YOUR CODE HERE ----------

    left_score = left_count
    right_score = right_count
    neutral_score = max(1, len(words) - (left_count + right_count))

    total = left_score + right_score + neutral_score

    left_percent = round((left_score / total) * 100)
    right_percent = round((right_score / total) * 100)
    neutral_percent = round((neutral_score / total) * 100)


    # ---------- DETERMINE TYPE ----------

    if left_percent > right_percent and left_percent > neutral_percent:
        bias_type = "Left-Leaning"
    elif right_percent > left_percent and right_percent > neutral_percent:
        bias_type = "Right-Leaning"
    else:
        bias_type = "Neutral"


    return {
        "type": bias_type,
        "left": left_percent,
        "right": right_percent,
        "neutral": neutral_percent
    }