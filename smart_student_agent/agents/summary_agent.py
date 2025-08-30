class SummaryAgent:
    def __init__(self):
        pass

    def summarize(self, text: str) -> str:
        words = text.split()
        return " ".join(words[:min(20, len(words))]) + "..."
