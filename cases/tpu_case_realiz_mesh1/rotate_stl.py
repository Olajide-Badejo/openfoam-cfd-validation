#!/usr/bin/env python3
"""
rotate_stl.py — Scale and rotate an ASCII or binary STL file.

Applies:
  1. Scale  : multiply all coordinates by a scale factor
               (use 0.001 to convert mm -> m)
  2. Rotation: rotate about the Z-axis by a given angle in degrees

Usage:
    python3 rotate_stl.py <input.stl> <scale> <angle_deg> <output.stl>

Example -- TPU T114_4 (binary STL in mm, 30-degree wind direction):
    python3 rotate_stl.py Tower-Body.stl 0.001 30 Tower-Body_rot30.stl

Output file goes in:  constant/triSurface/Tower-Body_rot30.stl
Then run surfaceFeatures to generate Tower-Body_rot30.eMesh
"""

import sys
import math
import struct


def transform(x, y, z, scale, cos_a, sin_a):
    """Scale then rotate about Z-axis."""
    xs, ys, zs = x * scale, y * scale, z * scale
    xr = cos_a * xs - sin_a * ys
    yr = sin_a * xs + cos_a * ys
    return xr, yr, zs


def process_ascii(lines, scale, cos_a, sin_a):
    out = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("normal") or stripped.startswith("vertex"):
            parts = stripped.split()
            keyword = parts[0]
            x, y, z = float(parts[1]), float(parts[2]), float(parts[3])
            xr, yr, zr = transform(x, y, z, scale, cos_a, sin_a)
            indent = line[: len(line) - len(line.lstrip())]
            out.append(f"{indent}{keyword} {xr:.10e} {yr:.10e} {zr:.10e}\n")
        else:
            out.append(line)
    return out


def process_binary(data, scale, cos_a, sin_a):
    header = data[:80]
    n_triangles = struct.unpack_from("<I", data, 80)[0]
    out = bytearray(header)
    out += struct.pack("<I", n_triangles)

    offset = 84
    for _ in range(n_triangles):
        vals = struct.unpack_from("<12f", data, offset)
        rotated = []
        for i in range(0, 12, 3):
            xr, yr, zr = transform(vals[i], vals[i+1], vals[i+2], scale, cos_a, sin_a)
            rotated.extend([xr, yr, zr])
        out += struct.pack("<12f", *rotated)
        attr = struct.unpack_from("<H", data, offset + 48)[0]
        out += struct.pack("<H", attr)
        offset += 50

    return bytes(out)


def main():
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(1)

    in_file  = sys.argv[1]
    scale    = float(sys.argv[2])
    angle    = float(sys.argv[3])
    out_file = sys.argv[4]

    cos_a = math.cos(math.radians(angle))
    sin_a = math.sin(math.radians(angle))

    with open(in_file, "rb") as f:
        raw = f.read()

    try:
        text = raw.decode("ascii")
        is_ascii = text.lstrip().startswith("solid")
    except UnicodeDecodeError:
        is_ascii = False

    if is_ascii:
        lines = text.splitlines(keepends=True)
        result = process_ascii(lines, scale, cos_a, sin_a)
        with open(out_file, "w") as f:
            f.writelines(result)
    else:
        result = process_binary(raw, scale, cos_a, sin_a)
        with open(out_file, "wb") as f:
            f.write(result)

    print(f"Done: {in_file}")
    print(f"  Scale  : x{scale}  (mm -> m)" if scale < 1 else f"  Scale  : x{scale}")
    print(f"  Rotate : {angle} deg about Z-axis")
    print(f"  Output : {out_file}")


if __name__ == "__main__":
    main()
