"""Local smoke tests. Run without Python optimization."""
from pathlib import Path
import tempfile

if not __debug__:
    raise SystemExit("Run without -O")


def reject(kind, fn, *args):
    try:
        fn(*args)
    except kind:
        return
    raise AssertionError("Expected rejection")


def run(root):
    from choose import PROFILES
    assert len(set(PROFILES)) == 10
    for name in PROFILES:
        path = Path(__file__).parent / name / "AGENTS.md"
        assert path.read_text(encoding="utf8").startswith("# ")
    print("PASS  Ten readable templates")
    import subprocess
    import sys
    cli = [sys.executable, "-B", str(Path(__file__).absolute().parent / "choose.py")]
    out = subprocess.check_output(cli + ["minimal", "privacy", "minimal"], cwd=root)
    assert out.count(b"# ") == 3 and not list(root.iterdir())
    print("PASS  Combine and deduplicate")
    assert subprocess.run(cli + ["unknown"], capture_output=True).returncode == 2
    print("PASS  Unknown profile rejected")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        run(Path(temp))
