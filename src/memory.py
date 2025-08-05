from multiprocessing import shared_memory
import struct

"""
struct SharedData {
    int32 ball_x;
    int32 ball_y;
    int32 ball_vx;
    int32 ball_vy;
    float64 time;
    int32 color;
    int32 pid;
}
"""


class Memory:
    def __init__(self):
        try:
            self.shm = shared_memory.SharedMemory(create=True, size=40, name="ballball")
        except FileExistsError:
            self.shm = shared_memory.SharedMemory(create=False, name="ballball")

    @property
    def position(self) -> tuple[float, float]:
        x, y = struct.unpack('ii', self.shm.buf[:8])
        return x / 100, y / 100

    @position.setter
    def position(self, value: tuple[float, float]):
        x, y = value
        x = int(x * 100)
        y = int(y * 100)
        self.shm.buf[:8] = struct.pack('ii', x, y)

    @property
    def velocity(self) -> tuple[float, float]:
        vx, vy = struct.unpack('ii', self.shm.buf[8:16])
        return vx / 100, vy / 100

    @velocity.setter
    def velocity(self, value: tuple[float, float]):
        vx, vy = value
        vx = int(vx * 100)
        vy = int(vy * 100)
        self.shm.buf[8:16] = struct.pack('ii', vx, vy)

    @property
    def time(self) -> float:
        return struct.unpack('d', self.shm.buf[16:24])[0]

    @time.setter
    def time(self, value: float):
        self.shm.buf[16:24] = struct.pack('d', value)

    @property
    def color(self) -> tuple[int, int, int]:
        return struct.unpack('iii', self.shm.buf[24:36])

    @color.setter
    def color(self, value: tuple[int, int, int]):
        self.shm.buf[24:36] = struct.pack('iii', *value)

    @property
    def pid(self) -> int:
        return struct.unpack('i', self.shm.buf[36:40])[0]

    @pid.setter
    def pid(self, value: int):
        self.shm.buf[36:40] = struct.pack('i', value)