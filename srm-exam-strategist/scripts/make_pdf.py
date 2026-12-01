"""Convert an answer-book HTML file to PDF: python make_pdf.py in.html out.pdf"""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path


def browsers():
    for n in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        if shutil.which(n):
            yield shutil.which(n)
    for v in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        b = os.environ.get(v)
        for s in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"):
            if b and (Path(b) / s).exists():
                yield str(Path(b) / s)
    for p in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"):
        if Path(p).exists():
            yield p


def ok(p):
    return p.exists() and p.stat().st_size > 1000 and p.read_bytes()[:5] == b"%PDF-"


def main(src, dst):
    src, dst = Path(src).resolve(), Path(dst).resolve()
    if not src.exists():
        sys.exit(f"Not found: {src}")
    # Write to a temporary file so a failure never leaves a stale or half-made PDF behind.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        tmp = Path(t) / "out.pdf"

        def done(how):
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(tmp, dst)
            print(f"OK {dst} ({dst.stat().st_size // 1024} KB) via {how}")

        for b in browsers():
            # Claude's Linux sandbox runs as root, where Chrome only starts with --no-sandbox.
            root = ["--no-sandbox"] if hasattr(os, "geteuid") and os.geteuid() == 0 else []
            try:
                subprocess.run([b, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                                "--generate-pdf-document-outline", *root,
                                f"--user-data-dir={Path(t) / 'profile'}", f"--print-to-pdf={tmp}",
                                src.as_uri()], capture_output=True, timeout=180)
            except (OSError, subprocess.TimeoutExpired):
                continue
            if ok(tmp):
                return done(Path(b).name)
        try:
            from weasyprint import HTML
            HTML(filename=str(src)).write_pdf(str(tmp))
            if ok(tmp):
                return done("weasyprint")
        except Exception as e:
            print(f"weasyprint not used: {type(e).__name__}", file=sys.stderr)
        so = shutil.which("soffice") or shutil.which("libreoffice")
        if so:
            try:
                subprocess.run([so, "--headless", "--convert-to", "pdf:writer_web_pdf_Export",
                                "--outdir", t, str(src)], capture_output=True, timeout=180)
            except (OSError, subprocess.TimeoutExpired):
                pass
            made = Path(t) / (src.stem + ".pdf")
            if made.exists():
                made.replace(tmp)
            if ok(tmp):
                return done("libreoffice (check the layout)")
    sys.exit("No working converter. Open the HTML in a browser and print it to PDF.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
