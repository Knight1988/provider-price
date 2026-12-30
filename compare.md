# So sánh giá và quota theo Provider — Claude & GPT Sol

> **TrollLLM thêm 2026-12-25 (chỉ PAYG):** mục Pay-as-you-go bên dưới đã tính lại.
>
> **Cập nhật 2026-12-30:** thêm **MartLLM** và **OpenGateway** (PAYG, USD thực) vào bảng xếp hạng PAYG; thêm family filter **DeepSeek** trên site. Giá MartLLM lấy từ `api.martllm.com/v1/models/*` (marketplace, `offers_now` / `paid_7d`); OpenGateway từ `apis.opengateway.ai/v1/models` (schedule price, ultrafast có thay đổi giá theo giờ).
>
> **Cập nhật 2026-12-29:** bảng **Top rẻ nhất** tính lại toàn bộ sau khi Techopenclaw bỏ subscription; giá PAYG Techopenclaw lấy từ `/api/site` mới (83 model chat, gồm biến thể tier3/standard). Các phần phía sau (Sol Experiential, Claude Tech vs Claudible, PAYG IR vs Tech, Selora) là snapshot 2026-10-26 / 2026-12-04 / 2026-12-25, **chưa tính lại** — bảng so sánh cũ có thể chứa giá Techopenclaw không còn đúng (sub đã bỏ, output Sol tăng).
>
> **Rà soát:** 2026-12-29 (Techopenclaw bỏ sub, PAYG only; **OpenClaude mở lại** — `/api/models` + `/api/payment/plan-pricing` public). Snapshot gốc 2026-10-26; Claudible/Experiential/Selora/InfinityRouter/TrollLLM giữ giá 2026-12-25; OpenClaude cập nhật 2026-12-29.
>
> **Giả định workload:** 80% prompt input + 20% output, tính trên 1 triệu tổng tokens.
>
> **Định nghĩa cache hit:** tỷ lệ của riêng phần prompt input được phục vụ bằng Cache Read. Output không được cache.

---

## 🏆 Top rẻ nhất — cập nhật 2026-12-29

> **Thay đổi lớn:** Techopenclaw **đã bỏ subscription** (PAYG only, 100₫/credit). Toàn bộ hàng Techopenclaw ở bảng sub đã bị gỡ; bảng sub chỉ còn Selora / Claudible / Experiential.
>
> **Cách tính:** workload 80% input / 20% output, 1M tổng tokens, **không cache** (cột "80% cache hit" là steady-state, chỉ provider có Cache Read riêng mới giảm). Tỷ giá tham chiếu **26.000 ₫/USD**.
>
> **Sub** = chi phí hiệu dụng khi dùng **hết quota** của gói rẻ nhất/credit: Claudible Super Ultra 3.600.000₫/(1.000 cr×30) = 120₫/cr; Selora Lunar $10 chia cap tuần $420 ×30/7; Experiential credit = ½ phí gói (Pro $20 → $10 usage) nên model tính phí ≈ 2× list. **PAYG** = trả theo token, không cam kết.
>
> **Loại khỏi bảng:** endpoint `down`/`degraded`, InfinityRouter subscription (quota không công bố), OpenClaude subscription (đơn vị quota top-up/VIP chưa đối chiếu request thật — chỉ dùng giá niêm yết USD), và Techopenclaw model có tỉ lệ thành công 7 ngày <95% (`kimi-k3` 20%, `gemma-4-26b…uncensored` 24%, `gemini-4-neon` 56%, `claude-opus-4-6` 87%, `deepseek-v4.1-flash-1017` 67%, `gemini-flash-3.8-high` 89%…). `no_data` = chưa đủ mẫu traffic, không phải outage — giá tier3/standard đa số ở nhóm này, xếp hạng lạc quan.
>
> **MartLLM / OpenGateway (2026-12-30):** MartLLM là marketplace — giá `offers_now` = offer rẻ nhất hiện tại, `paid_7d` = trung bình người mua trả trong 7 ngày; range rộng, có thể biến động mạnh. OpenGateway là schedule price theo giờ (ultrafast giảm từ −70% → −40% → −60% trong ngày). Cả hai đều PAYG USD thực, không có subscription.
>
> **Độ tin cậy:** Selora ghi giá không nhất quán (zoo vs matrix) — dùng giá zoo cao hơn, coi là ước lượng lạc quan, chưa kiểm thử API. Experiential gói tháng chỉ cấp credit bằng ½ phí nên rất đắt với model tính phí. Techopenclaw tier3/standard là upstream tier khác, giá và độ ổn định khác kênh thường.

### Subscription (gói tháng, dùng hết quota)

