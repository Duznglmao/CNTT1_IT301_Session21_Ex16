# Phân tích và thiết kế: đối soát hóa đơn gộp với hai sổ

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `match_brute` | `rooms`, `extras`: hai list `int` **đã xếp tăng dần** (độ dài khác nhau, có thể trùng giá trị); `invoice`: `int` | Cặp `(i, j)` **đầu tiên** theo thứ tự hai vòng lặp với `rooms[i] + extras[j] == invoice`. Ví dụ `(ROOMS, EXTRAS, 900)` → `(3, 2)` | Bẫy 1: một sổ rỗng → vòng lặp không chạy, trả `None`; Bẫy 2: `[400]` và `[400]` với 800 → `(0, 0)` vì hai phần tử nằm ở **hai list khác nhau**; sổ nào rỗng cũng `None`. Không có bẫy "ghép với chính nó" nhưng cũng không được ghép hai khoản **cùng một sổ** |
| `match_two_pointers` | như trên | `((i, j), số bước)`; số bước = số lần tính tổng. `(ROOMS, EXTRAS, 1080)` → `((3, 3), 5)` | Bẫy 1: `match_two_pointers([], EXTRAS, 500)` và `(ROOMS, [], 500)` đều → `(None, 0)` — điều kiện dừng dùng `i < len(rooms)` và `j >= 0`, mỗi con trỏ so với **chính sổ của nó**; Bẫy 3: không khớp → `(None, số bước)` với số bước ≤ n + m (đo trên 150 hóa đơn: lớn nhất 10 ≤ 11) |
| `match_hash` | như trên nhưng **không yêu cầu đã xếp** | Cặp `(i, j)`: duyệt `rooms` từ đầu, tra phần bù trong từ điển `{khoản phụ thu: vị trí đầu tiên}`. `(ROOMS, EXTRAS, 900)` → `(3, 2)`; `[900, 300, 700]` với `[500, 50, 380]` và 1080 → `(2, 2)` (dãy chưa xếp vẫn đúng) | Bẫy 1: sổ `extras` rỗng → từ điển rỗng → `None`; Bẫy 2: hai khoản trùng giá trong `extras` chỉ giữ vị trí đầu; trùng giá giữa hai sổ vẫn là cặp hợp lệ. Bẫy 4: có thể khác cặp của hai hàm kia |
| `match_line` | như trên | `"Hóa đơn 1080: tiền phòng 700 + phụ thu 380, 5 bước"` — lấy cặp **và số bước** từ `match_two_pointers` | Bẫy 1 + 3: `"Hóa đơn 500: không khớp, 0 bước"` khi một sổ rỗng; `"Hóa đơn 2000: không khớp, 6 bước"` khi hóa đơn lớn hơn mọi tổng. Số bước luôn in ra, kể cả khi không khớp |

## 2. Ba giải pháp (ý tưởng, các bước)

**(a) Vét cạn — bản đối chiếu.** Với mỗi khoản tiền phòng, quét toàn bộ sổ phụ thu tìm phần bù:

```text
B1 cho i từ 0 đến n-1:
B2     cho j từ 0 đến m-1:
B3         nếu rooms[i] + extras[j] == invoice: tra (i, j)
B4 het hai vong: tra None
```
Đúng với mọi dữ liệu (kể cả chưa xếp) nhưng phải xét n·m cặp — 200.000 × 200.000 = 40 tỷ cặp.

**(b) Hai con trỏ trên hai list.** Tận dụng việc **cả hai sổ đã xếp**: `i` đứng đầu sổ tiền phòng (khoản nhỏ nhất), `j` đứng cuối sổ phụ thu (khoản lớn nhất), mỗi bước tính một tổng rồi quyết định bỏ khoản nào:

```text
B1 i = 0 ; j = m - 1 ; so_buoc = 0
B2 khi i < n và j >= 0:
B3     so_buoc += 1 ; tong = rooms[i] + extras[j]
B4     nếu tong == invoice: tra ((i, j), so_buoc)
B5     nếu tong <  invoice: i += 1      # rooms[i] không ghép được với khoản nào còn lại
B6     ngược lại:           j -= 1      # extras[j] không ghép được với khoản nào còn lại
B7 het vong: tra (None, so_buoc)
```
Mỗi bước loại được ít nhất một khoản nên tối đa n + m bước.

