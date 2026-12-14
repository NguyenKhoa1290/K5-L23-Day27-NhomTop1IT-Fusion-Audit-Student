#!/usr/bin/env python3
"""Công cụ hỗ trợ P3 (Trưởng nhật ký) — Day 27.

Chỉ đọc các tệp CSV trong ket-qua/ (không tự sửa flags_*.csv hay audit_log.csv):
- --plan  : đọc flags_01..04.csv (và flags_holdout.csv nếu có), thống kê số cờ theo luật/sequence,
            gợi ý danh sách ưu tiên duyệt >= 3 cờ/luật (hoặc toàn bộ nếu ít hơn) kèm ánh xạ
            Job 85-88 và frame task CVAT theo ket-qua/cvat_setup.md.
- --check : kiểm tra ket-qua/audit_log.csv theo quy định (đủ 7 cột, track_id/reason/finding,
            quỹ <= 30 tổng, <= 10/sequence, <= 3/track, cảnh báo trùng (seq, frame, cam) và
            cảnh báo frame >= 20 do nhầm frame task), đồng thời in bảng Markdown precision
            dạng đúng/đã xem để đối chiếu check_report.md.
"""

import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PRACTICE_SEQS = ("sequence_01", "sequence_02", "sequence_03", "sequence_04")
SEQ_JOB_MAP = {
    "sequence_01": (85, 0),
    "sequence_02": (86, 20),
    "sequence_03": (87, 40),
    "sequence_04": (88, 60),
}
AUDIT_FIELDS = ["seq", "frame", "track_id", "cam", "reviewer", "reason", "finding"]
FLAGS_FIELDS = ["seq", "kind", "cam", "track_id", "frame_from", "frame_to", "rule", "value", "checked", "correct"]
VALID_REVIEWERS = {"P1", "P2", "P3", "P4", "P5"}
BUDGET_TOTAL = 30
BUDGET_PER_SEQ = 10
BUDGET_PER_TRACK = 3


def read_csv_strict(path: Path, expected_fields: list[str]) -> tuple[list[dict] | None, list[str]]:
    errors: list[str] = []
    if not path.is_file():
        return None, [f"Không tìm thấy tệp {path}"]
    try:
        with path.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle, strict=True)
            missing = set(expected_fields) - set(reader.fieldnames or [])
            if missing:
                errors.append(f"{path.name}: thiếu cột {sorted(missing)}")
                return None, errors
            rows = list(reader)
        for idx, row in enumerate(rows, 2):
            if None in row or None in row.values():
                errors.append(f"{path.name} dòng {idx}: sai số cột CSV")
        return rows, errors
    except (OSError, csv.Error) as exc:
        return None, [f"{path.name}: lỗi đọc CSV ({exc})"]


def load_flags(out_dir: Path, include_holdout: bool = True) -> tuple[dict[str, list[dict]], list[str]]:
    by_seq: dict[str, list[dict]] = {}
    warnings: list[str] = []
    for seq in PRACTICE_SEQS:
        num = seq[-2:]
        path = out_dir / f"flags_{num}.csv"
        if not path.is_file():
            warnings.append(f"Chưa có {path.name}")
            continue
        rows, errs = read_csv_strict(path, FLAGS_FIELDS)
        warnings.extend(errs)
        if rows is not None:
            by_seq[seq] = rows
    if include_holdout:
        holdout = out_dir / "flags_holdout.csv"
        if holdout.is_file():
            rows, errs = read_csv_strict(holdout, FLAGS_FIELDS)
            warnings.extend(errs)
            if rows is not None:
                by_seq["sequence_05"] = rows
    return by_seq, warnings


def to_task_frame(seq: str, src_frame: str) -> str:
    if seq not in SEQ_JOB_MAP:
        return "-"
    try:
        f = int(src_frame)
    except ValueError:
        return "-"
    job, offset = SEQ_JOB_MAP[seq]
    return f"job {job} / task frame {f + offset}"


