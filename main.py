"""News Image - 4 December 2026 (make.fun entry).

A one-page front page summing up the world's news of Friday
4 December 2026. The program composites pre-rendered panels
(assets/*.png, produced at build time by build_assets.py) onto a
paper background and writes a single 1024x1024 PNG to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Standard library only: no fonts, no network, no randomness, so two
runs in the grader sandbox write byte-identical output. Every path
is resolved from this file's own location, never from the working
directory.
"""

import os
import struct
import zlib

WIDTH = 1024
HEIGHT = 1024

PAPER = (246, 241, 231, 255)

# (asset file, x, y) in top-to-bottom reading order.
PANELS = [
    ("header.png", 0, 0),
    ("lead.png", 0, 148),
    ("cell_1.png", 16, 340),
    ("cell_2.png", 520, 340),
    ("cell_3.png", 16, 494),
    ("cell_4.png", 520, 494),
    ("cell_5.png", 16, 648),
    ("cell_6.png", 520, 648),
    ("cell_7.png", 16, 802),
    ("cell_8.png", 520, 802),
    ("footer.png", 0, 946),
]


def here(*parts):
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), *parts)


def paeth(left, up, up_left):
    """PNG Paeth predictor."""
    p = left + up - up_left
    pa = abs(p - left)
    pb = abs(p - up)
    pc = abs(p - up_left)
    if pa <= pb and pa <= pc:
        return left
    if pb <= pc:
        return up
    return up_left


def decode_png(path):
    """Decode an 8-bit RGB or RGBA PNG into (width, height, bytearray RGBA)."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: %s" % path)
    pos = 8
    idat = bytearray()
    width = height = None
    bit_depth = None
    color_type = None
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        chunk = data[pos + 8:pos + 8 + length]
        if ctype == b"IHDR":
            width, height, bit_depth, color_type = struct.unpack(">IIBB", chunk[:10])
            if bit_depth != 8 or color_type not in (2, 6):
                raise ValueError("unsupported PNG: depth %d type %d" % (bit_depth, color_type))
        elif ctype == b"IDAT":
            idat += chunk
        elif ctype == b"IEND":
            break
        pos += 12 + length
    channels = 4 if color_type == 6 else 3
    raw = zlib.decompress(bytes(idat))
    stride = width * channels
    out = bytearray(width * height * 4)
    prev = bytearray(stride)
    p = 0
    for y in range(height):
        ftype = raw[p]
        p += 1
        line = bytearray(raw[p:p + stride])
        p += stride
        if ftype == 1:
            for i in range(channels, stride):
                line[i] = (line[i] + line[i - channels]) & 0xFF
        elif ftype == 2:
            for i in range(stride):
                line[i] = (line[i] + prev[i]) & 0xFF
        elif ftype == 3:
            for i in range(stride):
                left = line[i - channels] if i >= channels else 0
                line[i] = (line[i] + ((left + prev[i]) // 2)) & 0xFF
        elif ftype == 4:
            for i in range(stride):
                left = line[i - channels] if i >= channels else 0
                up = prev[i]
                up_left = prev[i - channels] if i >= channels else 0
                line[i] = (line[i] + paeth(left, up, up_left)) & 0xFF
        elif ftype != 0:
            raise ValueError("unknown PNG filter %d" % ftype)
        prev = line
        for x in range(width):
            src = x * channels
            dst = (y * width + x) * 4
            out[dst] = line[src]
            out[dst + 1] = line[src + 1]
            out[dst + 2] = line[src + 2]
            out[dst + 3] = line[src + 3] if channels == 4 else 255
    return width, height, out


def paste(canvas, img_w, img_h, pixels, ox, oy):
    """Alpha-composite an RGBA panel onto the canvas at (ox, oy)."""
    for y in range(img_h):
        cy = oy + y
        if cy < 0 or cy >= HEIGHT:
            continue
        for x in range(img_w):
            cx = ox + x
            if cx < 0 or cx >= WIDTH:
                continue
            s = (y * img_w + x) * 4
            a = pixels[s + 3]
            if a == 0:
                continue
            d = (cy * WIDTH + cx) * 4
            if a == 255:
                canvas[d:d + 4] = pixels[s:s + 4]
            else:
                for c in range(3):
                    canvas[d + c] = (pixels[s + c] * a + canvas[d + c] * (255 - a)) // 255
                canvas[d + 3] = 255


def chunk(ctype, payload):
    out = struct.pack(">I", len(payload)) + ctype + payload
    out += struct.pack(">I", zlib.crc32(ctype + payload) & 0xFFFFFFFF)
    return out


def encode_png(width, height, rgba):
    """Encode RGBA pixels as a deterministic PNG (filter 0, zlib level 9)."""
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        raw += rgba[y * width * 4:(y + 1) * width * 4]
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    return png


def main():
    canvas = bytearray(PAPER * (WIDTH * HEIGHT))
    for name, x, y in PANELS:
        w, h, pixels = decode_png(here("assets", name))
        paste(canvas, w, h, pixels, x, y)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(encode_png(WIDTH, HEIGHT, canvas))
    print("wrote %s (%dx%d)" % (out_path, WIDTH, HEIGHT))


if __name__ == "__main__":
    main()
