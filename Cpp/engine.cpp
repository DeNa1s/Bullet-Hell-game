#include <cmath>
#include <vector>

// Python читает те же четыре поля в том же порядке.
struct Bullet {
    float x, y, vx, vy;
};

std::vector<Bullet> bullets;
const float PI = 3.14159265f;
const int bossX = 270, bossY = 175;

void shoot(float angle, float speed) {
    float vx = speed * std::cos(angle);
    float vy = speed * std::sin(angle);
    bullets.push_back({bossX, bossY, vx, vy});
}

// Каждые 1200 шагов (20 секунд) начинается новая атака.
void attack(int tick, float playerX, float playerY) {
    int phase = (tick / 1200) % 3;
    // Каждую минуту пули ускоряются, но только первые пять раз.
    int level = tick / 3600;
    if (level > 5) level = 5;
    float bonus = level * 0.2f;
    int delay = phase == 0 ? 48 : 30;
    if (tick % delay != 0) return;

    int rays = 14 + 2 * phase;
    float rotation = phase == 0 ? 0.1f : (tick % 3600) * 0.006f;
    for (int i = 0; i < rays; ++i) {
        float angle = rotation + 2 * PI * i / rays;
        shoot(angle, 2.4f + bonus);
    }

    if (phase == 2) {
        float aim = std::atan2(playerY - bossY, playerX - bossX);
        shoot(aim, 4.0f + bonus);
    }
}

// Экспортируем функции с короткими именами для ctypes.
extern "C" {
    __declspec(dllexport) void reset() {
        bullets.clear();
    }

    __declspec(dllexport) int step(int tick, float x, float y, int shield) {
        attack(tick, x, y);
        int hit = 0;
        // Идём с конца, чтобы после удаления не пропустить соседнюю пулю.
        for (int i = int(bullets.size()) - 1; i >= 0; --i) {
            Bullet& b = bullets[i];
            b.x += b.vx;
            b.y += b.vy;
            bool outside = b.x < -5 || b.x > 545 || b.y < 95 || b.y > 675;

            float dx = b.x - x;
            float dy = b.y - y;
            // Радиусы пули и ядра корабля равны 5 пикселям.
            bool contact = dx*dx + dy*dy <= 10*10;
            if (contact && !shield) hit = 1;
            if (outside || contact) bullets.erase(bullets.begin() + i);
        }
        return hit;
    }

    __declspec(dllexport) int count() {
        return int(bullets.size());
    }

    __declspec(dllexport) const Bullet* data() {
        return bullets.data();
    }
}
