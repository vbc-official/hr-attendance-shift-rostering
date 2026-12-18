---
name: hr-attendance-shift-rostering
description: >-
  Kích hoạt khi: Khi doanh nghiệp vận hành mô hình làm việc theo ca kíp (sản xuất, bán lẻ, F&B, CSKH 24/7). Xây dựng Quy chế chấm công, sắp xếp ca kíp làm việc (ca ngày, ca đêm, ca gãy) và quy định quản lý làm việc từ xa (Remote/Hybrid) đảm bảo tuân thủ thời giờ làm việc, thời giờ nghỉ ngơi và an toàn lao động theo BLLĐ 2019. Đầu ra: Quy chế Chấm công, Phân ca và Làm việc từ xa (Remote/Hybrid) hoàn chỉnh.
---

# Quy chế chấm công, phân ca kíp và làm việc từ xa (Remote/Hybrid)

> **Nhóm chuyên môn:** Nhân sự, Lao động, Lương & BHXH 2026 | **Repository:** `vbc-official/hr-attendance-shift-rostering`

## 1. Khi nào kích hoạt
- Khi doanh nghiệp vận hành mô hình làm việc theo ca kíp (sản xuất, bán lẻ, F&B, CSKH 24/7).
- Khi áp dụng mô hình làm việc linh hoạt (Hybrid/Remote) và cần cơ sở kiểm soát giờ công, tính OT và kỷ luật đi muộn/về sớm.
- Khi cần tích hợp quy định chấm công hợp lệ vào hệ thống tính lương và Nội quy lao động.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Bộ luật Lao động 2019 (Điều 105 đến Điều 111 về thời giờ làm việc bình thường, làm việc ban đêm, nghỉ giữa giờ, nghỉ chuyển ca, nghỉ hằng tuần).
- Nghị định 145/2020/NĐ-CP (Điều 58 đến Điều 64 hướng dẫn chi tiết thời giờ làm việc, nghỉ ngơi).
- Bộ luật Lao động 2019 (Điều 127 về nghiêm cấm phạt tiền, cắt lương thay cho xử lý kỷ luật lao động).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Đặc thù vận hành doanh nghiệp** | Khối văn phòng (8h/ngày, 40-48h/tuần), khối vận hành theo ca (3 ca 4 kíp) hay làm việc linh hoạt. |
| **Hình thức chấm công** | Máy vân tay, nhận diện khuôn mặt, GPS/App di động, hoặc log đăng nhập hệ thống (đối với Remote). |
| **Chính sách đi muộn, về sớm, quên chấm công** | Số phút được phép linh hoạt (grace period), quy trình xin xác nhận giải trình công. |
| **Quy định làm việc từ xa (nếu có)** | Số ngày Remote/tuần, khung giờ trực tuyến bắt buộc (Core Hours), yêu cầu bảo mật kết nối. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Thiết lập khung thời giờ làm việc và nghỉ ngơi hợp pháp
  - Đảm bảo giờ làm việc bình thường <= 8 giờ/ngày và <= 48 giờ/tuần (hoặc <= 10 giờ/ngày nếu làm theo tuần nhưng không quá 48 giờ/tuần; khuyến khích 40 giờ/tuần).
  - Quy định thời gian nghỉ giữa giờ bắt buộc: >= 30 phút liên tục (nếu làm từ 6 giờ trở lên trong ngày) hoặc >= 45 phút liên tục (nếu làm việc ban đêm).

### Bước 2: Xây dựng quy tắc phân ca kíp và nghỉ chuyển ca
  - Đảm bảo NLĐ làm việc theo ca được nghỉ ít nhất 12 giờ trước khi chuyển sang ca làm việc khác.
  - Quy định ngày nghỉ hàng tuần tối thiểu 24 giờ liên tục (hoặc bình quân ít nhất 04 ngày nghỉ/tháng nếu do chu kỳ lao động không thể nghỉ hàng tuần).

### Bước 3: Quy định cơ chế chấm công và xử lý ngoại lệ
  - Thiết lập quy trình xin phép nghỉ phép, đi muộn, về sớm, công tác ngoài văn phòng, quên chấm công và hạn chót chốt bảng công hàng tháng.
  - Lưu ý: Không áp dụng hình thức phạt tiền khi đi muộn; chỉ tính không trả lương cho khoảng thời gian không làm việc hoặc xử lý kỷ luật theo Nội quy lao động nếu tái phạm nhiều lần.

### Bước 4: Thiết kế quy định làm việc từ xa (Remote/Hybrid)
  - Quy định rõ khung giờ hiện diện trực tuyến bắt buộc (Core Hours), công cụ giao tiếp, thời hạn phản hồi và cách thức báo cáo đầu ra công việc.
  - Quy định trách nhiệm bảo đảm an toàn lao động tại nơi làm việc từ xa và bảo mật thiết bị/mạng (VPN).

### Bước 5: Công bố và đồng bộ với phần mềm tính lương
  - Đồng bộ dữ liệu ca làm việc, giờ nghỉ giữa giờ, làm thêm giờ sang bảng lương tự động.
  - Phổ biến quy chế và hướng dẫn sử dụng hệ thống chấm công cho toàn thể nhân sự.

## 5. Công thức & Quy tắc kiểm soát
- Giờ làm việc ban đêm: Được tính từ 22 giờ đến 06 giờ sáng ngày hôm sau (Điều 106 BLLĐ 2019).
- Thời gian nghỉ chuyển ca bắt buộc: Tối thiểu 12 giờ liên tục giữa hai ca làm việc.
- Nghỉ giữa giờ: >= 30 phút (ca ngày >= 6h) hoặc >= 45 phút (ca đêm >= 6h) - không tính vào giờ làm việc (trừ trường hợp làm theo ca liên tục từ 6h trở lên thì được tính vào giờ làm việc).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Xếp lịch cho nhân viên làm ca tối kết thúc lúc 22h00 rồi sáng hôm sau 06h00 vào ca mới (vi phạm quy định nghỉ chuyển ca tối thiểu 12 giờ).
- [!] Đặt quy định 'đi muộn 1 phút phạt 50.000đ / 100.000đ' (vi phạm điều cấm phạt tiền thay xử lý kỷ luật theo Điều 127 BLLĐ 2019).
- [!] Cho nhân viên làm việc ca liên tục 8 tiếng nhưng không tính 30-45 phút nghỉ giữa giờ vào thời giờ làm việc theo quy định.

### Checklist đầu ra bắt buộc
- [ ] Quy chế Chấm công, Phân ca và Làm việc từ xa (Remote/Hybrid) hoàn chỉnh.
- [ ] Mẫu Lịch phân ca (Shift Roster) đảm bảo đủ 12 giờ nghỉ chuyển ca và 24 giờ nghỉ tuần.
- [ ] Lưu đồ quy trình duyệt đơn từ (nghỉ phép, công tác, OT, giải trình công) và lịch chốt công hàng tháng.
- [ ] Phụ lục thỏa thuận làm việc từ xa (Remote Work Agreement) về bảo mật và an toàn.
