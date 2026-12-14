"""P1 · In phân bố các cột trong track_health_0N.csv để chọn ngưỡng có lý do bằng số.

Chỉ đọc số liệu, không tự chọn ngưỡng. Người chọn ngưỡng tự quyết định và ghi lý do.

    python scripts/p1_phan_bo_nguong.py
    python scripts/p1_phan_bo_nguong.py --thu size_cv=0.05 --thu max_yaw_jump_deg=120
    python scripts/p1_phan_bo_nguong.py --moving-speed 1.0

--thu COT=GIA_TRI: đếm số track vượt một giá trị thử, kèm danh sách track đó.
--moving-speed: tách residual xe chạy / xe đỗ theo speed_ms (giống moving_speed_ms
trong thresholds.yaml) để tham khảo khi chọn moving_px.
"""
import argparse
import csv
import statistics
import sys
from pathlib import Path

COLUMNS = {
    "speed_ms": "tốc độ trung vị của track (m/s) · tham khảo moving_speed_ms, v_max_car_ms",
    "size_cv": "hệ số biến thiên kích thước lớn nhất của l/w/h · ngưỡng size_cv",
    "max_yaw_jump_deg": "bước nhảy yaw lớn nhất giữa 2 frame (độ) · ngưỡng yaw_jump_deg",
    "median_residual_px": "lệch trung vị tâm hộp chiếu so với detection 2D (px) · tham khảo moving_px",
    "l_mean": "chiều dài trung bình (m) · tham khảo car_size_range",
    "frames": "số frame của track · tham khảo calib_min_frames, no_support_frames",
}


def percentile(values, q):
    if len(values) == 1:
        return values[0]
    pos = (len(values) - 1) * q
    lo = int(pos)
    hi = min(lo + 1, len(values) - 1)
    return values[lo] + (values[hi] - values[lo]) * (pos - lo)


def load(paths):
    rows = []
    for path in paths:
        with path.open(newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle):
                row["_file"] = path.name
                rows.append(row)
    return rows


def numeric(rows, col):
    out = []
    for row in rows:
        try:
            out.append((float(row[col]), row))
        except (KeyError, ValueError, TypeError):
            pass
    return out


def fmt(x):
    return f"{x:.4g}"


def describe(rows, col, note):
    pairs = numeric(rows, col)
    print(f"\n## {col} — {note}")
    if not pairs:
        print("  (không có giá trị)")
        return
    vals = sorted(v for v, _ in pairs)
    stats = {"n": len(vals), "min": vals[0], "p25": percentile(vals, .25), "trung_vi": statistics.median(vals),
             "p75": percentile(vals, .75), "p90": percentile(vals, .9), "p95": percentile(vals, .95), "max": vals[-1]}
    print("  " + " | ".join(f"{k}={v if k == 'n' else fmt(v)}" for k, v in stats.items()))
    per_seq = {}
    for v, row in pairs:
        per_seq.setdefault(row.get("seq", row["_file"]), []).append(v)
    for seq, vs in sorted(per_seq.items()):
        print(f"  {seq}: n={len(vs)} trung_vi={fmt(statistics.median(vs))} max={fmt(max(vs))}")
    top = sorted(pairs, key=lambda p: p[0], reverse=True)[:6]
    print("  Lớn nhất: " + "; ".join(f"{r.get('seq', '?')}/track {r.get('track_id', '?')}={fmt(v)}" for v, r in top))
    if len(vals) >= 2:
        gaps = sorted(((vals[i + 1] - vals[i], vals[i], vals[i + 1]) for i in range(len(vals) - 1) if vals[i + 1] > vals[i]), reverse=True)[:3]
        for gap, lo, hi in gaps:
            above = sum(v > lo for v in vals)
            print(f"  Khoảng trống {fmt(lo)} → {fmt(hi)} (rộng {fmt(gap)}): {len(vals) - above}/{len(vals)} track ≤ {fmt(lo)},"
                  f" {above} track ≥ {fmt(hi)}")


def try_threshold(rows, spec):
    col, _, raw = spec.partition("=")
    value = float(raw)
    pairs = numeric(rows, col)
    over = [(v, r) for v, r in pairs if v > value]
    print(f"\n## Thử {col} > {fmt(value)}: {len(over)}/{len(pairs)} track vượt")
    for v, r in sorted(over, key=lambda p: p[0], reverse=True):
        print(f"  {r.get('seq', '?')}/track {r.get('track_id', '?')}: {fmt(v)}")


def moving_split(rows, speed):
    print(f"\n## Residual xe chạy và xe đỗ (speed_ms > {fmt(speed)} là xe chạy)")
    per_seq = {}
    for row in rows:
        try:
            s, px = float(row["speed_ms"]), float(row["median_residual_px"])
        except (KeyError, ValueError):
            continue
        per_seq.setdefault(row.get("seq", row["_file"]), {"chay": [], "do": []})["chay" if s > speed else "do"].append(px)
    for seq, g in sorted(per_seq.items()):
        mc = statistics.median(g["chay"]) if g["chay"] else None
        md = statistics.median(g["do"]) if g["do"] else None
        gap = f"{fmt(mc - md)}" if mc is not None and md is not None else "n/a"
        print(f"  {seq}: xe chạy n={len(g['chay'])} trung_vi={fmt(mc) if mc is not None else 'n/a'} px | "
              f"xe đỗ n={len(g['do'])} trung_vi={fmt(md) if md is not None else 'n/a'} px | chênh={gap} px")
    print("  Lưu ý: đây là trung vị theo track gộp mọi camera; luật moving_only so theo từng camera, từng frame.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dir", type=Path, default=Path("ket-qua"))
    parser.add_argument("--thu", action="append", default=[], metavar="COT=GIA_TRI")
    parser.add_argument("--moving-speed", type=float, default=1.0)
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")

    paths = sorted(args.dir.glob("track_health_0[1-4].csv"))
    if not paths:
        raise SystemExit(f"Không thấy track_health_01..04.csv trong {args.dir}. Chờ P2 xuất bảng sức khỏe.")
    rows = load(paths)
    print(f"Đọc {len(paths)} tệp: {', '.join(p.name for p in paths)} · tổng {len(rows)} track")
    if len(paths) < 4:
        print("CẢNH BÁO: chưa đủ 4 sequence, đề yêu cầu nhìn cả bốn trước khi chọn ngưỡng.")
    for col, note in COLUMNS.items():
        describe(rows, col, note)
    moving_split(rows, args.moving_speed)
    for spec in args.thu:
        try_threshold(rows, spec)


if __name__ == "__main__":
    main()
