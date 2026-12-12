import pathlib
import sys

root = pathlib.Path(sys.argv[1])
failed = False


def edit(rel, fn):
    global failed
    path = root / rel
    if not path.exists():
        print(f"ERROR: {rel} not found")
        failed = True
        return
    old = path.read_text()
    new, status = fn(old)
    if status == "error":
        print(f"ERROR: {rel}: expected code not found, this Mesa version needs an updated patch")
        failed = True
    elif status == "done":
        path.write_text(new)
        print(f"patched {rel}")
    else:
        print(f"already fine: {rel}")


KK_BO_INCLUDE = "#include <mach/mach_vm.h>"
KK_BO_NEW = """#include <TargetConditionals.h>
#if TARGET_OS_OSX
#include <mach/mach_vm.h>
#else
#include <mach/vm_map.h>
#define mach_vm_address_t vm_address_t
#define mach_vm_remap vm_remap
#define mach_vm_map vm_map
#define mach_vm_deallocate vm_deallocate
#endif"""


def kk_bo(text):
    if "#define mach_vm_remap vm_remap" in text:
        return text, "same"
    if KK_BO_INCLUDE not in text:
        return text, "error"
    return text.replace(KK_BO_INCLUDE, KK_BO_NEW, 1), "done"


def display_sync(text):
    if "displaySyncEnabled" not in text:
        return text, "same"
    lines = text.split("\n")
    out = []
    changed = False
    for i, line in enumerate(lines):
        if line.strip().startswith("metal_layer.displaySyncEnabled") and line.strip().endswith(";"):
            if i > 0 and lines[i - 1].strip() == "#if TARGET_OS_OSX":
                out.append(line)
            else:
                out += ["#if TARGET_OS_OSX", line, "#endif"]
                changed = True
        else:
            out.append(line)
    return "\n".join(out), "done" if changed else "same"


edit("src/kosmickrisp/vulkan/kk_bo.c", kk_bo)
edit("src/vulkan/wsi/wsi_common_metal_layer.m", display_sync)
sys.exit(1 if failed else 0)
