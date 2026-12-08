import os
from pathlib import Path

def main():
    """Copy entry.txt to output directory for make.fun bounty."""
    base = Path(os.environ.get('MAKEFUN_BOT_DIR', '.'))
    src = base / 'entry.txt'
    out = Path('/output')
    out.mkdir(parents=True, exist_ok=True)
    dst = out / 'entry.txt'
    dst.write_bytes(src.read_bytes())

if __name__ == '__main__':
    main()
