# Liftoff v0.2.0 on Orbitals 1.0.0 (unofficial backport)

Upstream Liftoff v0.1.7 and later refuse the base game 1.0.0 (main build `0F8EF52CF4EEE37628F366A539D5D6AD`).
This branch puts 1.0.0 support back next to 1.0.5 and keeps the rest of v0.2.0 unchanged.

## Changes

| Area | Change |
|---|---|
| `launcher/core.py`, `launcher/ui.py` | Setup accepts both main builds. Unknown builds are still refused. |
| `launcher/core.py` | `UPDATE_REPOSITORY` is empty, so Liftoff doesn't replace this build with an upstream release (those only run 1.0.5). |
| `runtime/orbitals_buttons.c` | Xbox and PlayStation icons, action prompts and accept-on-bottom use a per-build table. The 1.0.0 addresses and signature words come from upstream v0.1.6. The new 1.0.5 vtable destructor check doesn't apply to 1.0.0, which skips it as v0.1.6 did. |
| `tools/nxshader/pipeline_seeds/0f8ef5….tsv` | The 1.0.0 Vulkan pipeline seed list is restored from v0.1.6. |
| `recomplauncher.json` | The setup label accepts either version. |
| `tests/test_button_layout.py`, `launcher/tests/test_launcher.py` | The tests cover both builds. |

## Already supported on 1.0.0 upstream, now enabled

v0.1.7 still had 1.0.0 code for some features, and it can be used again now that setup accepts 1.0.0:
- TV resolution through the 1.0.0 `ParseRes` hook (`DYNAMIC_CALLS` in `codegen.py`).
- FOV and ultrawide: the camera offsets for both builds are in `runtime/orbitals_settings.c`.
- Internal 3D resolution (`scene_layouts`), the Windows settings widget and gyro (`orbitals_input.c`).

The other v0.1.7 changes don't depend on the game build: floating-point fidelity, renderer fixes such as the Deep Matter Caves door
trail, function discovery, Clang, F10, controllers, audio and setup.

## v0.2.0 on 1.0.0

- DLSS, FSR and frame generation work in the Vulkan presenter and don't depend on the game build.
- The automatic button layout (prompts follow player 1's controller) uses the same per-build table as the fixed layouts.
- LAN co-op stays 1.0.5-only: its launcher checks the 1.0.5 executable and its hooks were made for that build. On 1.0.0
  the launcher says so instead of starting a session.
- Bundled recompiler hints ship for 1.0.5 only. On 1.0.0 setup discovers functions from your executable, as before.

## Not included

Fixes that Shapefarm shipped in game update 1.0.5 itself (collision, camera, localisation, the credits bug and the startup movie colours,
upstream #4) are part of the game's own code and data. A recompiler can't add them to 1.0.0.

## Checking against your own 1.0.0 executable

    ORBITALS_MAIN_BIN_100=/path/to/decompressed/1.0.0/main.bin python3 -m pytest tests/test_button_layout.py

This checks every address and instruction word in the 1.0.0 button table against your executable. In the game log, a line such as
`button icons: not applied (…)` means a signature didn't match. The game still runs with the original Switch icons.