#### Tất cả model

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Selora | Lunar $10 (trần tuần $420) | `glm-5.3-flash` | 0.3 / 0.6 $ | $0.0020 | 52 | $0.0020 | giá zoo; cap USD rolling |
| 2 | Selora | Lunar $10 (trần tuần $420) | `gpt-5-6-luna` | 0.2 / 1.2 $ | $0.0022 | 58 | $0.0022 | giá zoo; cap USD rolling |
| 3 | Selora | Lunar $10 (trần tuần $420) | `claude-haiku-4-5` · `glm-5.3` | 1 / 5 · 1.5 / 3 $ | $0.0100 | 260 | $0.0100 | gộp giá trùng |
| 4 | Claudible | Super Ultra 3.6M₫ (120₫/cr) · cc | `claude-haiku-5-5` | 2 / 7 cr | $0.0138 | 360 | $0.0138 | endpoint cc |
| 5 | Selora | Lunar $10 (trần tuần $420) | `claude-sonnet-5` | 2 / 10 $ | $0.0200 | 520 | $0.0200 | giá zoo |
| 6 | Claudible | Super Ultra 3.6M₫ (120₫/cr) · vip | `claude-haiku-4-5` · `claude-haiku-5-5` | 3 / 15 · 3 / 15 cr | $0.0249 | 648 | $0.0170 | endpoint vip |
| 7 | Selora | Lunar $10 (trần tuần $420) | `kimi-k3` | 3 / 15 $ | $0.0300 | 780 | $0.0300 | giá zoo |
| 8 | Selora | Lunar $10 (trần tuần $420) | `claude-opus-5-5` | 5 / 10 $ | $0.0333 | 867 | $0.0333 | zoo $5/$10; flagship $2/$10 |
| 9 | Selora | Lunar $10 (trần tuần $420) | `gpt-5-6-sol` | 4 / 20 $ | $0.0400 | 1,040 | $0.0400 |  |
| 10 | Claudible | Super Ultra 3.6M₫ (120₫/cr) · cn | `deepseek-flash` · `deepseek-v4-flash` · `mimo-v2.5` | 8 / 16 cr | $0.0443 | 1,152 | $0.0443 | endpoint cn |

#### Opus (mọi phiên bản `claude-opus-*`)

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Selora | Lunar $10 (trần tuần $420) | `claude-opus-5-5` | 5 / 10 $ | $0.0333 | 867 | $0.0333 | zoo $5/$10; flagship $2/$10 |
| 2 | Selora | Lunar $10 (trần tuần $420) | `claude-opus-5` · `claude-opus-4-8` · `claude-opus-4-7` · `claude-opus-4-6` | 5 / 25 $ | $0.0500 | 1,300 | $0.0500 |  |
| 3 | Claudible | Super Ultra 3.6M₫ (120₫/cr) · vip | `claude-opus-4-6` · `claude-opus-4-7` · `claude-opus-4-8` · `claude-opus-5` | 20 / 50 cr | $0.1200 | 3,120 | $0.0668 | cache 2 cr read |
| 4 | Claudible | Super Ultra 3.6M₫ (120₫/cr) · cc | `claude-opus-5-5` | 50 / 250 cr | $0.4154 | 10,800 | — | preview; không cache công bố |
| 5 | Experiential | Pro $20 (credit = ½ phí) | `claude-opus-5.6` · `claude-opus-5.5` | 4 / 20 $ | $14.40 | 374,400 | $9.54 | credit = ½ phí |
| 6 | Experiential | Pro $20 (credit = ½ phí) | `claude-opus-5` · `claude-opus-4.8` · `claude-opus-4.7` · `claude-opus-4.6` | 5 / 25 $ | $18.00 | 468,000 | $12.24 | credit = ½ phí |

#### Astra (`gpt-*-astra`)

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Selora | Lunar $10 (trần tuần $420) | `gpt-6-astra` | 5 / 25 $ | $0.0500 | 1,300 | $0.0500 | zoo $5/$25; matrix $2/$10 |
| 2 | Experiential | Pro $20 (credit = ½ phí) | `gpt-6.3-astra` · `gpt-6.2-astra` | 8 / 40 $ | $28.80 | 748,800 | $19.07 | credit = ½ phí |
| 3 | Experiential | Pro $20 (credit = ½ phí) | `gpt-6-astra` | 10 / 50 $ | $36.00 | 936,000 | $24.48 | credit = ½ phí |

#### Sol (`gpt-*-sol`)

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Selora | Lunar $10 (trần tuần $420) | `gpt-5-6-sol` | 4 / 20 $ | $0.0400 | 1,040 | $0.0400 |  |
| 2 | Experiential | Pro $20 (credit = ½ phí) | `gpt-6.2-sol` · `gpt-6.1-sol` · `gpt-6-sol` | 2 / 10 $ | $7.20 | 187,200 | $4.77 | OpenAI route ≤272K; credit = ½ phí |
| 3 | Experiential | Pro $20 (credit = ½ phí) | `gpt-5.6-sol` | 4 / 20 $ | $14.40 | 374,400 | $9.79 | OpenAI route ≤272K; credit = ½ phí |

### Pay-as-you-go

#### Tất cả model

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | InfinityRouter | PAYG · tier thấp nhất | `deepseek-v4.1-flash-1214` | 0.0027 / 0.0108 $ | $0.0043 | 112 | $0.0026 | sau khi hết quota 12h/7-day |
| 2 | MartLLM | PAYG · offers now | `deepseek/deepseek-v4.1-flash-1017` | 0.0040 / 0.0161 $ | $0.0064 | 167 | $0.0046 | marketplace, giá biến động |
| 3 | MartLLM | PAYG · offers now | `deepseek/deepseek-v4.1-flash` | 0.0047 / 0.0169 $ | $0.0072 | 187 | $0.0049 | marketplace, giá biến động |
| 4 | Techopenclaw | PAYG 100₫/cr | `deepseek-v4.1-flash-1017-tier3` | 1.399 / 5.594 cr | $0.0086 | 224 | $0.0052 | tier3, chưa đủ mẫu |
| 5 | Techopenclaw | PAYG 100₫/cr | `gpt-5.6-luna-tier3` | 1.502 / 9.013 cr | $0.0116 | 300 | $0.0082 | tier3, chưa đủ mẫu |
| 6 | Techopenclaw | PAYG 100₫/cr | `deepseek-v4.1-flash-tier3` | 2.745 / 8.236 cr | $0.0148 | 384 | $0.0113 |  |
| 7 | Techopenclaw | PAYG 100₫/cr | `deepseek-v4.1-flash-1214-tier3` | 2.414 / 9.661 cr | $0.0149 | 386 | $0.0090 |  |
| 8 | InfinityRouter | PAYG · tier thấp nhất | `deepseek-v4.1-flash-abliterated` | 0.0090 / 0.0450 $ | $0.0162 | 421 | $0.0110 | sau khi hết quota |
| 9 | Techopenclaw | PAYG 100₫/cr | `minimax-m3.1-flash-tier3` | 2.72 / 10.88 cr | $0.0167 | 435 | $0.0107 | tier3, chưa đủ mẫu |
| 10 | Techopenclaw | PAYG 100₫/cr | `deepseek-v4.1-flash-1017-standard` | 2.849 / 10.54 cr | $0.0169 | 439 | — | standard, chưa đủ mẫu |

