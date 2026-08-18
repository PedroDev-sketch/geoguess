class GameSession:
    def __init__(self):
        self.correct = 0
        self.total = 0
        self.streak = 0

    def record(self, is_correct: bool):
        self.total += 1
        self.streak = self.streak + 1 if is_correct else 0
        if is_correct:
            self.correct += 1