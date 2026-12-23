#!/usr/bin/env python3
# ============================================================================
#  fs_to_sav.py - FBNeo Wolf Unit save -> Analogue Pocket .sav
#
#  FBNeo writes a compressed .fs file (header "FB1 FS1 ", zlib payload of
#  32,768 bytes). The Pocket core loads a 49,152-byte little-endian CMOS
#  image. This tool decompresses the FBNeo payload and pads it with zeros.
#
#  Usage:
#    python3 fs_to_sav.py umk3p.fs -o umk3pb2.sav
#
#  Then copy the .sav to the SD card:
#    Saves/wolfunit/EmDav.WolfUnit+/umk3pb2.sav
#
#  The output name must match the game entry. Plus Beta 2 loads umk3pb2.sav
#  even when the FBNeo file is named umk3p.fs.
#
#  Python 3, standard library only.
#  Copyright (C) 2026 - GPL-3.0-or-later
# ============================================================================
import argparse
import sys
import zlib

FBNEO_MAGIC = b"FB1 FS1 "
FBNEO_PAYLOAD = 32768
POCKET_SAVE = 49152


def convert(data):
    if data.startswith(FBNEO_MAGIC):
        zoff = data.find(b"\x78\x9c")
        if zoff < 0:
            raise ValueError("FBNeo save has no zlib payload")
        raw = zlib.decompress(data[zoff:])
    elif len(data) == FBNEO_PAYLOAD:
        raw = data
    elif len(data) == POCKET_SAVE:
        return data
    else:
        raise ValueError(
            "not an FBNeo .fs save, a 32768-byte CMOS dump, or a 49152-byte .sav"
        )

    if len(raw) != FBNEO_PAYLOAD:
        raise ValueError("decompressed save is %d bytes, expected %d" % (len(raw), FBNEO_PAYLOAD))
    return raw + bytes(POCKET_SAVE - FBNEO_PAYLOAD)


def main(argv):
    ap = argparse.ArgumentParser(description="Convert an FBNeo Wolf Unit .fs save to a Pocket .sav")
    ap.add_argument("input", help="FBNeo .fs file, 32768-byte dump, or 49152-byte .sav")
    ap.add_argument("-o", "--output", required=True, help="Pocket .sav to write")
    args = ap.parse_args(argv[1:])

    with open(args.input, "rb") as f:
        data = f.read()
    sav = convert(data)
    if len(sav) != POCKET_SAVE:
        raise SystemExit("internal error: output is %d bytes" % len(sav))
    with open(args.output, "wb") as f:
        f.write(sav)
    print("wrote %s (%d bytes)" % (args.output, len(sav)))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except (OSError, ValueError, zlib.error) as e:
        sys.exit(str(e))
