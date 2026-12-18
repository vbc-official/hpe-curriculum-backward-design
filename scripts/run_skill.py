#!/usr/bin/env python3
"""Python runner and input validator for hpe-curriculum-backward-design."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "363",
  "slug": "hpe-curriculum-backward-design",
  "title": "Thiết kế chương trình đào tạo và khung chuẩn đầu ra (Backward Design)",
  "description": "Ứng dụng mô hình Thiết kế ngược (Backward Design - UbD) và Thang đo Bloom để xây dựng khung chương trình đào tạo, chuẩn đầu ra (CLO/PLO), lộ trình đánh giá và giáo án chi tiết cho trung tâm đào tạo hoặc trường học.",
  "category": "Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Chân dung học viên & Trình độ đầu vào",
      "detail": "Độ tuổi, nền tảng kiến thức hiện tại, mục tiêu nghề nghiệp hoặc chứng chỉ học viên cần đạt."
    },
    {
      "field": "Thời lượng & Hình thức đào tạo",
      "detail": "Tổng số giờ học (trực tiếp, trực tuyến hay Blended), số buổi/tuần và thời lượng mỗi buổi."
    },
    {
      "field": "Yêu cầu đầu ra thực tế",
      "detail": "Kỹ năng cụ thể học viên phải làm được sau khóa học hoặc chuẩn bài thi quốc tế/nghề nghiệp cần vượt qua."
    },
    {
      "field": "Tài nguyên & Giới hạn giảng dạy",
      "detail": "Sĩ số lớp tối đa, năng lực giảng viên, công cụ thực hành/phòng lab hoặc nền tảng LMS sẵn có."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Giai đoạn 1 - Xác định Chuẩn đầu ra (Desired Results / CLO)",
      "actions": [
        "Định nghĩa 3-5 Chuẩn đầu ra cốt lõi của khóa học (Course Learning Outcomes) viết theo công thức: Động từ hành động (Bloom) + Nội dung + Điều kiện/Bối cảnh.",
        "Phân tách chuẩn đầu ra thành 3 trụ cột: Kiến thức (Knowledge), Kỹ năng thực hành (Skills) và Thái độ/Năng lực tự chủ (Attitude)."
      ]
    },
    {
      "stepTitle": "Giai đoạn 2 - Xác định Bằng chứng đánh giá (Assessment Evidence)",
      "actions": [
        "Thiết kế bài kiểm tra đầu ra (Capstone Project, thi thực hành, bài thi mô phỏng) trước khi viết bài giảng để đảm bảo đo đúng chuẩn đầu ra.",
        "Xây dựng hệ thống đánh giá quá trình (Formative Assessment) xuyên suốt khóa học (quiz, bài tập tuần, phản hồi 1-1) để phát hiện sớm học viên hổng kiến thức."
      ]
    },
    {
      "stepTitle": "Giai đoạn 3 - Lập Bản đồ chương trình & Kế hoạch giảng dạy (Learning Plan)",
      "actions": [
        "Chia khóa học thành các học phần (Modules) và từng buổi học (Lessons) theo trình tự tăng dần độ khó (Scaffolding), mỗi buổi ánh xạ (Map) trực tiếp vào ít nhất 1 CLO.",
        "Phân bổ thời lượng hợp lý giữa Lý thuyết ngắn gọn (Micro-lecture 20-30%) và Thực hành/Thảo luận/Phản hồi (70-80%) theo nguyên tắc học tập chủ động."
      ]
    },
    {
      "stepTitle": "Biên soạn Đề cương chi tiết (Syllabus) và Giáo án mẫu (Lesson Plan)",
      "actions": [
        "Hoàn thiện Đề cương môn học (Syllabus) gồm mục tiêu, lịch trình từng buổi, tài liệu đọc, quy tắc đánh giá và chính sách hoàn thành.",
        "Soạn Giáo án chi tiết (Lesson Plan) từng buổi theo khung BOPPPS (Bridge-in, Objective, Pre-assessment, Participatory Learning, Post-assessment, Summary)."
      ]
    },
    {
      "stepTitle": "Thẩm định chéo và chạy thử nghiệm (Pilot)",
      "actions": [
        "Kiểm tra ma trận ánh xạ (Curriculum Matrix) để đảm bảo không có bài học thừa (không phục vụ CLO nào) và không có CLO bị bỏ trống.",
        "Chạy thử nghiệm (Pilot) 1 khóa đầu tiên, thu thập điểm số thực tế và khảo sát học viên để tinh chỉnh thời lượng và bài tập."
      ]
    }
  ],
  "rules": [
    "Công thức viết Chuẩn đầu ra (SMART-CLO): [Động từ đo lường được theo Bloom] + [Đối tượng kiến thức/kỹ năng] + [Tiêu chuẩn đạt hoặc Bối cảnh thực hiện].",
    "Nguyên tắc căn chỉnh đồng bộ (Constructive Alignment): Chuẩn đầu ra (CLO) <-> Phương pháp đánh giá (Assessment) <-> Hoạt động giảng dạy (Learning Activities) phải khớp 1-1.",
    "Tỷ lệ vàng giảng dạy kỹ năng thực hành: Tối đa 30% thời gian giảng viên thuyết trình - tối thiểu 70% thời gian học viên thực hành, tương tác và nhận phản hồi."
  ],
  "pitfalls": [
    "Viết mục tiêu khóa học bằng các động từ mơ hồ không đo lường được như 'nắm vững', 'hiểu rõ', 'làm quen với'.",
    "Nhồi nhét quá nhiều nội dung lý thuyết vào ít giờ học khiến giảng viên phải 'chạy giáo án', bỏ qua phần thực hành và phản hồi cho học viên.",
    "Nội dung bài thi cuối khóa không khớp với nội dung đã dạy trên lớp hoặc chỉ kiểm tra ghi nhớ máy móc thay vì năng lực áp dụng."
  ],
  "checklist": [
    "Bản Khung chuẩn đầu ra (CLO) phân tầng theo Thang đo Bloom và 3 trụ cột Năng lực.",
    "Ma trận căn chỉnh đồng bộ (Curriculum Alignment Matrix) giữa CLO - Bài đánh giá - Các buổi học.",
    "Đề cương khóa học chi tiết (Syllabus) hoàn chỉnh sẵn sàng công bố cho học viên/Sở GD&ĐT.",
    "Bộ Giáo án mẫu (Lesson Plan) theo cấu trúc BOPPPS kèm danh sách hoạt động thực hành."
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
