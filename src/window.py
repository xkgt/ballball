import pyglet
from pyglet import shapes

from util import resource_path

_window = pyglet.window.Window(500, 500,
                               vsync=False,
                               resizable=True,
                               caption="球球",
                               )
_window.set_icon(pyglet.image.load(resource_path("icon.jpg")))
pyglet.gl.glClearColor(1, 1, 1, 1)
# 屏幕尺寸常量
SCREEN_WIDTH = _window.screen.width
SCREEN_HEIGHT = _window.screen.height


class Window:
    def __init__(self):
        _window.event(self.update)

    def update(self, ball_pos, ball_radius, color):
        # 清除窗口
        _window.clear()
        # 计算相对位置
        win_x, win_y = _window.get_location()
        rel_pos = (ball_pos[0] - win_x, _window.height - (ball_pos[1] - win_y))
        circle = shapes.Circle(rel_pos[0], rel_pos[1], ball_radius, color=color)
        circle.draw()

    def mainloop(self, tick_func):
        from game import FPS
        pyglet.clock.schedule_interval(tick_func, 1 / FPS)
        pyglet.app.run()