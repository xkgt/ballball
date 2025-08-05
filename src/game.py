from window import SCREEN_WIDTH, SCREEN_HEIGHT
import random

# 游戏常量
GRAVITY = 1000.0  # 重力加速度 (像素/秒²)
RADIUS = 30  # 球的半径
FPS = 60  # 帧率


class Game:
    def __init__(self):
        # 初始位置在屏幕中央
        self.pos = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        # 初始速度：水平方向随机，垂直方向为零
        self.vel = (random.uniform(-300, 300), 0)  # 提高初始速度

        # 随机颜色 (RGB)
        self.color = (
            random.randint(150, 255),
            random.randint(150, 255),
            random.randint(150, 255)
        )

    def update(self, dt):
        self.vel = (self.vel[0], self.vel[1] + GRAVITY * dt)
        self.pos = (self.pos[0] + self.vel[0] * dt, self.pos[1] + self.vel[1] * dt)

        if self.pos[0] < RADIUS:
            self.pos = (RADIUS, self.pos[1])
            self.random_velocity()
            self.random_random_color()
        elif self.pos[0] > SCREEN_WIDTH - RADIUS:
            self.pos = (SCREEN_WIDTH - RADIUS, self.pos[1])
            self.random_velocity()
            self.random_random_color()
        if self.pos[1] < RADIUS:
            self.pos = (self.pos[0], RADIUS)
            self.vel = (self.vel[0], -self.vel[1] * 0.9)
            self.random_random_color()
        elif self.pos[1] > SCREEN_HEIGHT - RADIUS:  # 向下
            self.pos = (self.pos[0], SCREEN_HEIGHT - RADIUS)
            if random.random() < 0.7:
                self.random_velocity(True)
            else:
                self.vel = (self.vel[0], random.randint(500, 2000))
            self.random_random_color()

    def random_random_color(self):
        if random.random() < 0.3:
            self.color = (
                random.randint(150, 255),
                random.randint(150, 255),
                random.randint(150, 255)
            )

    def random_velocity(self, h=False):
        if h:  # 垂直方向随机
            self.vel = (self.vel[0] * random.uniform(0.5, 1.6), self.vel[1] * -random.uniform(0.5, 1.6))
        else:  # 水平方向随机
            self.vel = (self.vel[0] * -random.uniform(0.5, 1.6), self.vel[1] * random.uniform(0.5, 1.6))
        if abs(self.vel[0]) > 3000:
            self.vel = (self.vel[0] * random.uniform(0.2, 0.8), self.vel[1])
        if abs(self.vel[1]) > 3000:
            self.vel = (self.vel[0] * random.uniform(0.5, 0.9), self.vel[1])

        if abs(self.vel[0]) < 300:  # 补偿
            if random.random() < 0.3:
                self.vel = (self.vel[0] * random.uniform(1.2, 1.5), self.vel[1])
        if abs(self.vel[1]) < 300:
            if random.random() < 0.3:
                self.vel = (self.vel[0], self.vel[1] * random.uniform(1.2, 1.5))
