"""Extract the embedded LF patch from pdfcraft-zh.py before the build script runs."""
import pathlib
import re

src = pathlib.Path("pdfcraft-zh.py").read_text(encoding="utf-8")
m = re.search(r"CODE_PATCH = r'''(.*?)'''", src, re.S)
if not m:
    raise SystemExit("CODE_PATCH not found in pdfcraft-zh.py")
patch = m.group(1).replace("\r\n", "\n")
out = pathlib.Path("work/pdfcraft-zh.patch")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(patch.encode("utf-8"))
raw = out.read_bytes()
assert b"\r\n" not in raw, "patch has CRLF line endings"
print("prepared LF patch:", out.stat().st_size, "bytes, CRLF-free")
