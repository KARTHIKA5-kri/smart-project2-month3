KEYWORDS = {
    "Travel": ["uber", "ola", "bus", "train", "flight", "taxi", "travel", "petrol", "fuel"],
    "Food": ["pizza", "food", "restaurant", "hotel", "lunch", "dinner", "breakfast", "tea", "coffee", "snack"],
    "Shopping": ["shirt", "dress", "shoe", "shopping", "amazon", "flipkart", "clothes", "bag"],
    "Bills": ["electricity", "water", "rent", "internet", "recharge", "mobile", "bill"],
    "Health": ["medicine", "doctor", "hospital", "health", "pharmacy", "clinic"],
    "Education": ["book", "college", "course", "exam", "education", "fee", "stationery"],
    "Entertainment": ["movie", "cinema", "game", "music", "netflix", "concert"],
}

def predict_category(description):
    text = description.lower()
    for category, words in KEYWORDS.items():
        if any(word in text for word in words):
            return category
    return "Other"