**(c) Bảng băm.** Đổi điều kiện "đã xếp" lấy bộ nhớ — ghi cả sổ phụ thu vào từ điển rồi duyệt sổ tiền phòng một lượt:

```text
B1 vi_tri = {}
B2 cho j, extra trong extras: nếu extra chưa có thì vi_tri[extra] = j   # giữ vị trí đầu tiên
B3 cho i, room trong rooms:
B4     can = invoice - room
B5     nếu can trong vi_tri: tra (i, vi_tri[can])
B6 het vong: tra None
```
Không cần sắp xếp, không cần biết hai sổ dài bao nhiêu, dùng được khi chỉ một sổ đã xếp.

## 3. Lưu đồ và chạy tay hai con trỏ (hóa đơn 1080, 900)

```mermaid
flowchart TD
    A["match_two_pointers rooms extras invoice"] --> B["i = 0 ; j = len(extras) - 1 ; so_buoc = 0"]
    B --> C{"i < len(rooms) va j >= 0?"}
    C -- không --> Z["tra (None, so_buoc)"]
    C -- có --> D["so_buoc += 1 ; tong = rooms[i] + extras[j]"]
    D --> E{"tong == invoice?"}
    E -- có --> F["tra ((i, j), so_buoc)"]
    E -- không --> G{"tong < invoice?"}
    G -- có --> H["i += 1"] --> C
    G -- không --> I["j -= 1"] --> C
```

Kịch bản: `rooms = [300, 450, 450, 700, 900, 1200]`, `extras = [50, 120, 200, 380, 500]`. Bảng lấy từ lượt chạy thật có ghi vết.

**Hóa đơn 1080** — khớp sau 5 bước, `((3, 3), 5)`:

| Bước | i | j | rooms[i] + extras[j] | So với hóa đơn | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 300 + 500 = 800 | nhỏ hơn | i += 1 |
| 2 | 1 | 4 | 450 + 500 = 950 | nhỏ hơn | i += 1 |
| 3 | 2 | 4 | 450 + 500 = 950 | nhỏ hơn | i += 1 |
| 4 | 3 | 4 | 700 + 500 = 1200 | lớn hơn | j -= 1 |
| 5 | 3 | 3 | 700 + 380 = **1080** | bằng | dừng, trả (3, 3) |

**Hóa đơn 900** — khớp sau 6 bước, `((3, 2), 6)`:

| Bước | i | j | rooms[i] + extras[j] | So với hóa đơn | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 300 + 500 = 800 | nhỏ hơn | i += 1 |
| 2 | 1 | 4 | 450 + 500 = 950 | lớn hơn | j -= 1 |
| 3 | 1 | 3 | 450 + 380 = 830 | nhỏ hơn | i += 1 |
| 4 | 2 | 3 | 450 + 380 = 830 | nhỏ hơn | i += 1 |
| 5 | 3 | 3 | 700 + 380 = 1080 | lớn hơn | j -= 1 |
| 6 | 3 | 2 | 700 + 200 = **900** | bằng | dừng, trả (3, 2) |

Ba hóa đơn còn lại của kịch bản: 500 → `((0, 2), 3)`, 2000 → `(None, 6)`, 100 → `(None, 5)`. Cả ba hàm đều cùng kết luận "khớp/không khớp" trên cả 5 hóa đơn; với dữ liệu ngẫu nhiên thì cặp có thể khác nhau (bẫy 4).

## 4. Vì sao bỏ được một khoản; vì sao j đi từ cuối

**Tổng nhỏ hơn hóa đơn ⟹ bỏ `rooms[i]`.** Khi đó `rooms[i] + extras[j] < invoice`. Sổ phụ thu đã xếp tăng dần và `j` đang ở khoản **lớn nhất chưa bị loại**, nên mọi khoản phụ thu còn lại đều `≤ extras[j]`. Vì thế `rooms[i] + extras[k] ≤ rooms[i] + extras[j] < invoice` với mọi `k ≤ j`: khoản tiền phòng này không thể ghép với bất kỳ khoản phụ thu nào phía sau — bỏ `i` là an toàn, và đó là lý do `i += 1` không bỏ sót nghiệm.

