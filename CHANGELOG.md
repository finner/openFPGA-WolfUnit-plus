# Changelog

## 0.1.5 - 2026-12-23

ROM naming updates:

- Ultimate Mortal Kombat 3 Plus (Beta 2) now uses the short file names
  `umk3pb2.mra`, `umk3pb2.rom`, and `umk3pb2.sav`.
- The Pocket menu entry is still **Ultimate Mortal Kombat 3 Plus (Beta 2)**.
- The Plus Beta 2 MRA set name is `umk3pb2`.
- Build command: `python build_rom.py umk3pb2.mra umk3pb2.zip umk3.zip -o ..\umk3pb2.rom`

Also in this release:

- Includes `umk3pb2.sav`, a Pocket CMOS save converted from FBNeo NVRAM and
  confirmed on Analogue Pocket.
- The save belongs at `Saves/wolfunit/EmDav.WolfUnit+/umk3pb2.sav`.
- Adds `fs_to_sav.py` for converting an FBNeo `.fs` save to a Pocket `.sav`.

Game ROMs are not included.

## 0.1.4 - 2026-12-21

- Core author is EmDav.
- Description names the Pocket port and the UMK3 Plus Beta 2 and Trilogy support.
- Trilogy MRA CRCs match the RC2 backport zip.