#### Opus (mọi phiên bản `claude-opus-*`)

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Techopenclaw | PAYG 100₫/cr | `claude-opus-4-7` | 8 / 25 cr | $0.0438 | 1,140 | $0.0291 | 96% OK; `opus-4-6` degraded 87% |
| 2 | Techopenclaw | PAYG 100₫/cr | `claude-opus-5-6-tier3` | 21.94 / 109.8 cr | $0.1520 | 3,951 | — | tier3, chưa đủ mẫu |
| 3 | Techopenclaw | PAYG 100₫/cr | `claude-opus-5-5` | 35 / 264 cr | $0.3108 | 8,080 | $0.2443 | 100% OK |
| 4 | Techopenclaw | PAYG 100₫/cr | `claude-opus-5-tier3` | 68.38 / 341.9 cr | $0.4734 | 12,308 | $0.3591 | tier3, chưa đủ mẫu |
| 5 | InfinityRouter | PAYG · tier thấp nhất | `claude-opus-5-5` | 0.3136 / 1.568 $ | $0.5645 | 14,676 | $0.3738 | sau khi hết quota |
| 6 | Techopenclaw | PAYG 100₫/cr | `claude-opus-4-8-tier3` | 114 / 569.8 cr | $0.7890 | 20,513 | $0.5365 | tier3, chưa đủ mẫu |
| 7 | Techopenclaw | PAYG 100₫/cr | `claude-opus-5-5-tier3` | 158 / 790 cr | $1.0938 | 28,438 | $0.7827 | tier3, chưa đủ mẫu |
| 8 | Experiential | top-up | `claude-opus-5.6` · `claude-opus-5.5` | 4 / 20 $ | $7.20 | 187,200 | $4.77 |  |
| 9 | Techopenclaw | PAYG 100₫/cr | `claude-opus-5-5-standard` | 1098 / 5491 cr | $7.60 | 197,669 | $5.03 | standard, chưa đủ mẫu |
| 10 | TrollLLM | PAYG 650₫/$1 · không cache | `claude-opus-5-5` | 4.4 / 22 $ | $7.92 | 205,920 | $5.24 | hệ số billing; FX chưa xác minh |

#### Astra (`gpt-*-astra`)

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Techopenclaw | PAYG 100₫/cr | `gpt-6.3-astra-tier3` | 21.94 / 109.8 cr | $0.1520 | 3,951 | $0.1115 | tier3, chưa đủ mẫu |
| 2 | Techopenclaw | PAYG 100₫/cr | `gpt-6-astra` · `gpt-6.2-astra` · `gpt-6.3-astra` | 30 / 120 cr | $0.1846 | 4,800 | $0.1280 | ~100% OK |
| 3 | Techopenclaw | PAYG 100₫/cr | `gpt-6-astra-tier3` | 52.84 / 264.2 cr | $0.3658 | 9,510 | $0.2487 | tier3, chưa đủ mẫu |
| 4 | InfinityRouter | PAYG · tier thấp nhất | `gpt-6.2-astra` · `gpt-6.3-astra` | 0.2399 / 1.199 $ | $0.4318 | 11,226 | $0.2859 | sau khi hết quota |
| 5 | Experiential | top-up | `gpt-6.3-astra` · `gpt-6.2-astra` | 8 / 40 $ | $14.40 | 374,400 | $9.54 |  |
| 6 | TrollLLM | PAYG 650₫/$1 · không cache | `gpt-6-2-astra` | 9.6 / 48 $ | $17.28 | 449,280 | $11.43 | hệ số billing |
| 7 | Experiential | top-up | `gpt-6-astra` | 10 / 50 $ | $18.00 | 468,000 | $12.24 |  |
| 8 | TrollLLM | PAYG 650₫/$1 · không cache | `gpt-6-astra` | 12 / 60 $ | $21.60 | 561,600 | $14.66 | hệ số billing |

