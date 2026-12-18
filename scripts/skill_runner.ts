import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
