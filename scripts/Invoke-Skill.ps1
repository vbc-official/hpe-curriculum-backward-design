<#
.SYNOPSIS
PowerShell runner for standalone skill repository hpe-curriculum-backward-design.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hpe-curriculum-backward-design'
)

$ErrorActionPreference = 'Stop'
$SkillId = '363'
$SkillSlug = 'hpe-curriculum-backward-design'
$RepoUrl = 'https://github.com/vbc-official/hpe-curriculum-backward-design.git'

$RequiredInputs = @(
    @{ Field = 'Chân dung học viên & Trình độ đầu vào'; Detail = 'Độ tuổi, nền tảng kiến thức hiện tại, mục tiêu nghề nghiệp hoặc chứng chỉ học viên cần đạt.' },
    @{ Field = 'Thời lượng & Hình thức đào tạo'; Detail = 'Tổng số giờ học (trực tiếp, trực tuyến hay Blended), số buổi/tuần và thời lượng mỗi buổi.' },
    @{ Field = 'Yêu cầu đầu ra thực tế'; Detail = 'Kỹ năng cụ thể học viên phải làm được sau khóa học hoặc chuẩn bài thi quốc tế/nghề nghiệp cần vượt qua.' },
    @{ Field = 'Tài nguyên & Giới hạn giảng dạy'; Detail = 'Sĩ số lớp tối đa, năng lực giảng viên, công cụ thực hành/phòng lab hoặc nền tảng LMS sẵn có.' }
)
$Checklist = @(
    'Bản Khung chuẩn đầu ra (CLO) phân tầng theo Thang đo Bloom và 3 trụ cột Năng lực.',
    'Ma trận căn chỉnh đồng bộ (Curriculum Alignment Matrix) giữa CLO - Bài đánh giá - Các buổi học.',
    'Đề cương khóa học chi tiết (Syllabus) hoàn chỉnh sẵn sàng công bố cho học viên/Sở GD&ĐT.',
    'Bộ Giáo án mẫu (Lesson Plan) theo cấu trúc BOPPPS kèm danh sách hoạt động thực hành.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết kế chương trình đào tạo và khung chuẩn đầu ra (Backward Design)'
            Category = 'Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
