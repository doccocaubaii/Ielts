# Hồ sơ năng lực – Listening
<!-- File của giảng viên (Claude). Nguồn: YouPass (youpass.vn/home#history → tab Listening; 3 tab con: Theo tên bài / Theo dạng câu hỏi / Theo section). Bản sơ bộ do chat "chung" (chat Reading) tạo; chat Listening sẽ đào sâu (Xem lại từng câu sai). -->

_Cập nhật lần cuối: 2026-12-01 · Dữ liệu: 9 full test + ~90 section lẻ (07/2026 – 11/2026), tổng 1.210 câu_

## Cách lấy dữ liệu
- Đăng nhập YouPass sẵn trong trình duyệt tích hợp của app.
- Lịch sử có 10 trang; phân trang là các div, nút sang trang là icon `.lucide-chevron-right` (closest `div.cursor-pointer`). Đọc bằng JS `document.body.innerText`.
- Cột "Thời gian làm bài" không tin được (có bài 01:59:35, 03:54:50 → để tab mở; có bài 00:02:51 cho full test).

## Band ước lượng (quy đổi /40)
| Ngày | Bài | Đúng | Band |
|---|---|---|---|
| 28/07/26 | Orange 15 – Test 1 | 25 | 6.0 |
| 05/09/26 | Orange 15 – Test 2 | 23 | 6.0 |
| 11/09/26 | Orange 15 – Test 3 | 24 | 6.0 |
| 11/09/26 | Orange 15 – Test 4 | 26 | 6.5 |
| 13/09/26 | Orange 16 – Test 3 | 23 | 6.0 |
| 14/09/26 | Orange 16 – Test 4 | 28 | 6.5 |
| 19/09/26 | Orange 17 – Test 4 | 22 (bỏ 7) | 5.5 |
| 03/10/26 | Orange 18 – Test 1 | 12 (bỏ 21, 15') | bỏ dở, không tính |
| 01/11/26 | YouPass Collect Test 1 | 30 | 7.0 |

→ **Band hiện tại ~6.5** (dao động 6.0–7.0). Có tiến bộ: tháng 9 quanh 6.0, tháng 11 lên 30/40. Mới có **1 full test sau đợt luyện section tháng 10**, cần thêm full test để xác nhận.

## Theo section (cộng dồn)
| Section | Câu | Đúng | Tỉ lệ |
|---|---|---|---|
| Section 1 | 540 | 367 | **68%** ⚠️ |
| Section 2 | 210 | 152 | 72% |
| Section 3 | 200 | 136 | 68% |
| Section 4 | 260 | 141 | **54%** 🔴 |

**Section 1 chỉ 68% là bất thường.** Đây là phần dễ nhất, người band 7 thường đạt 9–10/10. Nhiều bài Section 1 cuối tháng 10 chỉ 5/10 (Theatre booking, Temporary Patient Record Form, Winsham Farm, A holiday in the countryside). Giả thuyết: mất điểm ở **chính tả, số, số nhiều (-s), giới hạn số từ**, chứ không phải không nghe được. Cần mở "Xem lại" để kiểm chứng.

## Theo dạng câu hỏi
| Dạng | Câu | Đúng | Tỉ lệ |
|---|---|---|---|
| Matching Features | 9 | 4 | 44% (ít dữ liệu) |
| **Summary/Note/Form Completion** | **715** | 448 | **62.7%** 🔴 (59% tổng số câu) |
| Multiple choice (nhiều đáp án) | 86 | 58 | 67% |
| Gap Filling | 78 | 54 | 69% |
| Matching | 122 | 88 | 72% |
| Map, Diagram Label | 47 | 34 | 72% |
| Multiple Choice (1 đáp án) | 143 | 106 | 74% |

→ Dạng điền từ chiếm phần lớn đề và là chỗ mất điểm nhiều nhất (226 câu sai).

## Điểm yếu (sơ bộ)
| # | Điểm yếu | Bằng chứng | Trạng thái |
|---|---|---|---|
| 1 | Điền từ (completion) | 62.7% trên 715 câu | đang mắc, chưa rõ nguyên nhân |
| 2 | Section 1 thấp bất thường | 68%, nhiều bài 5/10 | nghi do chính tả/số/số nhiều |
| 3 | Section 4 (bài giảng học thuật) | 54% | đang mắc |

Nhận xét chéo: Reading ~8.0 nên **vốn từ không phải vấn đề**. Khoảng cách R 8.0 / L 6.5 cho thấy vấn đề ở **nhận diện âm** (từ quen nhưng nghe không ra, nối âm) và/hoặc chính tả khi điền.

## Phân tích câu sai (2026-12-01, ~75 câu sai từ 28 bài tháng 10–11 + full test 01/11)
Cách lấy: trang "Xem lại" mở tab mới ở `e-learning.youpass.vn/practice/listening/<id>?type=review&answerId=<aid>` (bị chặn popup → ghi đè `window.open` để lấy URL). Trang review có transcript + đáp án dạng `số \n bạn \n → \n đúng`. Có thể nạp nhiều bài qua 1 iframe ẩn cùng origin.

| Loại lỗi | ~Số câu | Ví dụ (bạn → đúng) |
|---|---|---|
| **1. Chính tả** | ~30 (40%) | bussiness ×2, whether→weather ×2, dessert→desert, restaurent, goverment, variaty, programer, childrent, vocalno, silents, soment, hinch, affortable, schycology, tranfertation, Fossile, Engeneers, livingroom |
| **2. Thiếu/sai đuôi -s, -ed** | ~20 (27%) | desk→desks, screen→screens, garden, dimension, keeper, guideline, city→cities, cake, firework, parent, beginner, tourist, river spirit, generation, preserve→preserved, switch off→switched off, tourisms→tourism |
| **3. Bị đánh lạc hướng / chọn sai thông tin** | ~20 (27%) | cups→plates, bag→books, draw→desk, hotel→caravan, cottage→beach, Chinese→Spanish, July→September, 3000→3,450, main street→behind the mall, earning→income, pressure→height |
| **4. Quá số từ / không chép đúng cụm** | ~6 | "large oil paintings" (đề: ONE WORD), "golden frame", "quiet environment", "best position", "above 40"→older than 40 |
| **5. Nghe nhầm âm** | ~7 | share→"sheep", privacy→"plant", youth→"use", exit→"exist", jacket→"jack", số điện thoại/mã đảo chữ số ×3 |

**Kết luận**: khoảng **2/3 câu sai (loại 1+2) là bạn ĐÃ nghe ra nhưng viết sai**. Đây là điểm "cho không", sửa bằng thói quen soát chứ không cần nghe giỏi hơn. Lỗi -s cũng trùng điểm yếu ngữ pháp bên Writing (số ít/số nhiều).
Ước tính: full test 30/40 có ~4–5 câu loại 1+2. Sửa hết → **34–35/40 = 7.5–8.0**. Mục tiêu 7.5–8 của học viên là **khả thi**.

## Nhật ký chép chính tả (dictation)
| Ngày | Bài | Kết quả các chỗ trống | Chính tả | -s/-ed | Rút gọn ('d 've 'll 's 're) | Nghe nhầm |
|---|---|---|---|---|---|---|
| 01/12/26 | [Actual Test] Theatre booking (S1, id 10760; lần đầu 5/10; chi tiết: `ChepChinhTa/2026-12-01_TheatreBooking.md`) | 8/10: sai Q6 "wheel chair"→wheelchair (2 từ, đề ONE WORD), Q9 vegeterian→vegetarian; Q10 pizza (key nhận cả pizza/pizzas) | 10 từ: performance, of course, a lot, wheelchair, vegetarian, probably, idea (viết "ideal"), afraid, brochure, cafe | 10: details, adults, makes, pounds, arrangements, disabled, customers, sounds, wanted, pizzas | ~9: I'd like ×2, you're, we've ×2, you'll, who's, that's, parking's | ~12: well→"where", lots→"a alot", sit→"seat" ×2, stalls→"store", row→"road", whole row→"holdra", them up→"munch", are all→"of all", take down→"take any", though→"there" |
| 10/12/26 | Temporary Patient Record Form (S1, id 10846; chi tiết: `ChepChinhTa/2026-12-10_TemporaryPatientRecordForm.md`) | 6/10: Q4 sprain→sprained, Q6 "ice-bag"→ice pack, Q7 up stair→upstairs, Q10 exersives→exercises | 7: temporary, wrist, can't, upstairs, downstairs, probably, exercises | ~15: treated, sprained, weeks, problems ×2, experiencing, using, hurts, aches, muscles, effects, lots, recovering, effective | ~9: I'm, I'll, I've ×2, it's, that's ×2, it'll be, I'd | ~10: sir→"sure", details→"data", suburb→"sub at", phone→"file", ice pack→"ice-bag", prescribe→"describe", leaflet→"liftless", be effective→"effect" |

**Quy trình chép chính tả (học viên đặt 10/12):** học viên luôn chép vào `ChepChinhTa/ChepChinhTa.md` rồi báo "chép rồi". Giảng viên tự lấy transcript (trang review YouPass), đối chiếu, lưu ra file `ChepChinhTa/<yyyy-mm-dd>_<TenBai>.md` theo khuôn bài Theatre booking, thêm 1 dòng nhật ký ở đây, xóa trắng `ChepChinhTa.md` cho lần sau, commit và push.

Nhận xét 10/12: lỗi -s/-ed tăng mạnh (~15) và đây là lỗi trực tiếp làm mất Q4 (sprained) và Q7 (upstairs). Rút gọn vẫn mất ~9 chỗ, lặp lại y như bài 01/12. Nghe nhầm chia 2 nhóm: (a) từ chưa quen (leaflet, prescribe, suburb, ice pack) là thiếu vốn từ; (b) **từ đã biết mà vẫn nghe nhầm** (học viên xác nhận biết details, phone): details→"data", phone→"file", sir→"sure". Nhóm (b) là lỗi tai: chỉ bắt được phụ âm đầu rồi đoán phần sau, nhất là với từ không nhấn trong câu nói nhanh. Cách sửa: khi chép, nghe lại chỗ nghi ngờ và kiểm tra âm cuối (-ls, -n, -ə) thay vì đoán theo âm đầu. Từ thêm vào sổ chính tả: temporary, wrist, upstairs/downstairs (1 từ), exercises, leaflet, prescribe, suburb, sprained.

Nhận xét 01/12: 2 câu sai đều là chính tả của từ đã nghe ra (đúng loại lỗi 1). Lỗi mới phát hiện: **mất âm yếu của dạng rút gọn** ('d, 've, 'll, 're) và nhầm cặp sit/seat, row/road. Từ cần thêm vào sổ chính tả: wheelchair (1 từ), vegetarian, performance, probably, brochure, afraid, a lot, of course.

## Mục tiêu Listening
- **7.5–8.0** (học viên đặt 2026-12-01). Chiến thuật overall: Reading + Listening "gánh" Writing + Speaking.

## Gợi ý ôn tiếp (cho chat Listening)
1. **Chính tả**: lập sổ từ viết sai (danh sách trên), ôn lặp lại; luyện chép chính tả (dictation) Section 1–4.
2. **Quy tắc soát -s**: mỗi chỗ trống là danh từ → hỏi "đếm được không? có 'some/many/a' trước không?" trước khi chuyển câu.
3. **Đọc kỹ giới hạn số từ** và gạch dưới trước khi nghe.
4. **Đánh lạc hướng**: luyện nhận biết tín hiệu sửa lời (actually, but, sorry, no wait, four actually…), thông tin thứ 2 thường là đáp án.
5. Làm 1–2 full test Cambridge (C19, C20) liền mạch, sau đó tự soát chính tả 10 phút như thi thật.

## Lịch sử cập nhật
- 2026-12-01: thêm nhật ký chép chính tả (Theatre booking).
- 2026-12-02: lưu bản chép đầy đủ + bảng lỗi vào `ChepChinhTa/`.
- 2026-12-01: tạo hồ sơ sơ bộ từ lịch sử YouPass (chat chung).
