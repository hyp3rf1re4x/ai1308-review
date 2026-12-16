THRESHOLD = 0.5

def predict(scores):
    """Nhãn có điểm cao nhất trong dict {nhãn: điểm}."""
    if max(scores, key=scores.get) < THRESHOLD:
        print("unknown")
