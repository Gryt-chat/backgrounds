import hashlib
import os
import sys
import zipfile

# Run from the repository root: python scripts/build-zips.py <pack> <out-dir>
# Folder and file names carry the case the server shows ("05-Winter/44-Northern-Lights" reads "Winter" / "Northern Lights").
pack, out = sys.argv[1], sys.argv[2]
base = os.path.join("pictures", pack)
os.makedirs(out, exist_ok=True)
groups = sorted(os.listdir(base))
for group in groups:
    path = os.path.join(out, f"{pack}.zip" if len(groups) == 1 else f"{pack}-{group.lower()}.zip")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_STORED) as z:
        for name in sorted(os.listdir(os.path.join(base, group))):
            info = zipfile.ZipInfo(f"{group}/{name}", date_time=(2026, 12, 30, 0, 0, 0))
            info.flag_bits |= 0x800
            with open(os.path.join(base, group, name), "rb") as f:
                z.writestr(info, f.read())
    data = open(path, "rb").read()
    print(os.path.basename(path), len(data), hashlib.sha256(data).hexdigest())
