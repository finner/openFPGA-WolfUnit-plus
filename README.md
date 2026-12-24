# Wolf Unit+ for Analogue Pocket

An openFPGA core for the Analogue Pocket. On the Pocket it appears as
**Wolf Unit+**. This is a Pocket port of
[Gm0rk's Midway Wolf Unit MiSTer core](https://github.com/Gm0rk/Arcade-Midway-Wolf-Unit_MiSTer).
The hardware it runs is Midway's Wolf Unit board: a TMS34010 at 50 MHz, the
DMA blitter, and DCS sound on an ADSP-2105.

The Pocket port itself is EmDav's
[openFPGA-MortalKombat3](https://github.com/emdavfpga-code/openFPGA-MortalKombat3).
This tree keeps that port and adds **Mortal Kombat Trilogy (rev 1.0 RC2)**, using the
wide ROM layout from
[strygo's wolfunit-mkt](https://github.com/strygo/wolfunit-mkt) (a fork of
[blahm1d's Wolf Unit core](https://github.com/blahm1d/MiSTer-cores)).

Packaged games, under Arcade > Wolf Unit+:

- Ultimate Mortal Kombat 3 (rev 1.2)
- Ultimate Mortal Kombat 3 Plus (Beta 2)
- Mortal Kombat 3 (rev 2.1)
- Mortal Kombat Trilogy (rev 1.0 RC2), from a `mk3trlgy.zip` you build with the
  Trilogy arcade-backport kit (not included)

Version 0.1.8. MK3 and UMK3 were tested on hardware by EmDav (full speed,
sound, saves, DIP switches). Trilogy boots on hardware from that same port
with the wide-mode changes in this tree. See `CHANGELOG.md`.

## Credits
- **Gm0rk** — the MiSTer Wolf Unit core this port is built on (CPU, blitter,
  video, DCS sound and DSP), GPL-3.0:
  https://github.com/Gm0rk/Arcade-Midway-Wolf-Unit_MiSTer
- **EmDav** — the Analogue Pocket port: APF integration, SDRAM and PSRAM,
  fitting the Cyclone V 5CEBA4F23C8, timing, saves, and per-game settings:
  https://github.com/emdavfpga-code/openFPGA-MortalKombat3
- **strygo** — `wolfunit-mkt`, the wide mode Trilogy needs (a second megabyte
  of program ROM at `FF000000`, 32 graphics ROMs, 8 MB of sound):
  https://github.com/strygo/wolfunit-mkt
- **blahm1d** — the Wolf Unit MiSTer core that `wolfunit-mkt` forks:
  https://github.com/blahm1d/MiSTer-cores
- **Sorgelig** — the multi-channel SDRAM controller this port's memory
  controller is adapted from, itself using parts of the hamsterworks
  Simple SDRAM Controller.
- **Analogue** — the openFPGA core template and APF framework (`src/fpga/apf`).
- **MAME** — hardware documentation used to check the original core.
- The Mortal Kombat Trilogy arcade-backport kit (rc1, 2026-12-15) builds
  `mk3trlgy.zip` from MK, MKII, MK3, UMK3, and a Mortal Kombat Trilogy
  (USA) Rev 1 PlayStation disc. That kit is separate from this core and is
  not included here.

## Installing (players)
Download [release.zip](https://github.com/finner/openFPGA-WolfUnit-plus/releases/latest/download/release.zip)
and unzip it onto the root of the SD card. The zip is the core, the platform,
the ROM builder, and an optional Plus Beta 2 save. It does not contain game
ROMs. Unzipping does not install that save.

Build each `.rom` from your own files. The instructions, `build_rom.py`, and
the `.mra` recipes are in `Assets/wolfunit/common/` and
`Assets/wolfunit/common/rom_builder/` after you unzip:

- Ultimate Mortal Kombat 3 (rev 1.2) from `umk3.zip`
- Ultimate Mortal Kombat 3 Plus (Beta 2) from `umk3pb2.zip` and `umk3.zip`, saved as `umk3pb2.rom`
- Mortal Kombat 3 (rev 2.1) from `mk3.zip`
- Mortal Kombat Trilogy (rev 1.0 RC2) from the converted `mk3trlgy.zip`

See `Assets/wolfunit/common/README.txt` for the commands.

Mortal Kombat 3 (rev 2.1), Ultimate Mortal Kombat 3 (rev 1.2), and Ultimate
Mortal Kombat 3 Plus (Beta 2) have **EJB Menu** in Core Settings. Start it
from attract mode, not during a fight. The core then enters the P1/P2 Block
code and opens the hidden EJB menu. On Plus Beta 2, **Enable Hiddens** in
that menu unlocks the hidden characters. On MK3, **Smoke** unlocks Smoke.

## Saves
The Pocket writes CMOS saves to
`Saves/wolfunit/EmDav.WolfUnit+/<setname>.sav` (49,152 bytes). Plus Beta 2
uses `umk3pb2.sav`.

`release.zip` includes `optional_saves/umk3pb2.sav`. Unzipping the zip does
**not** put that file in the save folder. Copy it only if you want the hidden
characters already unlocked:

1. Open or create `Saves/wolfunit/EmDav.WolfUnit+/` on the SD card.
2. Copy `optional_saves/umk3pb2.sav` to
   `Saves/wolfunit/EmDav.WolfUnit+/umk3pb2.sav`.
3. Start **Ultimate Mortal Kombat 3 Plus (Beta 2)**.

If you want to unlock the hidden characters the traditional way, with the
Ultimate Mortal Kombat code, do not copy the file. The same instructions are
in `optional_saves/README.txt`.

## Building the bitstream (developers)
1. Quartus Prime Lite 23.1, or 22.1, with Cyclone V device support.
   The bitstream shipped here was built with 22.1std.2 Lite.
2. Open `src/fpga/ap_core.qpf`, compile (about 10 minutes).
3. Reverse the bitstream for the Pocket:
   `python3 src/tools/reverse_rbf.py src/fpga/output_files/ap_core.rbf dist/Cores/EmDav.WolfUnit+/bitstream.rbf_r`

Simulation and test harnesses are in `sim/` (Verilator).

## License
GPL-3.0-or-later, see `LICENSE`. The APF framework files keep Analogue's
terms. Mortal Kombat is a trademark of its owners; this project contains no
game code or data.
