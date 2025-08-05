import msvcrt
import sys
from pathlib import Path

import psutil
from contextlib import contextmanager
from typing import TextIO, Any, Generator

LOCK_FILENAME = "lock"


@contextmanager
def lock_file() -> Generator[TextIO, Any, None]:
    """加锁(堵塞)->返回->解锁"""
    path = exe_path(LOCK_FILENAME)
    if not path.exists():
        path.touch()
    # 打开锁文件
    with open(LOCK_FILENAME, 'r+') as f:
        # 使用已有的文件锁上下文管理器获取阻塞锁
        acquire_file_lock(f)
        try:
            f.seek(0)
            yield f
        finally:
            release_file_lock(f)


def acquire_file_lock(file_obj):
    while True:
        try:
            msvcrt.locking(file_obj.fileno(), msvcrt.LK_LOCK, 1)
            break
        except OSError:
            pass


def release_file_lock(file_obj):
    try:
        msvcrt.locking(file_obj.fileno(), msvcrt.LK_UNLCK, 1)
    except OSError:
        pass


def is_pid_alive(pid: int) -> bool:
    """判断进程是否存活"""
    return psutil.pid_exists(pid)


def resource_path(relative_path):
    if hasattr(sys, 'frozen'):
        # PyInstaller打包后的路径
        base_path = sys._MEIPASS
        return str(Path(base_path) / relative_path)
    return relative_path


def exe_path(path):
    if hasattr(sys, 'frozen'):
        return Path(sys.executable).parent / path
    return Path(path)