**Tổng lớn hơn hóa đơn ⟹ bỏ `extras[j]`.** Khi đó `rooms[i] + extras[j] > invoice`. Sổ tiền phòng đã xếp tăng dần và `i` đang ở khoản **nhỏ nhất chưa bị loại**, nên mọi khoản tiền phòng còn lại đều `≥ rooms[i]`, tức `rooms[k] + extras[j] ≥ rooms[i] + extras[j] > invoice` với mọi `k ≥ i`: khoản phụ thu này quá lớn với mọi khoản tiền phòng phía sau — `j -= 1` không bỏ sót nghiệm.

Nhờ hai lập luận trên, mỗi bước loại vĩnh viễn một khoản khỏi mặt phẳng nghiệm; sau ≤ n + m bước thì hoặc tìm thấy hoặc chứng minh không có cặp.

**Vì sao `j` phải bắt đầu từ cuối.** Mỗi bước phải **điều khiển được hướng đi của tổng**: muốn tăng thì dịch `i` sang phải, muốn giảm thì dịch `j` sang trái. `i` từ đầu luôn là hướng tăng; nếu `j` cũng từ đầu thì mọi chuyển động đều làm tổng **tăng** — khi đã vượt quá hóa đơn thì không còn nước nào hạ xuống, thuật toán không thể "quay lại".

Chạy thử hai biến thể cùng-đi-từ-đầu trên đúng kịch bản, hóa đơn 1080 (đáp án thật là `(3, 3)`):

| Biến thể | Quy tắc dịch | Kết quả đo được | Chuyện gì hỏng |
|---|---|---|---|
| `j` từ đầu, tổng nhỏ thì tăng `j` | nhỏ → `j += 1`, lớn → `i += 1` | `(None, 5)` | `i` vẫn ở 300 trong khi `j` đi hết 5 khoản phụ thu (5 bước) rồi thoát vòng — chưa từng thử 700 + 380 |
| `i` từ đầu, tổng nhỏ thì tăng `i` | nhỏ → `i += 1`, lớn → `j += 1` | `(None, 10)` | Sau 6 bước `i` đã sang cuối sổ (1200 + 50 = 1250 > 1080); từ đó chỉ còn `j += 1` làm tổng **lớn thêm**, nên đi hết sổ phụ thu mà không hạ được xuống |
| Bản đúng: `j` từ cuối | nhỏ → `i += 1`, lớn → `j -= 1` | `((3, 3), 5)` | tổng luôn dịch được cả hai chiều nên hai con trỏ "siết" vào nghiệm |

Với hóa đơn 500, biến thể tăng `i` còn trả `(1, 0)` — tổng 450 + 50 = 500, một cặp hợp lệ nhưng khác cặp `(0, 2)` của bản chuẩn; còn với 1080 và 900 thì cả hai biến thể đều **báo không khớp** trong khi thực tế có nghiệm. Đó là sai thật, không chỉ khác cách chọn cặp.

## 5. Bảng so sánh

| Tiêu chí | Vét cạn | Hai con trỏ | Bảng băm |
|---|---|---|---|
| Thời gian | O(n·m) — 40 tỷ cặp ở 200.000 × 200.000 | O(n + m) — mỗi bước loại một khoản | O(n + m) — một lượt ghi, một lượt tra |
| Bộ nhớ phụ | O(1) | O(1) | O(m) từ điển: **20,3 MB** cho 200.000 khoản phụ thu |
| Điều kiện dữ liệu | Không cần xếp | **Bắt buộc** hai sổ đã xếp tăng dần | Không cần xếp |
| Số bước trên kịch bản | tới n·m = 30 cặp trên kịch bản; đủ n·m khi không khớp | 1080: 5, 500: 3, 900: 6, 2000: 6, 100: 5 (≤ n + m = 11) | 5 ghi + ≤ 6 tra; từ điển dựng lại mỗi lần gọi |
| Phù hợp 200.000 khoản | Không: đo 2.000 × 200.000 = 400M cặp mất **21,1 s** → 40 tỷ cặp ước **~2.100 giây (~35 phút)** | Đạt: **27,3 ms** (200.005 bước, không khớp) và 27,0 ms (200.000 bước, khớp cặp cuối) | Đạt: **44,0 ms** không khớp, 42,3 ms khớp — nhanh gấp ~1,6 lần nhưng lâu hơn hai con trỏ vì phải ghi 200.000 mục |