def run_plan(out_dir: Path, min_per_rule: int, reserve_holdout: int) -> int:
    by_seq, warnings = load_flags(out_dir, include_holdout=True)
    for w in warnings:
        print(f"[!] {w}")
    if not by_seq:
        print("Chưa có tệp flags_01..04.csv trong ket-qua/. Chờ P2 chạy G-T3-01 rồi chạy lại --plan.")
        return 1

    print("\n=== 1. TỔNG QUAN CỜ THEO SEQUENCE ===")
    empty_seqs = []
    all_rows: list[dict] = []
    for seq in list(PRACTICE_SEQS) + (["sequence_05"] if "sequence_05" in by_seq else []):
        if seq not in by_seq:
            continue
        rows = by_seq[seq]
        all_rows.extend(rows)
        rules_count = Counter(r["rule"].strip() for r in rows)
        summary = ", ".join(f"{k}:{v}" for k, v in sorted(rules_count.items())) or "0 cờ"
        print(f"- {seq}: {len(rows)} cờ ({summary})")
        if not rows:
            empty_seqs.append(seq)
    if empty_seqs:
        print(f"-> Sequence KHÔNG có cờ (cần nhắc trong check_report.md): {', '.join(empty_seqs)}")

    print("\n=== 2. GỢI Ý ƯU TIÊN DUYỆT (>= 3 CỜ/LUẬT HOẶC TOÀN BỘ NẾU ÍT HƠN) ===")
    practice_rows = [r for seq in PRACTICE_SEQS for r in by_seq.get(seq, [])]
    by_rule: dict[str, list[dict]] = defaultdict(list)
    for r in practice_rows:
        by_rule[r["rule"].strip()].append(r)

    max_practice_budget = BUDGET_TOTAL - reserve_holdout
    print(f"Quỹ dự kiến cho seq01–04: <= {max_practice_budget} lượt (dự trữ {reserve_holdout} lượt cho seq05).")
    total_pick = 0
    for rule_name in sorted(by_rule):
        candidates = by_rule[rule_name]
        pick_n = min(min_per_rule, len(candidates))
        # Ưu tiên rải đều các sequence khác nhau trước
        picked: list[dict] = []
        seen_seqs: set[str] = set()
        for row in candidates:
            if row["seq"] not in seen_seqs and len(picked) < pick_n:
                picked.append(row)
                seen_seqs.add(row["seq"])
        for row in candidates:
            if row not in picked and len(picked) < pick_n:
                picked.append(row)
        total_pick += len(picked)
        print(f"\nLuật `{rule_name}` (tổng {len(candidates)} cờ -> cần xem tối thiểu {pick_n}):")
        for idx, row in enumerate(picked, 1):
            src_f = row["frame_from"].strip()
            cvat_ref = to_task_frame(row["seq"].strip(), src_f)
            print(
                f"  {idx}. {row['seq']} | cam={row['cam'] or '-'} | track={row['track_id'] or '-'} | "
                f"frame={src_f}..{row['frame_to']} ({cvat_ref}) | val={row['value']}"
            )
    print(f"\nTổng số cờ mục tiêu tối thiểu trên seq01–04: {total_pick} cờ (nhiều cờ cùng frame/cam có thể gộp khi mở ảnh).")
    return 0


