import os
import time

from memory import Memory
from game import Game, RADIUS
from window import Window
from util import lock_file, is_pid_alive


def set_logic(memory: Memory) -> bool:
    with lock_file() as lock:
        pid = lock.readline().strip()
        print("Last Logic PID:", pid, memory.pid)
        if pid and is_pid_alive(int(pid)) and int(pid) == memory.pid:
            print("Last Logic Alive")
            return False
        else:
            print("New Logic")
            lock.seek(0)
            lock.write(str(os.getpid()))
            lock.truncate()
            memory.pid = os.getpid()
        return True


def check_logic_alive(memory: Memory) -> bool:
    return time.time() - memory.time < 0.1


def main():
    print("PID:", os.getpid())
    memory = Memory()
    window = Window()
    is_logic = set_logic(memory)
    game = Game()
    print("Logic:", is_logic)

    def tick(dt):
        nonlocal is_logic
        if is_logic:
            game.update(dt)
            memory.position = game.pos
            memory.velocity = game.vel
            memory.color = game.color
            memory.time = time.time()
        else:
            game.pos = memory.position
            game.vel = memory.velocity
            game.color = memory.color
            # 检查逻辑进程是否存活
            if not check_logic_alive(memory):
                # 死了就抢
                is_logic = set_logic(memory)
                if is_logic:
                    # 抢到就准备游 戏，下一轮更新
                    memory.time = time.time()
        window.update(game.pos, RADIUS, game.color)
    window.mainloop(tick)


if __name__ == "__main__":
    main()