Lựa chọn và lý do: hai sổ đều được xuất **đã xếp tăng dần** từ hai hệ thống, nên dùng **hai con trỏ** cho đối soát cuối kỳ — O(n + m) thời gian, O(1) bộ nhớ (không cấp thêm 20 MB cho từ điển khi phải chạy trên hàng trăm nghìn khoản), lại trả kèm số bước để kế toán biết hệ thống đã xét bao nhiêu tổng. Giữ **bảng băm** làm phương án dự phòng cho các dữ liệu chưa xếp hoặc chỉ một sổ được xếp (kịch bản `match_hash([900, 300, 700], [500, 50, 380], 1080) == (2, 2)` chứng minh nó không phụ thuộc thứ tự), và cho trường hợp một hóa đơn phải tra lại trên cùng sổ nhiều lần thì dựng từ điển một lần dùng nhiều lần. Giữ **vét cạn** vì hai lý do: nó là bản đối chiếu để kiểm hai hàm kia không bỏ sót (test 500 bộ ngẫu nhiên so kết luận `None` của ba hàm), và nó là phương án đúng duy nhất khi cả hai sổ đều chưa xếp **và** không được cấp thêm bộ nhớ.

## 6. Bộ dữ liệu thử

Mong đợi tính tay: phải tìm ra một khoản ở mỗi sổ có đúng tổng; sổ rỗng thì không khớp; hai khoản cùng nằm trong **một** sổ không được ghép với nhau. Kết quả là giá trị trả về thật của ba hàm.

| Đầu vào | Mong đợi | Vét cạn | Hai con trỏ | Bảng băm |
|---|---|---|---|---|
| `ROOMS, EXTRAS, 1080` | khớp, tổng 700 + 380 | `(3, 3)` | `((3, 3), 5)` | `(3, 3)` |
| `ROOMS, EXTRAS, 500` | khớp, tổng 300 + 200 | `(0, 2)` | `((0, 2), 3)` | `(0, 2)` |
| `ROOMS, EXTRAS, 2000` | không khớp (lớn hơn mọi tổng, max 1700) | `None` | `(None, 6)` | `None` |
| `ROOMS, EXTRAS, 100` | không khớp (nhỏ hơn mọi tổng, min 350) | `None` | `(None, 5)` | `None` |
| `[], EXTRAS, 500` (bẫy 1) | không khớp, 0 bước | `None` | `(None, 0)` | `None` |
| `ROOMS, [], 500` (bẫy 1) | không khớp, 0 bước | `None` | `(None, 0)` | `None` |
| `[400], [400], 800` (bẫy 2) | khớp `(0, 0)`, 1 bước | `(0, 0)` | `((0, 0), 1)` | `(0, 0)` |
| `[400, 400], [100], 800` (bẫy 2) | không khớp — hai khoản 400 cùng sổ | `None` | `(None, 2)` | `None` |
| `[100], [1..9], 105` (bẫy 1, độ dài khác nhau) | khớp `(0, 4)` = 100 + 5 | `(0, 4)` | `((0, 4), 5)` | `(0, 4)` |
| `[900, 300, 700], [500, 50, 380], 1080` (chưa xếp) | sổ tiền phòng chưa xếp, nghiệm thật là 700 + 380 | `(2, 2)` | `(None, 4)`* | `(2, 2)` |

\* Dòng cuối cho thấy đúng điều kiện dữ liệu của hai con trỏ: trên sổ chưa xếp, bước 1 tính 900 + 380 = 1280 > 1080 nên hạ `j` xuống khoản 50, và khoản 380 — phần tử phải ghép với 700 — bị loại vĩnh viễn dù nghiệm vẫn còn. Hàm trả "không khớp, 4 bước" (`match_line` in ra đúng như vậy), tức là **sai kết luận**, không chỉ khác cách chọn cặp. Vét cạn và bảng băm không có ràng buộc xếp trước nên vẫn trả `(2, 2)`.

Phiên bản Python, máy đo: Python 3.14.10 (GCC 16.2.1), 13th Gen Intel Core i5-13420H, Linux x86_64, 23 GB RAM. `pytest -q` xanh cả 7 test; `python doi_soat_hai_so.py` in đúng 7 dòng kịch bản của đề (5 dòng đối soát, 1 dòng so vét cạn/bảng băm, 1 dòng bẫy sổ rỗng).
