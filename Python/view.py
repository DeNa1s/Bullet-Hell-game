"""Вся графика рисуется простыми фигурами Pygame."""
import pygame as pg
import engine
from game import PHASE, FPS

BLUE = "#50f5fc"
RED = "#ff547c"
WHITE = "#f3f5ff"
GRAY = "#9caacd"
DARK = "#10162e"
PHASES = ["КОЛЬЦА", "СПИРАЛЬ", "ПРИЦЕЛ"]


class View:
    def __init__(self):
        self.screen = pg.display.set_mode((540, 720))
        pg.display.set_caption("ORBIT  /  Выживание")
        self.fonts = {}
        for size in (15, 19, 26, 44, 68):
            self.fonts[size] = pg.font.SysFont("arial", size, bold=True)

    def text(self, message, x, y, size=19, color=WHITE):
        label = self.fonts[size].render(message, True, color)
        self.screen.blit(label, label.get_rect(center=(x, y)))

    def field(self, game):
        s = self.screen
        s.fill("#080c20")
        s.set_clip((0, 100, 540, 570))
        for i in range(95):
            x = (i * 193) % 540
            y = 100 + (i*i * 71 + game.tick // 3) % 570
            pg.draw.circle(s, "#37466b", (x, y), 1)

        # Противник и его кольцо
        pg.draw.circle(s, "#401933", (270, 175), 34)
        pg.draw.circle(s, RED, (270, 175), 29, 2)
        pg.draw.polygon(s, RED, [(270, 151), (290, 175), (270, 199), (250, 175)])
        pg.draw.circle(s, WHITE, (270, 175), 6)

        for b in engine.bullets():
            point = (int(b.x), int(b.y))
            fast = b.vx ** 2 + b.vy ** 2 > 10
            pg.draw.circle(s, "#482345", point, 8)
            pg.draw.circle(s, "#ffcb54" if fast else RED, point, 5)
            pg.draw.circle(s, WHITE, point, 2)

        # Попадания считаются только по белому центру.
        x, y = int(game.x), int(game.y)
        if game.shield:
            pg.draw.circle(s, BLUE, (x, y), 20, 2)
        if game.shield > 80:
            pg.draw.circle(s, RED, (x, y), 22 + (90-game.shield)*3, 2)
        pg.draw.polygon(s, BLUE, [(x, y-15), (x+13, y+12), (x, y+7), (x-13, y+12)])
        pg.draw.circle(s, DARK, (x, y), 7)
        pg.draw.circle(s, WHITE, (x, y), 5)
        s.set_clip(None)

    def draw(self, game, best):
        self.field(game)
        s = self.screen
        pg.draw.rect(s, DARK, (0, 0, 540, 100))
        self.text("ORBIT", 69, 32, 26, BLUE)
        minutes, seconds = divmod(game.tick // FPS, 60)
        self.text(f"{minutes:02}:{seconds:02}", 270, 32, 26)
        self.text(f"{game.score():04} очк.", 465, 32, 19)
        for i in range(3):
            color = RED if i < game.lives else "#3d4161"
            pg.draw.rect(s, color, (27+i*31, 68, 25, 8), border_radius=4)
        self.text(f"КРУГ {minutes+1}  •  {PHASES[game.tick // PHASE % 3]}", 270, 72, 15, GRAY)
        self.text(f"РЕКОРД  {best}", 465, 72, 15, GRAY)
        pg.draw.rect(s, BLUE, (0, 97, 540 * (game.tick % PHASE) // PHASE, 3))
        self.text("WASD / Стрелки     •     Shift  медленно     •     Esc  пауза", 270, 694, 15, GRAY)

        if game.state != "play":
            titles = {"menu": "ORBIT", "pause": "ПАУЗА",
                      "lost": "ПОРАЖЕНИЕ"}
            prompts = {"menu": "ENTER    ИГРАТЬ", "pause": "ESC    ПРОДОЛЖИТЬ",
                       "lost": "R    ЕЩЁ РАЗ"}
            pg.draw.rect(s, DARK, (45, 255, 450, 254), border_radius=22)
            pg.draw.rect(s, "#34416a", (45, 255, 450, 254), 2, border_radius=22)
            self.text(titles[game.state], 270, 322, 68 if game.state == "menu" else 44)
            info = f"Очки  {game.score()}    /    Рекорд  {best}"
            if game.state == "menu":
                info = "Продержись как можно дольше"
            self.text(info, 270, 381, 19, GRAY)
            pg.draw.rect(s, BLUE, (136, 425, 268, 52), border_radius=10)
            self.text(prompts[game.state], 270, 451, 19, DARK)
        pg.display.flip()