#### Sol (`gpt-*-sol`)

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Techopenclaw | PAYG 100₫/cr | `gpt-5.6-sol` | 5 / 20 cr | $0.0308 | 800 | — | 100% OK |
| 2 | Techopenclaw | PAYG 100₫/cr | `gpt-6.1-sol-tier3` | 5.905 / 29.53 cr | $0.0409 | 1,063 | $0.0271 | tier3, chưa đủ mẫu |
| 3 | Techopenclaw | PAYG 100₫/cr | `gpt-6-sol` | 10 / 20 cr | $0.0462 | 1,200 | $0.0277 | 100% OK |
| 4 | Techopenclaw | PAYG 100₫/cr | `gpt-5.6-sol-tier3` | 9.272 / 46.36 cr | $0.0642 | 1,669 | $0.0437 | tier3, chưa đủ mẫu |
| 5 | Techopenclaw | PAYG 100₫/cr | `gpt-6.1-sol` · `gpt-6.2-sol` | 12 / 40 cr | $0.0677 | 1,760 | $0.0455 | output tăng 20→40 cr |
| 6 | Techopenclaw | PAYG 100₫/cr | `gpt-6.2-sol-tier3` | 11.4 / 56.98 cr | $0.0789 | 2,051 | $0.0532 | tier3, chưa đủ mẫu |
| 7 | Techopenclaw | PAYG 100₫/cr | `gpt-6.2-sol-standard` | 14.48 / 72.78 cr | $0.1005 | 2,614 | $0.0673 | standard, chưa đủ mẫu |
| 8 | InfinityRouter | PAYG · tier thấp nhất | `gpt-6.1-sol` · `gpt-6.2-sol` | 0.06 / 0.30 $ | $0.1079 | 2,807 | $0.0715 | sau khi hết quota |
| 9 | Experiential | top-up · OpenAI | `gpt-6.2-sol` · `gpt-6.1-sol` · `gpt-6-sol` | 2 / 10 $ | $3.60 | 93,600 | $2.38 | OpenAI route ≤272K |
| 10 | TrollLLM | PAYG 650₫/$1 · không cache | `gpt-6-2-sol` · `gpt-6-sol` · `gpt-6.1-sol` | 2.4 / 12 $ | $4.32 | 112,320 | $2.86 | hệ số billing |

### Tóm tắt nhanh

| Hạng mục | Sub rẻ nhất | PAYG rẻ nhất |
|---|---|---|
| Tất cả model | Selora `glm-5.3-flash` ≈ $0.002 (lạc quan); Claudible `claude-haiku-5-5` ≈ $0.014 | InfinityRouter `deepseek-v4.1-flash-1214` ≈ $0.0043; MartLLM `deepseek-v4.1-flash-1017` ≈ $0.0064 (offers now); Techopenclaw tier3 `deepseek-v4.1-flash-1017-tier3` ≈ $0.009 (chưa đủ mẫu); Techopenclaw `gpt-6-luna` ≈ $0.017 (đã xác minh traffic) |
| Opus | Selora `claude-opus-5-5` ≈ $0.033 (không nhất quán); Claudible VIP ≈ $0.12 | Techopenclaw `claude-opus-4-7` ≈ $0.044 (96% OK); `claude-opus-5-5` ≈ $0.31; `opus-4-6` degraded 87% |
| Astra | Selora `gpt-6-astra` ≈ $0.050 (lạc quan) | Techopenclaw `gpt-6-astra/6.2/6.3` ≈ $0.185; tier3 `gpt-6.3-astra-tier3` ≈ $0.152 (chưa đủ mẫu) |
| Sol | Selora `gpt-5-6-sol` ≈ $0.040 (lạc quan) | Techopenclaw `gpt-5.6-sol` ≈ $0.031; `gpt-6.1/6.2-sol` ≈ $0.068 (output tăng gấp đôi) |
| DeepSeek | — (không sub) | InfinityRouter `v4.1-flash-1214` ≈ $0.0043; MartLLM `v4.1-flash-1017` ≈ $0.0064; OpenGateway `v4.1-flash-eco` ≈ $0.048; Techopenclaw tier3 ≈ $0.009–0.015 |

**Techopenclaw PAYG:** vẫn rẻ nhất cho hầu hết model chat so với InfinityRouter/TrollLLM/Experiential. Đổi lại không còn sub nên chi phí không còn được "pha loãng" theo quota — mọi token đều tính 100₫/cr. Model `-tier3`/`-standard` rẻ hơn kênh thường ở một số model (DeepSeek Flash, `gpt-6.1-sol-tier3`) nhưng chưa có dữ liệu traffic.

## 📋 Dữ liệu giá nguồn

Giá gói, giá model, trạng thái và danh sách model được quản lý tập trung tại [`price.md`](price.md). Tài liệu này chỉ giữ công thức, kết quả tính toán và so sánh để tránh trùng lặp dữ liệu giá.

---

## GPT Sol — Experiential và các provider khác

### Công thức và điều kiện

- Không cache: `C = 0,8 × input + 0,2 × output` (chi phí cho 1M tổng tokens).
- Cache hit `h` của riêng prompt input: `C(h) = 0,8 × ((1 − h) × input + h × cache_read) + 0,2 × output`.
- Token allotment tháng (triệu): `budget_tháng / C`. Bình quân/ngày: chia kết quả cho **30**, không phải quota reset/ngày.
- Bảng cache là steady-state, không tính Cache Write/warm-up. Không tính tool/search, reasoning riêng hoặc long-context trừ khi ghi rõ.

Giá và điều kiện route/gói nằm tại [`price.md`](price.md). Các số dưới đây được tính bằng Python Decimal, không đổi credit của provider này thành credit của provider khác.

### So sánh các phiên bản Sol tại Experiential

| Model / Route | Chi phí/1M tổng tokens | Với 80% cache hit | Pro $20: M tokens/tháng | Bình quân M/ngày (30 ngày) |
|---------------|----------------------:|-----------------:|-----------------------:|--------------------------:|
| `gpt-6.1-sol` / OpenAI | $3,600 | $2,384 | 5,556 | 0,185 |
| `gpt-6-sol` / OpenAI, ≤272K input | $3,600 | $2,448 | 5,556 | 0,185 |
| `gpt-5.6-sol` / OpenAI, ≤272K input | $7,200 | $4,896 | 2,778 | 0,093 |
| `gpt-5.6-sol` / OpenAI Flex, giá cơ sở | $3,600 | $2,448 | 5,556 | 0,185 |
| `gpt-5.6-sol` / Experiential Cloud, Pro 5% off | $6,840 | $4,6512 | 2,924 | 0,097 |

