"""Правила раунда. Один вызов update соответствует 1/60 секунды."""
from engine import lib

FPS = 60
PHASE = 20 * FPS


class Game:
    def __init__(self):
        lib.reset()
        self.x, self.y = 270, 570
        self.lives = 3
        self.tick = 0
        self.shield = 0
        self.state = "play"

    def score(self):
        return self.tick // 6  # 10 очков за секунду

    def update(self, dx, dy, slow):
        if self.state != "play":
            return

        speed = 2 if slow else 4
        if dx and dy:
            speed /= 2 ** 0.5  # По диагонали скорость та же.

        self.x = max(15, min(525, self.x + dx * speed))
        self.y = max(115, min(655, self.y + dy * speed))

        hit = lib.step(self.tick, self.x, self.y, self.shield)
        if hit:
            self.lives -= 1
            self.shield = 90
        elif self.shield > 0:
            self.shield -= 1

        self.tick += 1
        if self.lives == 0:
            self.state = "lost"


