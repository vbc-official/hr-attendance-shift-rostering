#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="073"
SKILL_SLUG="hr-attendance-shift-rostering"
REPO_URL="https://github.com/vbc-official/hr-attendance-shift-rostering.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Đặc thù vận hành doanh nghiệp" "Khối văn phòng (8h/ngày, 40-48h/tuần), khối vận hành theo ca (3 ca 4 kíp) hay làm việc linh hoạt."
  printf '  - %s: %s\n' "Hình thức chấm công" "Máy vân tay, nhận diện khuôn mặt, GPS/App di động, hoặc log đăng nhập hệ thống (đối với Remote)."
  printf '  - %s: %s\n' "Chính sách đi muộn, về sớm, quên chấm công" "Số phút được phép linh hoạt (grace period), quy trình xin xác nhận giải trình công."
  printf '  - %s: %s\n' "Quy định làm việc từ xa (nếu có)" "Số ngày Remote/tuần, khung giờ trực tuyến bắt buộc (Core Hours), yêu cầu bảo mật kết nối."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Quy chế Chấm công, Phân ca và Làm việc từ xa (Remote/Hybrid) hoàn chỉnh."
  printf '%s\n' "2. [ ] Mẫu Lịch phân ca (Shift Roster) đảm bảo đủ 12 giờ nghỉ chuyển ca và 24 giờ nghỉ tuần."
  printf '%s\n' "3. [ ] Lưu đồ quy trình duyệt đơn từ (nghỉ phép, công tác, OT, giải trình công) và lịch chốt công hàng tháng."
  printf '%s\n' "4. [ ] Phụ lục thỏa thuận làm việc từ xa (Remote Work Agreement) về bảo mật và an toàn."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
