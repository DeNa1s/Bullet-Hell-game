"""Связь с C++. Здесь описаны типы аргументов и результатов."""
import ctypes as c
from pathlib import Path


class Bullet(c.Structure):
    _fields_ = [("x", c.c_float), ("y", c.c_float),
                ("vx", c.c_float), ("vy", c.c_float)]


lib = c.CDLL(str(Path(__file__).with_suffix(".dll")))
lib.reset.argtypes = []
lib.reset.restype = None
lib.step.argtypes = [c.c_int, c.c_float, c.c_float, c.c_int]
lib.step.restype = c.c_int
lib.count.argtypes = []
lib.count.restype = c.c_int
lib.data.argtypes = []
lib.data.restype = c.POINTER(Bullet)


def bullets():
    # Указатель действителен только до следующего шага или сброса.
    array = lib.data()
    for i in range(lib.count()):
        yield array[i]

