import os
from pathlib import Path

def main():
    base_dir = Path(os.environ.get('MAKEFUN_BOT_DIR', '.'))
    src = base_dir / 'entry.txt'
    out_dir = Path('/output')
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / 'entry.txt'
    content = src.read_bytes()
    dst.write_bytes(content)

if __name__ == '__main__':
    main()