`gpt-6.1-sol` có chi phí workload bằng 50% `gpt-5.6-sol` standard, nhưng là model khác; đây không phải đánh giá chất lượng. Flex là lựa chọn riêng, không cam kết cùng tốc độ. Discount Cloud không được áp nhầm lên route OpenAI mặc định.[11][13]

Long-context: `gpt-6-sol` >272K input có C = **$6,20/1M tổng tokens**; `gpt-5.6-sol` standard >272K có C = **$12,40**. Public API của `gpt-6.1-sol` không ghi ngưỡng tăng giá trong snapshot này.[11][12][13]

### Allotment Experiential cho `gpt-6.1-sol`

| Gói | Budget/tháng | Không cache: M/tháng | Bình quân M/ngày | 80% cache hit: M/tháng |
|-----|-------------:|--------------------:|-----------------:|----------------------:|
| Pro | $20 | 5,556 | 0,185 | 8,389 |
| Max | $200 | 55,556 | 1,852 | 83,893 |
| Ultra | $2,000 | 555,556 | 18,519 | 838,926 |

Đây là lượng tokens lý thuyết nếu dùng toàn bộ credit cho Sol. Pro **không** có $20/ngày; cùng mức giá không thể so sánh với gói reset/ngày bằng cách bỏ qua chu kỳ budget.[5][15]

### So sánh cùng model với provider khác

Chỉ ghép các hàng cùng **model ID**. GPT 6.1 Sol mới không được thay thế trực tiếp cho GPT 5.6 Sol trong bảng xếp hạng giá. Mỗi provider phải có giá hiện hành và quota đã xác minh; khi bị login gate, giữ giá 2026-08-18 dưới nhãn lịch sử thay vì giả vờ đã cập nhật.

### Cùng ID Sol — Techopenclaw (giá hiện hành)

> ⚠️ **Cột Pro/Ultra/Supreme không còn áp dụng** (bỏ sub 2026-12-29); chỉ còn PAYG. Output `gpt-6.1-sol`/`gpt-6.2-sol` nay là 40 cr (C = 17,6 cr/1M), `gpt-5.6-terra` output 30 cr.

| Model | C/1M tổng tokens | Pro: M/ngày | Ultra: M/ngày | Supreme: M/ngày | PAYG VND/1M tổng tokens |
| --- | --- | --- | --- | --- | --- |
| `gpt-6.1-sol` | 13,6 cr | 18,382M | 44,118M | 88,235M | 1360 VND |
| `gpt-6-sol` | 12,0 cr | 20,833M | 50,000M | 100,000M | 1200 VND |
| `gpt-5.6-sol` | 8,0 cr | 31,250M | 75,000M | 150,000M | 800 VND |

Pro 599.000, Ultra 1.299.000, Supreme 2.390.000 VND/tháng. Tokens/ngày là trần tính từ credit/ngày, không bảo đảm rolling-window throughput; cached prompt vẫn bị tính như Input. PAYG dùng đơn giá 100 VND/credit, không áp đơn giá đó cho quota subscription.[19][20][21]

### Cùng ID Sol — Claudible, giữ riêng endpoint

| Endpoint | Model | C/1M tổng tokens | Pro: M/ngày | Ultra: M/ngày | Trạng thái công bố |
| --- | --- | --- | --- | --- | --- |
| `https://codex.claudible.io` | `gpt-5.6-sol` | 44,0 cr | 4,091M | 9,091M | Outage |
| `https://codex.claudible.io` | `gpt-6-sol` | 30,0 cr | 6,000M | 13,333M | Outage |
| `https://claude.claudible.io` | `gpt-5.6-sol` | 720,0 cr | 0,250M | 0,556M | Operational |

Claudible Pro 760.000, Ultra 1.680.000 VND/tháng; daily reset, timezone chưa công bố. Codex có context 272K, cache chưa công bố và đang ghi **Outage**, nên lượng token trong bảng chỉ là lý thuyết, không phải lựa chọn đang dùng được. Không tìm thấy `gpt-6.1-sol` trong 59 entry hiện tại.[16][17]

### Cùng model GPT 5.6 Sol — cách đọc khác chu kỳ budget

| Provider / route | Budget | C/1M tổng tokens | M tokens trong chu kỳ | Xác minh |
|---|---|---|---|---|
| Experiential / OpenAI standard | $20/tháng (Pro) | $7,20 | 2,778M/tháng | 2026-10-26 |
| Techopenclaw Pro | 250 cr/ngày | 8 cr | 31,250M/ngày | 2026-10-26 |
| Claudible Pro / subscription GPT | 180 cr/ngày | 720 cr | 0,250M/ngày | 2026-10-26 |
| Claudible Pro / Codex | 180 cr/ngày | 44 cr | 4,091M/ngày (Outage) | 2026-10-26 |
| OpenClaude VIP-100 | $100/ngày | $10,00 | 10,000M/ngày | 2026-12-29 (giá niêm yết; quota chưa kiểm chứng) |

Không xếp hạng USD vs VND nếu chưa chọn tỷ giá; credit là đơn vị của từng provider, không so trực tiếp 8 cr với $7,20.[17][19]

Experiential allotment tháng không được coi là reset hàng ngày. OpenClaude quota "$/ngày" công bố nhưng đơn vị quy đổi sang usage chưa xác minh — chỉ là mốc niêm yết, không phải báo giá đã kiểm chứng.[5][22][40]

