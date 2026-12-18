#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="363"
SKILL_SLUG="hpe-curriculum-backward-design"
REPO_URL="https://github.com/vbc-official/hpe-curriculum-backward-design.git"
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
  printf '  - %s: %s\n' "Chân dung học viên & Trình độ đầu vào" "Độ tuổi, nền tảng kiến thức hiện tại, mục tiêu nghề nghiệp hoặc chứng chỉ học viên cần đạt."
  printf '  - %s: %s\n' "Thời lượng & Hình thức đào tạo" "Tổng số giờ học (trực tiếp, trực tuyến hay Blended), số buổi/tuần và thời lượng mỗi buổi."
  printf '  - %s: %s\n' "Yêu cầu đầu ra thực tế" "Kỹ năng cụ thể học viên phải làm được sau khóa học hoặc chuẩn bài thi quốc tế/nghề nghiệp cần vượt qua."
  printf '  - %s: %s\n' "Tài nguyên & Giới hạn giảng dạy" "Sĩ số lớp tối đa, năng lực giảng viên, công cụ thực hành/phòng lab hoặc nền tảng LMS sẵn có."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản Khung chuẩn đầu ra (CLO) phân tầng theo Thang đo Bloom và 3 trụ cột Năng lực."
  printf '%s\n' "2. [ ] Ma trận căn chỉnh đồng bộ (Curriculum Alignment Matrix) giữa CLO - Bài đánh giá - Các buổi học."
  printf '%s\n' "3. [ ] Đề cương khóa học chi tiết (Syllabus) hoàn chỉnh sẵn sàng công bố cho học viên/Sở GD&ĐT."
  printf '%s\n' "4. [ ] Bộ Giáo án mẫu (Lesson Plan) theo cấu trúc BOPPPS kèm danh sách hoạt động thực hành."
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
