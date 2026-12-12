# KosmicKrisp iOS builder

Builds `libvulkan.dylib` (Mesa's KosmicKrisp Vulkan driver) for iOS.
It downloads the Mesa version you choose, so nothing from Mesa is stored here.

## Build

1. Open the Actions tab and pick "Build KosmicKrisp for iOS".
2. Click Run workflow and choose a Mesa tag, for example `mesa-26.3.0`.
3. When it finishes, download the artifact. It holds `libvulkan.dylib` and `BUILD_INFO.txt`.

`BUILD_INFO.txt` lists the exact Mesa version and commit inside the dylib.

## If a build fails

- Download the `kosmickrisp-build-logs` artifact from the failed run.
- "kk_... not found in kk_instance.c" means the export patch in `build_kosmickrisp_ios.sh` needs updating for that Mesa version.
- "expected code not found" from `ios_patches.py` means the same for the iOS source fixes.

## Files

- `build_kosmickrisp_ios.sh`: builds the host tools, patches the exports, cross-compiles for iOS
- `ios_patches.py`: small source fixes that upstream Mesa lacks for iOS (`mach_vm` calls, `displaySyncEnabled`)
- `.github/workflows/build.yml`: runs the script on a GitHub macOS machine