def run_check(out_dir: Path) -> int:
    audit_path = out_dir / "audit_log.csv"
    rows, errors = read_csv_strict(audit_path, AUDIT_FIELDS)
    if rows is None:
        for e in errors:
            print(f"[LỖI] {e}", file=sys.stderr)
        return 1

    per_seq: Counter = Counter()
    per_track: Counter = Counter()
    seen_views: dict[tuple[str, str, str], list[int]] = defaultdict(list)
    warnings: list[str] = []

    for line_no, row in enumerate(rows, 2):
        seq = row["seq"].strip()
        frame = row["frame"].strip()
        track_id = row["track_id"].strip()
        cam = row["cam"].strip()
        reviewer = row["reviewer"].strip()
        reason = row["reason"].strip()
        finding = row["finding"].strip()

        if not track_id or not reason or not finding:
            errors.append(f"audit_log.csv dòng {line_no}: thiếu track_id, reason hoặc finding")
        if reviewer not in VALID_REVIEWERS:
            warnings.append(f"dòng {line_no}: reviewer='{reviewer}' (khuyến nghị P1..P5)")
        if seq not in set(PRACTICE_SEQS) | {"sequence_05"}:
            warnings.append(f"dòng {line_no}: seq='{seq}' (nên dùng dạng sequence_01..05 nhất quán)")
        try:
            f_int = int(frame)
            if not (0 <= f_int <= 19):
                warnings.append(
                    f"dòng {line_no}: frame={f_int} nằm ngoài 0..19 (kiểm tra lại xem có ghi nhầm frame task CVAT không!)"
                )
        except ValueError:
            warnings.append(f"dòng {line_no}: frame='{frame}' không phải số nguyên")

        per_seq[seq] += 1
        per_track[(seq, track_id)] += 1
        seen_views[(seq, frame, cam)].append(line_no)

    total = len(rows)
    if total > BUDGET_TOTAL:
        errors.append(f"Vượt quỹ tổng: {total}/{BUDGET_TOTAL} lượt")
    for seq, count in sorted(per_seq.items()):
        if count > BUDGET_PER_SEQ:
            errors.append(f"Vượt quỹ sequence: {seq} dùng {count}/{BUDGET_PER_SEQ} lượt")
    for (seq, tid), count in sorted(per_track.items()):
        if count > BUDGET_PER_TRACK:
            errors.append(f"Vượt quỹ track: {seq} track {tid} dùng {count}/{BUDGET_PER_TRACK} lượt")

    dups = {k: v for k, v in seen_views.items() if len(v) > 1}
    for (seq, frame, cam), line_nos in sorted(dups.items()):
        warnings.append(
            f"Trùng ảnh đã mở ({seq}, frame={frame}, cam={cam}) tại các dòng {line_nos} — xem lại ảnh cũ không tốn quỹ!"
        )

    print("=== 1. KIỂM TRA QUỸ & ĐỊNH DẠNG audit_log.csv ===")
    print(f"- Tổng lượt hiện tại : {total}/{BUDGET_TOTAL} (còn lại {BUDGET_TOTAL - total} lượt)")
    if per_seq:
        print("- Theo sequence      : " + ", ".join(f"{s}={c}/{BUDGET_PER_SEQ}" for s, c in sorted(per_seq.items())))
    if per_track:
        top_track, top_n = per_track.most_common(1)[0]
        print(f"- Track nhiều nhất   : {top_track[0]} track {top_track[1]} ({top_n}/{BUDGET_PER_TRACK} lượt)")
    for w in warnings:
        print(f"[CẢNH BÁO] {w}")
    for e in errors:
        print(f"[LỖI] {e}")

    by_seq, flag_warns = load_flags(out_dir, include_holdout=True)
    if by_seq:
        print("\n=== 2. BẢNG PRECISION TỪ flags_*.csv (DÁN VÀO check_report.md) ===")
        print("| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) |")
        print("| --- | --- | ---: | ---: | ---: | ---: | --- |")
        grouped: dict[tuple[str, str], list[dict]] = defaultdict(list)
        empty_seqs = []
        for seq, frows in sorted(by_seq.items()):
            if not frows:
                empty_seqs.append(seq)
            for r in frows:
                grouped[(r["rule"].strip(), seq)].append(r)
        for (rule_name, seq), frows in sorted(grouped.items()):
            total_f = len(frows)
            checked = sum(1 for r in frows if r["checked"].strip() == "yes")
            correct = sum(1 for r in frows if r["checked"].strip() == "yes" and r["correct"].strip() == "yes")
            wrong = sum(1 for r in frows if r["checked"].strip() == "yes" and r["correct"].strip() == "no")
            prec = f"{correct}/{checked}" if checked > 0 else "chưa đánh giá"
            print(f"| {rule_name} | {seq} | {total_f} | {checked} | {correct} | {wrong} | {prec} |")
        if empty_seqs:
            print(f"\nSequence không có cờ: {', '.join(empty_seqs)}")
    else:
        for w in flag_warns:
            print(f"[THÔNG TIN] {w}")

    return 1 if errors else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Công cụ hỗ trợ P3 kiểm tra quỹ audit_log và lập ưu tiên duyệt flags.")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "ket-qua", help="Thư mục chứa kết quả (mặc định: ket-qua)")
    parser.add_argument("--plan", action="store_true", help="Lập danh sách ưu tiên duyệt từ flags_01..04.csv")
    parser.add_argument("--check", action="store_true", help="Kiểm tra audit_log.csv và in bảng precision")
    parser.add_argument("--min-per-rule", type=int, default=3, help="Số cờ tối thiểu mỗi luật (mặc định: 3)")
    parser.add_argument("--reserve-holdout", type=int, default=5, help="Số lượt dự trữ cho sequence_05 (mặc định: 5)")
    args = parser.parse_args()

    if not args.plan and not args.check:
        args.check = True

    code = 0
    if args.plan:
        code |= run_plan(args.out_dir, args.min_per_rule, args.reserve_holdout)
    if args.check:
        code |= run_check(args.out_dir)
    return 1 if code else 0


if __name__ == "__main__":
    raise SystemExit(main())