### Sol so với model khác tại Experiential (list price)

| Model | Chi phí/1M tổng tokens | So với GPT 6.1 Sol |
|-------|----------------------:|------------------:|
| `gpt-6.1-sol` | $3,60 | 1,00× |
| `claude-opus-5.5` | $7,20 | 2,00× |
| `claude-sonnet-5.5` | $3,60 | 1,00× |
| `gemini-4-argon` | $3,60 | 1,00× |
| `gemini-3.8-flash` | $1,35 | 0,375× |
| `claude-haiku-5.5` | $0,18 | 0,05× |

Các giá Opus, Haiku, Gemini lấy từ API model.[24][25][26]

Gemini Flash được đối chiếu riêng qua API.[27]

Bảng này so sánh **chi phí**, không chấm chất lượng, benchmark hay latency. Sonnet 5.5 Max/Ultra giảm 20% cho C = $2,88, Pro vẫn $3,60. Haiku có ngưỡng long-context riêng và giá $0 trên landing không phải list price cho mọi gói.[3][14]

---

## Claude — so sánh hiện hành Techopenclaw và Claudible VIP

> ⚠️ **Snapshot cũ (chưa tính lại):** Techopenclaw không còn subscription từ 2026-12-29 — các cột "Tech Pro/Ultra M/ngày" và hệ số sub không còn áp dụng. Giá PAYG mới xem bảng Top rẻ nhất phía trên.

| Model | Techopenclaw C (cr/1M tổng) | Claudible VIP C (cr/1M tổng) | Tech Pro M/ngày | Claudible Pro M/ngày | Tech Ultra M/ngày | Claudible Ultra M/ngày |
|---|---|---|---|---|---|---|
| `claude-sonnet-4-6` | 3,8 | 16,0 | 65,789 | 11,250 | 157,895 | 25,000 |
| `claude-sonnet-5` | 5,2 | 16,0 | 48,077 | 11,250 | 115,385 | 25,000 |
| `claude-opus-4-8` | 14,6 | 26,0 | 17,123 | 6,923 | 41,096 | 15,385 |
| `claude-opus-5` | 18,0 | 26,0 | 13,889 | 6,923 | 33,333 | 15,385 |
| `claude-sonnet-5-5` | 21,0 | 16,0 | 11,905 | 11,250 | 28,571 | 25,000 |
| `claude-opus-5-5` | 35,0 | 26,0 | 7,143 | 6,923 | 17,143 | 15,385 |

Đây là workload **không cache**, dùng giá hiện hành và quota công bố. Tech Pro/Ultra 599.000/1.299.000 VND; Claudible Pro/Ultra 760.000/1.680.000 VND, không phải cùng giá tiền. Nhãn ID tương ứng không chứng minh upstream model giống nhau; các model 5-5 của Claudible được mô tả là preview. Không giữ kết luận Opus cũ “Claudible ~2× tốt hơn” sau khi giá đã đổi.[17][19][20]

### Cache làm đổi kết quả — Opus 5

Techopenclaw `claude-opus-5`: C = **18 cr/1M tổng tokens** dù prompt có cache (`token_simple`). Claudible VIP: không cache C = **26 cr**, với 80% prompt cache hit C = `0,8 × (0,2 × 20 + 0,8 × 2) + 0,2 × 50` = **14,48 cr**. Claudible Pro khi đó ~**12,431M/ngày**, chưa tính write/warm-up; không suy ra provider tốt nhất từ riêng giá input/output.[17][19]

## PAYG: InfinityRouter vs Techopenclaw

> ⚠️ **Snapshot 2026-10-26 — chưa tính lại:** Techopenclaw PAYG nay theo `/api/site` (2026-12-29), có thêm ~44 model `-tier3`/`-standard` và một số giá đổi (vd `gpt-6.1/6.2-sol` output 20→40 cr). Xem bảng Top rẻ nhất.

> **Điều kiện so sánh:** workload 80% input / 20% output, không cache, 1M tổng tokens. Techopenclaw PAYG: 30.000 VND = 300 credit → 100 VND/credit; quy đổi sang USD theo tỷ giá tham chiếu **26.000 VND/USD**. InfinityRouter: USD thực, áp sau khi hết quota 12h/7-day. Hai đơn vị hoàn toàn khác nhau; không thể cộng dồn.

### C/1M tổng tokens — không cache

| Model | IR PAYG (USD) | Tech PAYG (VND) | Tech PAYG (~USD) | IR / Tech (USD) |
|-------|-------------:|----------------:|----------------:|----------------:|
| `claude-fable-5-1` | $1.0795 | 3.400 | $0.131 | **8.3×** |
| `claude-opus-5-5` | $0.8636 | 3.500 | $0.135 | **6.4×** |
| `claude-sonnet-5-5` | $0.1943 | 2.100 | $0.081 | **2.4×** |
| `gpt-6-astra` ≤272K | $0.5397 | 4.800 | $0.185 | **2.9×** |
| `gpt-6.1-sol` ≤272K | $0.2159 | 1.360 | $0.052 | **4.1×** |
| `kimi-k3` | $0.2105 | 860 | $0.033 | **6.4×** |
| `glm-5.3` | $0.0780 | 700 | $0.027 | **2.9×** |
| `deepseek-v4-pro` | $0.0581 | 520 | $0.020 | **2.9×** |
| `deepseek-v4.1-flash` | **$0.0043** | 520 | $0.020 | **0.2×** ✓ IR rẻ hơn |
| `gemini-3.8-flash` | $0.1214 | 600 | $0.023 | **5.3×** |
| `gemini-4-argon` | $0.8636 | 2.040 | $0.078 | **11.0×** |

