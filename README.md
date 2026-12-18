# Thiết kế chương trình đào tạo và khung chuẩn đầu ra (Backward Design)

> **Nhóm chuyên môn:** Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục | **Kho độc lập:** `vbc-official/hpe-curriculum-backward-design` | **Giấy phép:** MIT

Ứng dụng mô hình Thiết kế ngược (Backward Design - UbD) và Thang đo Bloom để xây dựng khung chương trình đào tạo, chuẩn đầu ra (CLO/PLO), lộ trình đánh giá và giáo án chi tiết cho trung tâm đào tạo hoặc trường học.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thiết kế chương trình đào tạo và khung chuẩn đầu ra (Backward Design)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Trung tâm đào tạo, trường học hoặc bộ phận L&D cần xây dựng mới một khóa học/chương trình đào tạo bài bản từ con số 0.
- Cần tái cấu trúc giáo trình hiện tại vì học viên học xong nhưng không làm được việc hoặc không đạt chứng chỉ đầu ra.
- Cần lập Khung chương trình chi tiết có căn cứ sư phạm rõ ràng để nộp thẩm định Sở GD&ĐT hoặc giới thiệu cho đối tác doanh nghiệp.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hpe-curriculum-backward-design` để thực hiện: Thiết kế chương trình đào tạo và khung chuẩn đầu ra (Backward Design)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thiết kế chương trình đào tạo và khung chuẩn đầu ra (Backward Design)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thiết kế chương trình đào tạo và khung chuẩn đầu ra (Backward Design)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Khung trình độ quốc gia Việt Nam (VQF - Quyết định 1982/QĐ-TTg) và nguyên tắc xây dựng chuẩn đầu ra theo Thông tư 17/2021/TT-BGDĐT (tham chiếu chuẩn chương trình).
- Mô hình Thiết kế ngược Understanding by Design (UbD - Grant Wiggins & Jay McTighe) gồm 3 giai đoạn chuẩn quốc tế.
- Thang đo nhận thức Bloom cải tiến (Revised Bloom's Taxonomy: Nhớ - Hiểu - Áp dụng - Phân tích - Đánh giá - Sáng tạo).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Chân dung học viên & Trình độ đầu vào** | Độ tuổi, nền tảng kiến thức hiện tại, mục tiêu nghề nghiệp hoặc chứng chỉ học viên cần đạt. |
| **Thời lượng & Hình thức đào tạo** | Tổng số giờ học (trực tiếp, trực tuyến hay Blended), số buổi/tuần và thời lượng mỗi buổi. |
| **Yêu cầu đầu ra thực tế** | Kỹ năng cụ thể học viên phải làm được sau khóa học hoặc chuẩn bài thi quốc tế/nghề nghiệp cần vượt qua. |
| **Tài nguyên & Giới hạn giảng dạy** | Sĩ số lớp tối đa, năng lực giảng viên, công cụ thực hành/phòng lab hoặc nền tảng LMS sẵn có. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Chân dung học viên & Trình độ đầu vào": "<Độ tuổi, nền tảng kiến thức hiện tại, mục tiêu n>",
  "Thời lượng & Hình thức đào tạo": "<Tổng số giờ học (trực tiếp, trực tuyến hay Blend>",
  "Yêu cầu đầu ra thực tế": "<Kỹ năng cụ thể học viên phải làm được sau khóa h>",
  "Tài nguyên & Giới hạn giảng dạy": "<Sĩ số lớp tối đa, năng lực giảng viên, công cụ t>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Giai đoạn 1 - Xác định Chuẩn đầu ra (Desired Results / CLO)
  - Định nghĩa 3-5 Chuẩn đầu ra cốt lõi của khóa học (Course Learning Outcomes) viết theo công thức: Động từ hành động (Bloom) + Nội dung + Điều kiện/Bối cảnh.
  - Phân tách chuẩn đầu ra thành 3 trụ cột: Kiến thức (Knowledge), Kỹ năng thực hành (Skills) và Thái độ/Năng lực tự chủ (Attitude).

### Bước 2: Giai đoạn 2 - Xác định Bằng chứng đánh giá (Assessment Evidence)
  - Thiết kế bài kiểm tra đầu ra (Capstone Project, thi thực hành, bài thi mô phỏng) trước khi viết bài giảng để đảm bảo đo đúng chuẩn đầu ra.
  - Xây dựng hệ thống đánh giá quá trình (Formative Assessment) xuyên suốt khóa học (quiz, bài tập tuần, phản hồi 1-1) để phát hiện sớm học viên hổng kiến thức.

### Bước 3: Giai đoạn 3 - Lập Bản đồ chương trình & Kế hoạch giảng dạy (Learning Plan)
  - Chia khóa học thành các học phần (Modules) và từng buổi học (Lessons) theo trình tự tăng dần độ khó (Scaffolding), mỗi buổi ánh xạ (Map) trực tiếp vào ít nhất 1 CLO.
  - Phân bổ thời lượng hợp lý giữa Lý thuyết ngắn gọn (Micro-lecture 20-30%) và Thực hành/Thảo luận/Phản hồi (70-80%) theo nguyên tắc học tập chủ động.

### Bước 4: Biên soạn Đề cương chi tiết (Syllabus) và Giáo án mẫu (Lesson Plan)
  - Hoàn thiện Đề cương môn học (Syllabus) gồm mục tiêu, lịch trình từng buổi, tài liệu đọc, quy tắc đánh giá và chính sách hoàn thành.
  - Soạn Giáo án chi tiết (Lesson Plan) từng buổi theo khung BOPPPS (Bridge-in, Objective, Pre-assessment, Participatory Learning, Post-assessment, Summary).

### Bước 5: Thẩm định chéo và chạy thử nghiệm (Pilot)
  - Kiểm tra ma trận ánh xạ (Curriculum Matrix) để đảm bảo không có bài học thừa (không phục vụ CLO nào) và không có CLO bị bỏ trống.
  - Chạy thử nghiệm (Pilot) 1 khóa đầu tiên, thu thập điểm số thực tế và khảo sát học viên để tinh chỉnh thời lượng và bài tập.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Công thức viết Chuẩn đầu ra (SMART-CLO): [Động từ đo lường được theo Bloom] + [Đối tượng kiến thức/kỹ năng] + [Tiêu chuẩn đạt hoặc Bối cảnh thực hiện].
- Nguyên tắc căn chỉnh đồng bộ (Constructive Alignment): Chuẩn đầu ra (CLO) <-> Phương pháp đánh giá (Assessment) <-> Hoạt động giảng dạy (Learning Activities) phải khớp 1-1.
- Tỷ lệ vàng giảng dạy kỹ năng thực hành: Tối đa 30% thời gian giảng viên thuyết trình - tối thiểu 70% thời gian học viên thực hành, tương tác và nhận phản hồi.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Viết mục tiêu khóa học bằng các động từ mơ hồ không đo lường được như 'nắm vững', 'hiểu rõ', 'làm quen với'.
- [!] Nhồi nhét quá nhiều nội dung lý thuyết vào ít giờ học khiến giảng viên phải 'chạy giáo án', bỏ qua phần thực hành và phản hồi cho học viên.
- [!] Nội dung bài thi cuối khóa không khớp với nội dung đã dạy trên lớp hoặc chỉ kiểm tra ghi nhớ máy móc thay vì năng lực áp dụng.

### Checklist đầu ra bắt buộc
- [ ] Bản Khung chuẩn đầu ra (CLO) phân tầng theo Thang đo Bloom và 3 trụ cột Năng lực.
- [ ] Ma trận căn chỉnh đồng bộ (Curriculum Alignment Matrix) giữa CLO - Bài đánh giá - Các buổi học.
- [ ] Đề cương khóa học chi tiết (Syllabus) hoàn chỉnh sẵn sàng công bố cho học viên/Sở GD&ĐT.
- [ ] Bộ Giáo án mẫu (Lesson Plan) theo cấu trúc BOPPPS kèm danh sách hoạt động thực hành.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hpe-curriculum-backward-design.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hpe-curriculum-backward-design` (Windows) hoặc `~/.gemini/config/plugins/hpe-curriculum-backward-design` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hpe-curriculum-backward-design/` vào `.agents/skills/hpe-curriculum-backward-design` hoặc `.claude/skills/hpe-curriculum-backward-design`.

### Cấu trúc tệp trong Repository
```text
hpe-curriculum-backward-design/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hpe-curriculum-backward-design/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
