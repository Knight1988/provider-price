# So sánh Token/Ngày theo Provider — `claude-sonnet-4-6`

> **Giả định workload:** 80% prompt input + 20% output, tính trên 1 triệu tổng tokens.
>
> **Định nghĩa cache hit:** tỷ lệ của riêng phần prompt input được phục vụ bằng Cache Read. Output không được cache.

---

## 📐 Công thức tính

### OpenClaude

Giá `claude-sonnet-4-6`:

- Input thường: **$3,00/1M tokens**
- Cache Read: **$0,30/1M tokens**
- Output: **$15,00/1M tokens**

Với `h` là tỷ lệ cache hit trên phần input:

```text
Chi phí/1M tổng tokens
= 0,8 × ((1 - h) × $3,00 + h × $0,30) + 0,2 × $15,00
= $5,40 - $2,16h
```

| Cache hit trên input | Input thường | Cache Read | Output | Chi phí/1M tổng tokens |
|---------------------:|-------------:|-----------:|-------:|-------------------------:|
| 0% | 800.000 | 0 | 200.000 | **$5,400** |
| 50% | 400.000 | 400.000 | 200.000 | **$4,320** |
| 90% | 80.000 | 720.000 | 200.000 | **$3,456** |

Các số trên mô tả **steady state**: cache đã tồn tại và request hiện tại đọc được cache. Phí tạo cache lần đầu được tách riêng ở phần [Cache Write và điểm hòa vốn](#-cache-write-và-điểm-hòa-vốn).

### Các provider còn lại

Bảng giá hiện có không cung cấp mức Cache Read tương đương cho `claude-sonnet-4-6` tại Techopenclaw và cổng VIP của Claudible, nên hai provider này giữ nguyên phép tính không cache:

```text
Techopenclaw
= 0,8 × 3 + 0,2 × 7
= 3,8 credit/1M tổng tokens

Claudible VIP
= 0,8 × ☘️3,00 + 0,2 × ☘️15,00
= ☘️5,40/1M tổng tokens

Tokens/ngày
= Budget/ngày ÷ Chi phí/1M × 1.000.000
```

---

## 🧮 OpenClaude theo tỷ lệ cache hit

| Gói | Budget/ngày | 0% cache | 50% cache | 90% cache |
|-----|-------------:|---------:|----------:|----------:|
| VIP-100 | $100 | **~18,5M** | **~23,1M** | **~28,9M** |
| VIP-200 | $200 | **~37,0M** | **~46,3M** | **~57,9M** |

So với 0% cache:

- 50% cache hit giảm chi phí mixed từ **$5,400** xuống **$4,320**, tương đương tăng khoảng **25%** tổng token trong cùng budget.
- 90% cache hit giảm chi phí mixed xuống **$3,456**, tương đương tăng khoảng **56,25%** tổng token trong cùng budget.
- Dù 90% phần input được cache, tổng chi phí không giảm 90% vì 20% output vẫn có giá **$15/1M** và chiếm phần lớn hóa đơn.

---

## 🏆 Bảng so sánh tổng hợp

| Provider | Gói | Giá/tháng (VND) | Budget/ngày | Tokens/ngày |
|----------|-----|-----------------:|-------------:|-------------:|
| 🌐 OpenClaude | VIP-100 — 0% cache | 1.200.000 đ | $100 | **~18,5M** |
| 🌐 OpenClaude | VIP-100 — 50% cache | 1.200.000 đ | $100 | **~23,1M** |
| 🌐 OpenClaude | VIP-100 — 90% cache | 1.200.000 đ | $100 | **~28,9M** |
| 🌐 OpenClaude | VIP-200 — 0% cache | 2.000.000 đ | $200 | **~37,0M** |
| 🌐 OpenClaude | VIP-200 — 50% cache | 2.000.000 đ | $200 | **~46,3M** |
| 🌐 OpenClaude | VIP-200 — 90% cache | 2.000.000 đ | $200 | **~57,9M** |
| 🐾 Techopenclaw | Starter | 299.000 đ | 100 credit | **~26,3M** |
| 🐾 Techopenclaw | Pro | 599.000 đ | 250 credit | **~65,8M** |
| 🐾 Techopenclaw | Ultra | 1.199.000 đ | 600 credit | **~157,9M** |
| 🦊 Claudible | Pro | 760.000 đ | ☘️180 | **~33,3M** |
| 🦊 Claudible | Ultra | 1.680.000 đ | ☘️400 | **~74,1M** |
| 🦊 Claudible | Super Ultra | 3.600.000 đ | ☘️1.000 | **~185,2M** |
| 🦊 Claudible | Custom | 7.200.000 đ | ☘️2.000 | **~370,4M** |

> Các đơn vị `$`, `credit` và `☘️ credit` là hệ thống budget khác nhau. Bảng chỉ quy đổi lượng token theo rate công bố của từng provider, không khẳng định các credit có cùng giá trị tiền tệ hoặc cùng cơ chế reset.

---

## 📊 So sánh cùng mức giá

### Khoảng 600.000–760.000 đ/tháng

| Provider | Gói | Giá/tháng | Tokens/ngày |
|----------|-----|-----------:|-------------:|
| 🐾 Techopenclaw | Pro | 599.000 đ | **~65,8M** |
| 🦊 Claudible | Pro | 760.000 đ | **~33,3M** |

**Techopenclaw Pro** cho khoảng **2×** token/ngày so với Claudible Pro theo rate đã công bố.

### Khoảng 1.200.000–1.680.000 đ/tháng

| Provider | Gói/kịch bản | Giá/tháng | Tokens/ngày |
|----------|--------------|-----------:|-------------:|
| 🌐 OpenClaude | VIP-100 — 0% cache | 1.200.000 đ | **~18,5M** |
| 🌐 OpenClaude | VIP-100 — 50% cache | 1.200.000 đ | **~23,1M** |
| 🌐 OpenClaude | VIP-100 — 90% cache | 1.200.000 đ | **~28,9M** |
| 🐾 Techopenclaw | Ultra | 1.199.000 đ | **~157,9M** |
| 🦊 Claudible | Ultra | 1.680.000 đ | **~74,1M** |

Techopenclaw Ultra so với OpenClaude VIP-100:

| OpenClaude cache hit | Techopenclaw cho nhiều token hơn |
|---------------------:|--------------------------------:|
| 0% | **~8,5×** |
| 50% | **~6,8×** |
| 90% | **~5,5×** |

Cache cải thiện đáng kể lượng token của OpenClaude, nhưng chưa đảo ngược kết quả so sánh với Techopenclaw Ultra theo các rate và giả định này.

---

## 💾 Cache Write và điểm hòa vốn

Giá tạo cache cho `claude-sonnet-4-6`:

| TTL | Cache Write | So với input thường |
|-----|------------:|--------------------:|
| 5 phút | $3,75/1M | 1,25× |
| 1 giờ | $6,00/1M | 2× |

Với cùng một prefix ổn định được tái sử dụng:

```text
5 phút, N request:  1,25 + 0,10 × (N - 1)
1 giờ, N request:   2,00 + 0,10 × (N - 1)
Không cache:        N × 1,00
```

- Cache 5 phút bắt đầu có lợi từ **request thứ hai**: `1,25 + 0,10 = 1,35×`, thấp hơn `2×` nếu không cache.
- Cache 1 giờ bắt đầu có lợi từ **request thứ ba**: `2,00 + 0,20 = 2,20×`, thấp hơn `3×` nếu không cache.
- Nếu prefix không được đọc lại trong TTL, Cache Write làm request đầu đắt hơn mà không tạo ra khoản tiết kiệm.

Tỷ lệ cache hit cao chỉ khả thi khi các request tái sử dụng cùng prefix byte-for-byte trong TTL. Theo dõi thực tế bằng:

- `input_tokens`: input không cache, tính đủ giá.
- `cache_creation_input_tokens`: tokens mới ghi vào cache.
- `cache_read_input_tokens`: tokens đọc từ cache với giá 10% input thường.

Tổng prompt tokens của request:

```text
input_tokens + cache_creation_input_tokens + cache_read_input_tokens
```

---

## 💡 Kết luận

- **OpenClaude:** phù hợp khi cần thanh toán bằng USD/crypto và truy cập model theo giá API. Prompt caching có thể nâng VIP-100 từ khoảng **18,5M** lên **23,1M–28,9M tokens/ngày** nếu đạt 50–90% cache hit trên input.
- **Techopenclaw:** cho lượng token/ngày cao nhất trong các gói gần mức giá 1,2 triệu đồng theo bảng rate hiện tại, kể cả khi OpenClaude đạt 90% cache hit.
- **Claudible:** nằm giữa hai lựa chọn trên về lượng token ở các gói được so sánh; dùng hệ credit và reset riêng.
- Kịch bản 50% hoặc 90% không phải mức giảm giá được đảm bảo. Kết quả thực tế phụ thuộc độ ổn định của prefix, TTL, tần suất request và số Cache Write phát sinh.

> Công thức này giả định đúng 80% input/20% output. Workload có tỷ trọng output cao hơn sẽ hưởng lợi ít hơn từ prompt caching; workload có input dài, ổn định và được tái sử dụng nhiều lần sẽ hưởng lợi nhiều hơn.
