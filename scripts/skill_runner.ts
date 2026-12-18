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
