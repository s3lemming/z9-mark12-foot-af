"""Verify Mark12 P72 e3 weights and optionally rebuild one standalone 750 PCNN."""
import argparse
import hashlib
import io
from pathlib import Path

import numpy as np


MODEL = Path(__file__).resolve().parent / "models" / "mark12-p72-e3-750.npz"
WEIGHTS = "b039d63711f7296b9d363d2db8ca4fb79c932b84e623e41d0b408cebd3b87d8f"
BASE = "a80116d8b84c4a826ac666a62e8c374f1ac1a1d2169a5ad109edc30da42feb48"
TARGET = "f03dbbc858474cb0ed955e4870a72a4f17cc0f53763f9220a7df32487011463b"
SIZE = 1_130_288
SHAPES = {"W": (2147, 16, 16), "B": (91, 16)}


def checked(data, size, digest, label):
    if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"{label} size or SHA-256 mismatch")
    return data


def parameters(data):
    """Return nonoverlapping (resource byte offset, FP16 bytes) pairs."""
    checked(data, 955_780, WEIGHTS, "P72 e3 weights")
    parts = []
    with np.load(io.BytesIO(data), allow_pickle=False) as arrays:
        for name, shape in SHAPES.items():
            values = arrays[name]
            offsets = arrays[name + "_offsets"]
            if values.shape != shape or values.dtype.str != "<f2" or not np.isfinite(values).all():
                raise ValueError(f"Invalid {name} tensor")
            if offsets.shape != (shape[0],) or offsets.dtype.str != "<u4":
                raise ValueError(f"Invalid {name} offsets")
            parts.extend((int(pos), row.tobytes()) for pos, row in zip(offsets, values))

    end = 176
    for start, block in sorted(parts):
        if start % 2 or start < end or start + len(block) > SIZE - 2:
            raise ValueError("Invalid parameter span")
        end = start + len(block)
    return parts


def rebuild(base, parts):
    """Use only a verified standalone original. Never modify the input."""
    result = bytearray(checked(base, SIZE, BASE, "Z9 5.32 PCNN 750"))
    for start, block in parts:
        result[start:start + len(block)] = block
    return checked(bytes(result), SIZE, TARGET, "Rebuilt P72 e3 PCNN")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, help="Original standalone Z9 5.32 resource 750")
    parser.add_argument("--out", type=Path, help="New .pcnn file (default is an in-memory check)")
    args = parser.parse_args()
    if args.out and (not args.base or args.out.suffix.lower() != ".pcnn"):
        parser.error("--out requires --base and a new .pcnn filename")
    try:
        parts = parameters(MODEL.read_bytes())
        print(f"OK  {sum(len(v) for _, v in parts) // 2:,} FP16 parameters  {WEIGHTS}")
        if args.base:
            if args.base.stat().st_size != SIZE:
                raise ValueError("Expected one 1,130,288-byte 750 resource")
            result = rebuild(args.base.read_bytes(), parts)
            print(f"OK  {len(result):,} PCNN bytes  {TARGET}")
            if args.out:
                with args.out.open("xb") as output:
                    output.write(result)
                print(f"Saved {args.out}")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
