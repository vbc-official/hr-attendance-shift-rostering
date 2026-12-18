#!/usr/bin/env python3
"""Python runner and input validator for hr-attendance-shift-rostering."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "073",
  "slug": "hr-attendance-shift-rostering",
  "title": "Quy chế chấm công, phân ca kíp và làm việc từ xa (Remote/Hybrid)",
  "description": "Xây dựng Quy chế chấm công, sắp xếp ca kíp làm việc (ca ngày, ca đêm, ca gãy) và quy định quản lý làm việc từ xa (Remote/Hybrid) đảm bảo tuân thủ thời giờ làm việc, thời giờ nghỉ ngơi và an toàn lao động theo BLLĐ 2019.",
  "category": "Nhân sự, Lao động, Lương & BHXH 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Đặc thù vận hành doanh nghiệp",
      "detail": "Khối văn phòng (8h/ngày, 40-48h/tuần), khối vận hành theo ca (3 ca 4 kíp) hay làm việc linh hoạt."
    },
    {
      "field": "Hình thức chấm công",
      "detail": "Máy vân tay, nhận diện khuôn mặt, GPS/App di động, hoặc log đăng nhập hệ thống (đối với Remote)."
    },
    {
      "field": "Chính sách đi muộn, về sớm, quên chấm công",
      "detail": "Số phút được phép linh hoạt (grace period), quy trình xin xác nhận giải trình công."
    },
    {
      "field": "Quy định làm việc từ xa (nếu có)",
      "detail": "Số ngày Remote/tuần, khung giờ trực tuyến bắt buộc (Core Hours), yêu cầu bảo mật kết nối."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thiết lập khung thời giờ làm việc và nghỉ ngơi hợp pháp",
      "actions": [
        "Đảm bảo giờ làm việc bình thường <= 8 giờ/ngày và <= 48 giờ/tuần (hoặc <= 10 giờ/ngày nếu làm theo tuần nhưng không quá 48 giờ/tuần; khuyến khích 40 giờ/tuần).",
        "Quy định thời gian nghỉ giữa giờ bắt buộc: >= 30 phút liên tục (nếu làm từ 6 giờ trở lên trong ngày) hoặc >= 45 phút liên tục (nếu làm việc ban đêm)."
      ]
    },
    {
      "stepTitle": "Xây dựng quy tắc phân ca kíp và nghỉ chuyển ca",
      "actions": [
        "Đảm bảo NLĐ làm việc theo ca được nghỉ ít nhất 12 giờ trước khi chuyển sang ca làm việc khác.",
        "Quy định ngày nghỉ hàng tuần tối thiểu 24 giờ liên tục (hoặc bình quân ít nhất 04 ngày nghỉ/tháng nếu do chu kỳ lao động không thể nghỉ hàng tuần)."
      ]
    },
    {
      "stepTitle": "Quy định cơ chế chấm công và xử lý ngoại lệ",
      "actions": [
        "Thiết lập quy trình xin phép nghỉ phép, đi muộn, về sớm, công tác ngoài văn phòng, quên chấm công và hạn chót chốt bảng công hàng tháng.",
        "Lưu ý: Không áp dụng hình thức phạt tiền khi đi muộn; chỉ tính không trả lương cho khoảng thời gian không làm việc hoặc xử lý kỷ luật theo Nội quy lao động nếu tái phạm nhiều lần."
      ]
    },
    {
      "stepTitle": "Thiết kế quy định làm việc từ xa (Remote/Hybrid)",
      "actions": [
        "Quy định rõ khung giờ hiện diện trực tuyến bắt buộc (Core Hours), công cụ giao tiếp, thời hạn phản hồi và cách thức báo cáo đầu ra công việc.",
        "Quy định trách nhiệm bảo đảm an toàn lao động tại nơi làm việc từ xa và bảo mật thiết bị/mạng (VPN)."
      ]
    },
    {
      "stepTitle": "Công bố và đồng bộ với phần mềm tính lương",
      "actions": [
        "Đồng bộ dữ liệu ca làm việc, giờ nghỉ giữa giờ, làm thêm giờ sang bảng lương tự động.",
        "Phổ biến quy chế và hướng dẫn sử dụng hệ thống chấm công cho toàn thể nhân sự."
      ]
    }
  ],
  "rules": [
    "Giờ làm việc ban đêm: Được tính từ 22 giờ đến 06 giờ sáng ngày hôm sau (Điều 106 BLLĐ 2019).",
    "Thời gian nghỉ chuyển ca bắt buộc: Tối thiểu 12 giờ liên tục giữa hai ca làm việc.",
    "Nghỉ giữa giờ: >= 30 phút (ca ngày >= 6h) hoặc >= 45 phút (ca đêm >= 6h) - không tính vào giờ làm việc (trừ trường hợp làm theo ca liên tục từ 6h trở lên thì được tính vào giờ làm việc)."
  ],
  "pitfalls": [
    "Xếp lịch cho nhân viên làm ca tối kết thúc lúc 22h00 rồi sáng hôm sau 06h00 vào ca mới (vi phạm quy định nghỉ chuyển ca tối thiểu 12 giờ).",
    "Đặt quy định 'đi muộn 1 phút phạt 50.000đ / 100.000đ' (vi phạm điều cấm phạt tiền thay xử lý kỷ luật theo Điều 127 BLLĐ 2019).",
    "Cho nhân viên làm việc ca liên tục 8 tiếng nhưng không tính 30-45 phút nghỉ giữa giờ vào thời giờ làm việc theo quy định."
  ],
  "checklist": [
    "Quy chế Chấm công, Phân ca và Làm việc từ xa (Remote/Hybrid) hoàn chỉnh.",
    "Mẫu Lịch phân ca (Shift Roster) đảm bảo đủ 12 giờ nghỉ chuyển ca và 24 giờ nghỉ tuần.",
    "Lưu đồ quy trình duyệt đơn từ (nghỉ phép, công tác, OT, giải trình công) và lịch chốt công hàng tháng.",
    "Phụ lục thỏa thuận làm việc từ xa (Remote Work Agreement) về bảo mật và an toàn."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
