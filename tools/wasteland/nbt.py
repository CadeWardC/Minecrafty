"""Writes the two structure file formats: Java .nbt and Bedrock .mcstructure.
Python values map to tags: int = int, float = double, str, bool = byte, list, dict. The small classes force another type."""
import gzip, struct
class Byte(int): pass
class Short(int): pass
class Long(int): pass
class Float(float): pass
def _id(v):
    for t, i in ((bool, 1), (Byte, 1), (Short, 2), (Long, 4), (int, 3), (Float, 5), (float, 6), (str, 8), (dict, 10), (list, 9)):
        if isinstance(v, t): return i
    raise TypeError(type(v))
def _body(v, e):
    i = _id(v)
    if i in (1, 2, 3, 4, 5, 6): return struct.pack(e + " bhiqfd"[i], v)
    if i == 8: b = v.encode(); return struct.pack(e + "H", len(b)) + b
    if i == 9:
        if v and all(type(x) is int for x in v): return struct.pack(f"{e}bi{len(v)}i", 3, len(v), *v)
        return struct.pack(e + "bi", _id(v[0]) if v else 0, len(v)) + b"".join(_body(x, e) for x in v)
    return b"".join(struct.pack(e + "b", _id(x)) + _body(k, e) + _body(x, e) for k, x in v.items()) + b"\0"
def java(d): return gzip.compress(b"\x0a\0\0" + _body(d, ">"), mtime=0)
def bedrock(d): return b"\x0a\0\0" + _body(d, "<")
