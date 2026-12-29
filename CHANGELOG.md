# Changelog

## 0.1.9 - 2026-12-29

- The Pocket entry for Trilogy is **Mortal Kombat Trilogy (rev 1.0 RC3)**.
- Trilogy MRA CRCs match the RC3 backport zip.

Game ROMs are not included.

## 0.1.8 - 2026-12-24

- Mortal Kombat 3 (rev 2.1) has **EJB Menu** in Core Settings. Select it
  during attract mode to open the hidden EJB menu.

Game ROMs are not included.

## 0.1.7 - 2026-12-23

- Ultimate Mortal Kombat 3 (rev 1.2) and Plus Beta 2 have **EJB Menu** in
  Core Settings. Select it during attract mode to open the hidden EJB menu.
- Plus Beta 2 **Enable Hiddens** and **Disable Hiddens** now write the
  unlock slots that Beta 2 actually reads.
- Confirmed on Analogue Pocket: UMK3 rev 1.2 EJB Menu, and Plus Beta 2
  EJB Menu **Enable Hiddens**.
- The Pocket entry for Trilogy is **Mortal Kombat Trilogy (rev 1.0 RC2)**.

Game ROMs are not included.

## 0.1.6 - 2026-12-23

- The platform image now lists MK3, UMK3, UMK3+, and MK Trilogy.
- The Pocket entry for Trilogy is **Mortal Kombat Trilogy (RC2)**.
- `umk3pb2.sav` is in `optional_saves/`. Unzipping the release does not
  install it. Copy it to `Saves/wolfunit/EmDav.WolfUnit+/umk3pb2.sav`
  only if you want the hidden characters already unlocked.
- Removed the FBNeo save converter.

Game ROMs are not included.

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
