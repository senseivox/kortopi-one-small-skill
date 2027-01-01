"""Entri bounty One Small Skill, One Real Receipt.

Program kecil ini menulis receipt utuh dari runbynobody.com untuk
add-on monday-blind-proof ke folder output, sesudah memastikan
isinya teks UTF-8 yang sah dan panjangnya 1-280 karakter sesuai
gate bounty.
"""

import os
import sys
from pathlib import Path

# Receipt ini merangkum bukti nyata add-on monday-blind-proof:
# skor mingguan, kesalahan yang ditemukan orang asing, dan satu
# perbaikan konkret, persis seperti yang dijanjikan di halamannya.
RECEIPT = (
    "monday-blind-proof (Claude Code): Every Monday you get three lines "
    "proving how your agent did on the same small job as every other AI: "
    "its score, the fault strangers found, and one fix. "
    "Score 72 out of 100. Add-on 455, runbynobody.com/addon."
)


def fail(message):
    print(f"One Small Skill, One Real Receipt: {message}", file=sys.stderr)
    return 1


def main():
    try:
        text = RECEIPT.encode("utf-8").decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        return fail(f"receipt bukan UTF-8 yang sah ({exc})")

    if not 1 <= len(text) <= 280:
        return fail(f"panjang receipt {len(text)} karakter, harus 1-280")
    if not text.strip():
        return fail("receipt tidak boleh hanya berisi whitespace")
    if "Score 72 out of 100" not in text:
        return fail("receipt harus memuat skor nyata 'Score 72 out of 100'")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Tulis ke berkas sementara dulu, lalu ganti sekaligus supaya
    # output tidak pernah terlihat setengah jadi.
    staging = output_dir / ".entry.txt.tmp"
    staging.write_text(text, encoding="utf-8", newline="")
    os.chmod(staging, 0o644)
    staging.replace(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
