How to make the ROM files for Wolf Unit+
========================================

No game ROMs come with this core. You build each game's .rom file once
and put it in this folder (Assets/wolfunit/common/ on your SD card).

You need: a computer with Python 3 (python.org; no extra packages). MK3 and
UMK3 use the MAME ROM zip (current MAME naming). Trilogy uses the
mk3trlgy.zip produced by the trilogy conversion kit (the MiSTer / MAME
copy), not the PlayStation disc and not the raw MAME zips.

  Ultimate Mortal Kombat 3 (rev 1.2)
      umk3.zip -> umk3.rom (27,271,168 bytes)
  Ultimate Mortal Kombat 3 Plus (Beta 2)
      umk3pb2.zip and umk3.zip -> umk3pb2.rom
  Mortal Kombat 3 (rev 2.1)
      mk3.zip -> mk3.rom (26,222,592 bytes)
  Mortal Kombat Trilogy (rev 1.0 RC2)
      mk3trlgy.zip -> mk3trlgy.rom (44,040,192 bytes)

Steps (Windows example; use python3 on Mac/Linux):

  1. Copy your umk3.zip, mk3.zip, umk3pb2.zip, and/or the converted
     mk3trlgy.zip into the rom_builder folder next to this file.
     Plus Beta 2 needs both umk3pb2.zip and umk3.zip. The parent UMK3 zip
     supplies the chips the Plus set does not replace.
  2. Open a terminal in the rom_builder folder (on Windows: open the folder
     in File Explorer, type cmd in the address bar, press Enter).
  3. Run:
       python build_rom.py "Ultimate Mortal Kombat 3 (rev 1.2).mra" umk3.zip -o ..\umk3.rom
       python build_rom.py umk3pb2.mra umk3pb2.zip umk3.zip -o ..\umk3pb2.rom
       python build_rom.py "Mortal Kombat 3 (rev 2.1).mra" mk3.zip -o ..\mk3.rom
       python build_rom.py "Mortal Kombat Trilogy (USA).mra" mk3trlgy.zip -o ..\mk3trlgy.rom
     The tool checks every ROM chip by CRC and stops with a message if one
     is missing or wrong.
  4. The .rom files are now in Assets/wolfunit/common/. You can delete
     the zips from rom_builder.

On the Pocket the games are under Arcade > Wolf Unit+.

Saves (settings, audits, high scores) are written when you quit the core,
to /Saves/wolfunit/EmDav.WolfUnit+/<game>.sav (49,152 bytes). If the
core ever refuses to start, delete that .sav to start fresh.

This package includes an optional Plus Beta 2 save at
optional_saves/umk3pb2.sav. Unzipping release.zip does not install it.

Copy it only if you want the hidden characters already unlocked:

  1. Open or create Saves/wolfunit/EmDav.WolfUnit+/ on the SD card.
  2. Copy optional_saves/umk3pb2.sav to
       Saves/wolfunit/EmDav.WolfUnit+/umk3pb2.sav
  3. Start Ultimate Mortal Kombat 3 Plus (Beta 2).

If you want to unlock the hidden characters the traditional way, with the
Ultimate Mortal Kombat code, do not copy the file. See
optional_saves/README.txt.
