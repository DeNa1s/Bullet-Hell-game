from array import array
from math import sin, pi
from pathlib import Path
import pygame as pg
from game import Game, FPS
from view import View

RECORD = Path(__file__).with_name("record.txt")


def read_record():
    try:
        return int(RECORD.read_text())
    except (OSError, ValueError):
        return 0


def beep(frequency):
    # Короткий затухающий сигнал без внешнего звукового файла.
    if pg.mixer.get_init():
        samples = array("h")
        for i in range(2205):
            wave = sin(2 * pi * frequency * i / 22050)
            samples.append(int(5000 * wave * (1 - i / 2205)))
        pg.mixer.Sound(buffer=samples).play()


def main():
    pg.mixer.pre_init(22050, -16, 1)
    pg.init()
    view = View()
    clock = pg.time.Clock()
    best = read_record()
    game = Game()
    game.state = "menu"

    elapsed = 0.0
    while True:
        # Время в долях шага. При задержке кадра догоняем таймер.
        elapsed += clock.tick(FPS) * FPS / 1000
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                return
            if event.type == pg.WINDOWFOCUSLOST and game.state == "play":
                game.state = "pause"
            if event.type != pg.KEYDOWN:
                continue
            if event.key == pg.K_r or (event.key == pg.K_RETURN and game.state == "menu"):
                game = Game()
                beep(660)
            if event.key == pg.K_ESCAPE:
                if game.state == "play":
                    game.state = "pause"
                elif game.state == "pause":
                    game.state = "play"

        while elapsed >= 1:
            elapsed -= 1
            if game.state != "play":
                continue
            keys = pg.key.get_pressed()
            dx = (keys[pg.K_d] or keys[pg.K_RIGHT]) - (keys[pg.K_a] or keys[pg.K_LEFT])
            dy = (keys[pg.K_s] or keys[pg.K_DOWN]) - (keys[pg.K_w] or keys[pg.K_UP])
            lives = game.lives
            game.update(dx, dy, keys[pg.K_LSHIFT] or keys[pg.K_RSHIFT])
            if game.lives < lives:
                beep(160)
            if game.state == "lost" and game.score() > best:
                best = game.score()
                try:
                    RECORD.write_text(str(best))
                except OSError:
                    print("Не удалось сохранить рекорд. Проверьте права на папку.")

        view.draw(game, best)



if __name__ == "__main__":
    main()