**Techopenclaw PAYG rẻ hơn IR PAYG** cho mọi model có trong cả hai, ngoại trừ `deepseek-v4.1-flash` (IR 94% discount = $0.0043/M vs Tech 520 VND ≈ $0.020/M, IR rẻ hơn 5×). Chênh lệch lớn nhất: `gemini-4-argon` (11.0×) và `claude-fable-5-1` (8.3×).

> **Lưu ý tỷ giá:** tính theo 26.000 VND/USD.

### Điều kiện áp dụng khác nhau

| Yếu tố | InfinityRouter PAYG | Techopenclaw PAYG |
|--------|--------------------|--------------------|
| Khi nào tính phí | Sau khi hết quota 12h/7-day; quota vẫn là "included" | Mọi request; credit không hết hạn |
| Điều kiện bật | Wallet > $5, Always FullSpeed on | Mua credit (tối thiểu 30.000 VND) |
| Đơn vị | USD thực | Credit (100 VND/cr); không là USD |
| Cache | Có (read + write 1h/12h) | Không (token_simple, cached = input rate) |
| Minimum | Wallet > $5 | 30.000 VND / lần nạp |

### Cache làm đổi kết quả với IR

IR có cache read riêng. Với 80% cache hit trên prompt input, `claude-opus-5-5` tại IR:
`C = 0.8 × (0.2 × $0.47976 + 0.8 × $0.023988) + 0.2 × $2.3988 = $0.1091/M`
So với không cache $0.864/M → giảm 87%. Techopenclaw không có cache tier riêng (token_simple), nên với workload cache-heavy, IR có thể đảo chiều.

### Model chỉ có ở InfinityRouter PAYG

| Model | C/1M total (USD) | Ghi chú |
|-------|----------------:|---------|
| `gpt-6.2-sol` | $0.059 | 98.4% off; thế hệ mới |
| `gpt-6.2-astra` | $0.237 | 98.4% off |
| `gpt-6.1-terra` ≤272K | $0.027 | 98.5% off; rất rẻ |
| `kimi-k3.1-pro` | $0.140 | 96.1% off |
| `glm-5.3-flashx` | $0.010 | 98.2% off |
| `hy4-preview` | $0.021 | 98.2% off |
| `mimo-v2.6-flash` | $0.003 | 98.2% off; rẻ nhất IR |
| `mimo-v2.6-pro` | $0.009 | 98.2% off |
| `qwen3.7-max` | $0.063 | 98.2% off |
| `qwen3.8-max` | $0.084 | 97% off |

---

## Selora — so sánh với các provider khác (USD)

### Model pricing (C/1M tổng tokens, 80% input 20% output)

| Model | Selora | Experiential | OpenClaude (lịch sử) | Ghi chú |
|-------|-------:|-------------:|---------------------:|---------|
| `claude-opus-5-5` | **$3.60** (flagship $2 in) hoặc **$6.00** (model zoo $5 in) | $7.20 | — | Giá Selora không nhất quán; flagship/matrix dùng $2 in |
| `claude-sonnet-5` | **$3.60** | — | — | Không có ở Experiential list công bố |
| `claude-opus-5` | $9.00 | — | — | Có tại Selora, thiếu ở các provider kia |
| `claude-haiku-4-5` | $1.80 | — | — | |
| `gpt-5-6-sol` (alias `gpt-5.6-sol`) | $7.20 | $7.20 (OpenAI std) | $10.00 | Giá/M total ngang Experiential OpenAI standard; OpenClaude sonnet-4-6 nay $4/$12 (C=$6.4) |
| `kimi-k3` | $5.40 | — | — | |
| `glm-5.3-flash` | $0.36 | — | — | Rẻ nhất trong 15 model Selora |

> **Lưu ý về model zoo vs flagship:** Selora có hai mức giá cho `claude-opus-5-5` trên cùng trang. Dùng $2/$10 (flagship) cho ước lượng thuận lợi nhất; $5/$10 (model zoo) cho ước lượng thận trọng. Không xác minh API thực tế mức nào đúng.

### So sánh chi phí `claude-opus-5-5` trực tiếp (C/1M tổng tokens)

| Provider | Đơn giá (in/out) | C/1M tổng | Gói $20/tháng: M/tháng | Ghi chú |
|----------|-----------------|----------:|----------------------:|---------|
| Selora flagship/matrix | $2.00 / $10.00 | **$3.60** | 5,556M | rolling spend cap, không phải monthly allotment |
| Selora model zoo | $5.00 / $10.00 | $6.00 | 3,333M | — |
| Experiential | $4.00 / $20.00 | $7.20 | ~2,778M (Pro $20) | monthly allotment |
| Techopenclaw | 35 / 35 cr | 35 cr | — | đơn vị credit khác |
| Claudible VIP | 20 / 50 cr | 26 cr | — | đơn vị credit khác |

Selora Orbit ($20/mo) có **cap tuần $840** — không phải $20 allotment dùng được tự do. Nếu workload 5,556M tokens/tháng (C = $3,60/M) → tổng chi ~$20/tháng, trùng với cap tuần $840 / 4 tuần ≈ $210/tuần; thực tế budget không thiếu. Nhưng cap 4h = $120 giới hạn burst; nếu dùng liên tục 24/7 tối đa = 6×$120 = $720/ngày, không phải vô hạn. Orbit/Nebula/Cosmos tăng RPM và stream đồng thời, quan trọng hơn cap USD cho agent fleet.

