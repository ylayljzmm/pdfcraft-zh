"""Force a clean, LF-based patch application in the GitHub Actions workspace.

The upstream install script writes its embedded patch with Python write_text on
Windows, which converts LF to CRLF; git apply then silently misses the large
i18n/mod.rs hunk. This helper re-fetches the pinned clean source, applies the LF
patch with git apply directly, and removes the dropped language catalogs.
"""
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path("work")
SRC = ROOT / "pdfcraft"
MOD = SRC / "crates" / "ui-egui" / "src" / "i18n" / "mod.rs"


def check_trimmed() -> bool:
    if not MOD.is_file():
        return False
    return "LANGUAGES: [LangInfo; 4]" in MOD.read_text(encoding="utf-8", errors="replace")


def main():
    if check_trimmed():
        print("already trimmed; nothing to do")
        return 0

    # Load constants/functions from the install script without running main().
    script = pathlib.Path("pdfcraft-zh.py").read_text(encoding="utf-8")
    script = script.replace("raise SystemExit(main())", "pass")
    ns = {"__name__": "pdfcraft_zh_lib"}
    exec(compile(script, "pdfcraft-zh.py", "exec"), ns)

    print("re-fetching clean pinned source...")
    shutil.rmtree(SRC, ignore_errors=True)
    ns["fetch_repo"](SRC, ns["UPSTREAM_REPO"], "pdfcraft source", "Cargo.toml",
                     commit=ns["UPSTREAM_COMMIT"])

    # Extract the embedded patch as LF bytes.
    m = re.search(r"CODE_PATCH = r'''(.*?)'''", pathlib.Path("pdfcraft-zh.py").read_text(encoding="utf-8"), re.S)
    patch = m.group(1).replace("\r\n", "\n")
    has_trim = "LANGUAGES: [LangInfo; 4]" in patch
    print(f"patch: {len(patch)} chars, contains 4-language hunk: {has_trim}")
    if not has_trim:
        print("ERROR: embedded patch lacks the language-trim hunk")
        return 1
    patch_file = ROOT / "pdfcraft-zh.patch"
    patch_file.write_bytes(patch.encode("utf-8"))

    print("applying LF patch with git apply...")
    p = subprocess.run(["git", "apply", "--verbose", str(patch_file.resolve())],
                       cwd=str(SRC), capture_output=True, text=True)
    print("git apply stdout:", p.stdout[-1500:])
    print("git apply stderr:", p.stderr[-1500:])
    print("git apply returncode:", p.returncode)
    mod_after = SRC / "crates" / "ui-egui" / "src" / "i18n" / "mod.rs"
    print("mod.rs exists after apply:", mod_after.is_file())
    if mod_after.is_file():
        txt = mod_after.read_text(encoding="utf-8", errors="replace")
        print("mod.rs has 4-lang marker:", "LANGUAGES: [LangInfo; 4]" in txt)
        print("mod.rs has es.tsv:", "es.tsv" in txt)
        print("mod.rs first 3 lines:", repr(txt[:200]))
    if p.returncode != 0:
        return 1

    # Mirror the script's language trim step.
    lang_dir = SRC / "crates" / "ui-egui" / "src" / "i18n"
    for name in ns["DROP_TSV"]:
        (lang_dir / name).unlink(missing_ok=True)

    if not check_trimmed():
        print("ERROR: mod.rs still not trimmed after LF patch")
        return 1
    print("OK: interface trimmed to 4 languages, patch fully applied")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