### Cấu trúc giá khác biệt so với các provider hiện có

| Yếu tố | Selora | Techopenclaw | Claudible | Experiential |
|--------|--------|-------------|-----------|-------------|
| Đơn vị | USD thực | Credit riêng | Credit riêng | USD ($0.01/cr) |
| Quota reset | Rolling 4h + tuần | Hàng ngày | Hàng ngày | Monthly allotment |
| Cache pricing | Không có | Không có | Có (VIP endpoint) | Có |
| Giá PAYG | Không rõ | 100 VND/credit | Chưa công bố VND/cr | Top-up không hết hạn |
| Free trial | 14 ngày (Telegram) | 1 ngày 150cr | — | Free tier không nhất quán |
| Crypto deposit fee | Không có | — | — | — |

### Chỉ có tại Selora (không thấy ở Techopenclaw/Claudible/Experiential)

- `claude-fable-5-1` / `claude-fable-5` ($10/$50): provider khác không list công khai
- `gpt-5-6-luna` ($0.20/$1.20): rẻ bất thường; không có ở provider kia
- `glm-5.3-flash` ($0.30/$0.60): GLM flash tier
- Rolling window kép thay cho daily reset: phù hợp hơn với agent chạy liên tục theo burst

### Giới hạn so sánh

- Selora giá USD thực, không qua credit trung gian — dễ so sánh với Experiential nhưng không quy đổi sang VND credit của Techopenclaw/Claudible được.
- Không có cache pricing → mất lợi thế nếu workload có tỉ lệ cache read cao (Claudible VIP Opus 5 với 80% cache: 14,48 cr/M thay vì 26 cr/M).
- Trang public không ghi context window cụ thể per model (chỉ "1M+" cho flagship).
- Chưa kiểm thử API, model identity, latency thực; tok/s / TTFT là nhãn marketing.

---

## Kết luận và giới hạn

- Experiential bổ sung GPT 6.1 Sol với C **$3,60/1M tổng tokens**; Pro $20 cho **5,556M/tháng**, không phải 5,556M/ngày. Cache 80% giảm C còn $2,384.[11][15]
- Techopenclaw GPT 5.6 Sol giảm giá còn 5/20 cr input/output, C **8 cr**; Pro theo budget cho **31,250M/ngày** lý thuyết. Các model Sol 6/6.1 cũng đã có trong catalog.[19][20]
- Claudible giữ giá gói nhưng tăng giá VIP Claude. GPT Sol trên subscription không đổi; cổng Codex rẻ hơn nhưng công bố Outage, không đưa vào khuyến nghị dùng hiện tại.[16][17]
- OpenClaude **đã mở lại** (2026-12-29): `/api/models` và `/api/payment/plan-pricing` public, 31 model + 5 gói VIP. Giá niêm yết USD vẫn dùng cho cột OpenClaude ở bảng dưới (cập nhật `claude-sonnet-4-6` $2/$10 → $4/$12). **Chưa xếp hạng** vì đơn vị "quota credit" của top-up/VIP chưa đối chiếu được với usage thật; nếu quy 1.000đ ≈ $1 quota thì OpenClaude trở thành ứng viên PAYG rất rẻ.[22][23][40]
- Giá promotional, Free allotment và rate limit của Experiential có thông tin không thống nhất giữa nguồn public; checkout/login cần xác minh lại. Không chốt giá $0 cho mọi gói và không suy ra tokens vô hạn.[3][5][15]
- **Selora (2026-12-04):** giá USD thực, rolling window kép 4h+tuần. `claude-opus-5-5` ở $2/$10 (flagship) cho C **$3,60/M** — rẻ hơn Experiential ($7,20/M) ~50% nếu giá đó đúng; nhưng hai mức giá khác nhau trên cùng trang chưa được xác minh API. Không có cache discount; `gpt-5-6-sol` ngang Experiential OpenAI standard ($7,20/M).[30][31]

Tất cả phép tính dùng tỷ lệ 80% input/20% output và 30 ngày khi bình quân tháng. Không kiểm thử inference, model identity, uptime, thanh toán hay sức tải thực tế. Xem [`price.md`](price.md) để biết nguồn giá, đơn vị và trạng thái từng endpoint.

## Sources

[3] https://platform.experientiallabs.ai/models
[5] https://platform.experientiallabs.ai/docs/billing
[11] https://api.experientiallabs.ai/api/models/gpt-6.1-sol
[12] https://api.experientiallabs.ai/api/models/gpt-6-sol
[13] https://api.experientiallabs.ai/api/models/gpt-5.6-sol
[14] https://api.experientiallabs.ai/api/models/claude-sonnet-5.5
[15] https://www.experientiallabs.ai/pricing
[16] https://claudible.io/docs/pricing
[17] https://claudible.io/model-hub
[19] https://api.techopenclaw.com/v1/catalog
[20] https://user.top1data.com/v1/user/plans
[21] https://user.top1data.com/v1/user/credit-packages
[22] https://open-claude.com/models
[23] https://open-claude.com
[40] https://open-claude.com/api/payment/plan-pricing
[24] https://api.experientiallabs.ai/api/models/claude-opus-5.5
[25] https://api.experientiallabs.ai/api/models/claude-haiku-5.5
[26] https://api.experientiallabs.ai/api/models/gemini-4-argon
[27] https://api.experientiallabs.ai/api/models/gemini-3.8-flash
[30] https://selora.lol/pricing
[31] https://selora.lol/#models
[32] https://infinityrouter.dev/payg-pricing
