# So sánh giá và quota theo Provider — Claude & GPT Sol

> **TrollLLM thêm 2026-12-25 (chỉ PAYG):** mục Pay-as-you-go bên dưới đã tính lại.
>
> **Cập nhật 2026-12-25:** bảng **Top rẻ nhất** ngay bên dưới dùng giá mới nhất ([`price.md`](price.md)). Các phần phía sau (Sol Experiential, Claude Tech vs Claudible, PAYG IR vs Tech, Selora) là snapshot 2026-10-26 / 2026-12-04, **chưa tính lại** — nhiều giá Techopenclaw (Opus/Sonnet 5-5, Fable, Gemini Argon) và InfinityRouter đã đổi.
>
> **Rà soát:** 2026-10-26. Bổ sung Experiential và tách GPT 6.1 / 6 / 5.6 Sol. Techopenclaw và Claudible đã xác minh giá public; OpenClaude giữ nhãn lịch sử 2026-08-18 vì yêu cầu đăng nhập. **Cập nhật 2026-12-04:** bổ sung Selora (selora.lol) và InfinityRouter PAYG (infinityrouter.dev).
>
> **Giả định workload:** 80% prompt input + 20% output, tính trên 1 triệu tổng tokens.
>
> **Định nghĩa cache hit:** tỷ lệ của riêng phần prompt input được phục vụ bằng Cache Read. Output không được cache.

---

## 🏆 Top rẻ nhất — cập nhật 2026-12-25

> **Cách tính:** workload 80% input / 20% output, 1M tổng tokens, **không cache** (cột "80% cache hit" là steady-state, chỉ provider có Cache Read riêng mới giảm). Tỷ giá tham chiếu **26.000 ₫/USD**.
>
> **Sub** = chi phí hiệu dụng khi dùng **hết quota** của gói rẻ nhất/credit: Techopenclaw Ultra 1.299.000₫/(600 cr×30) = 72,2₫/cr (Supreme 66,4₫/cr rẻ hơn ~8% nhưng hết slot key); Claudible Super Ultra 3.600.000₫/(1.000 cr×30) = 120₫/cr; Selora Lunar $10 chia cap tuần $420 ×30/7. Dùng ít hơn quota thì $/1M thực tế cao hơn. **PAYG** = trả theo token, không cam kết.
>
> **Loại khỏi bảng:** endpoint `down`/`degraded` (Claudible VIP Opus 5-5 và nhóm GPT 30/150, toàn bộ cổng Codex, Techopenclaw `kimi-k3`…), OpenClaude (login gate, không xác minh được), InfinityRouter subscription (quota không công bố). `no_data` = thiếu mẫu health, không phải outage.
>
> **Độ tin cậy:** Selora ghi giá không nhất quán (zoo vs matrix) và cap USD hào phóng bất thường — dùng giá zoo cao hơn, coi là ước lượng lạc quan, chưa kiểm thử API. Techopenclaw `claude-opus-4-6/4-7` ghi `no_data`. Experiential gói tháng chỉ cấp credit bằng ½ phí (Pro $20 → $10 usage) nên rất đắt với model tính phí.

### Subscription (gói tháng, dùng hết quota)

#### Tất cả model

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Selora | Lunar $10 (trần tuần $420) | `glm-5.3-flash` | 0.3 / 0.6 $ | $0.0020 | 52 | $0.0020 |  |
| 2 | Selora | Lunar $10 (trần tuần $420) | `gpt-5-6-luna` | 0.2 / 1.2 $ | $0.0022 | 58 | $0.0022 |  |
| 3 | Selora | Lunar $10 (trần tuần $420) | `claude-haiku-4-5` | 1 / 5 $ | $0.0100 | 260 | $0.0100 |  |
| 4 | Selora | Lunar $10 (trần tuần $420) | `glm-5.3` | 1.5 / 3 $ | $0.0100 | 260 | $0.0100 |  |
| 5 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `gpt-6-luna` | 3 / 10 cr | $0.0122 | 318 | $0.0122 |  |
| 6 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `gpt-5.4` | 4 / 8 cr | $0.0133 | 346 | $0.0133 |  |
| 7 | Claudible | Super Ultra 3.6M₫ (120₫/cr) · cc | `claude-haiku-5-5` | 2 / 7 cr | $0.0138 | 360 | $0.0138 |  |
| 8 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `deepseek-v4-pro` · `deepseek-v4.1-flash` | 4 / 10 cr | $0.0144 | 375 | $0.0144 |  |
| 9 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `gemini-3.8-flash` | 5 / 9 cr | $0.0161 | 419 | $0.0161 |  |
| 10 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `claude-haiku-5-5` | 5 / 10 cr | $0.0167 | 433 | $0.0167 |  |

#### Opus (mọi phiên bản `claude-opus-*`)

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `claude-opus-4-6` | 5 / 15 cr | $0.0194 | 505 | $0.0194 | no_data (thiếu mẫu health) |
| 2 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `claude-opus-4-7` | 8 / 25 cr | $0.0316 | 823 | $0.0316 | no_data (thiếu mẫu health) |
| 3 | Selora | Lunar $10 (trần tuần $420) | `claude-opus-5-5` | 5 / 10 $ | $0.0333 | 867 | $0.0333 | zoo $5/$10; flagship $2/$10 |
| 4 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `claude-opus-4-8` | 12 / 25 cr | $0.0405 | 1,054 | $0.0405 |  |
| 5 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `claude-opus-5` | 15 / 30 cr | $0.0500 | 1,299 | $0.0500 |  |
| 6 | Selora | Lunar $10 (trần tuần $420) | `claude-opus-5` · `claude-opus-4-8` · `claude-opus-4-7` · `claude-opus-4-6` | 5 / 25 $ | $0.0500 | 1,300 | $0.0500 |  |
| 7 | Claudible | Super Ultra 3.6M₫ (120₫/cr) · vip | `claude-opus-4-6` · `claude-opus-4-7` · `claude-opus-4-8` · `claude-opus-5` | 20 / 50 cr | $0.1200 | 3,120 | $0.0668 |  |
| 8 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `claude-opus-5-5` · `claude-opus-5-6` | 35 / 264 cr | $0.2243 | 5,831 | $0.1763 |  |

#### Astra (`gpt-*-astra`)

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Selora | Lunar $10 (trần tuần $420) | `gpt-6-astra` | 5 / 25 $ | $0.0500 | 1,300 | $0.0500 | zoo $5/$25; matrix $2/$10 |
| 2 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `gpt-6-astra` · `gpt-6.2-astra` · `gpt-6.3-astra` | 30 / 120 cr | $0.1332 | 3,464 | $0.0924 |  |
| 3 | Experiential | Ultra $2000 (credit = ½ phí) | `gpt-6-astra` | 10 / 50 $ | $27.0000 | 702,000 | $18.3600 | discount 25% Cloud |

#### Sol (`gpt-*-sol`)

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `gpt-5.6-sol` | 5 / 20 cr | $0.0222 | 577 | $0.0222 |  |
| 2 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `gpt-6-sol` | 10 / 20 cr | $0.0333 | 866 | $0.0333 |  |
| 3 | Techopenclaw | Ultra 1.299M₫ (72,2₫/cr) | `gpt-6.1-sol` · `gpt-6.2-sol` | 12 / 20 cr | $0.0377 | 981 | $0.0377 |  |
| 4 | Selora | Lunar $10 (trần tuần $420) | `gpt-5-6-sol` | 4 / 20 $ | $0.0400 | 1,040 | $0.0400 |  |
| 5 | Experiential | Ultra $2000 (credit = ½ phí) | `gpt-5.6-sol` | 4 / 20 $ | $10.8000 | 280,800 | $7.3440 | discount 25% Cloud |

### Pay-as-you-go

#### Tất cả model

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | InfinityRouter | PAYG · tier thấp nhất | `deepseek-v4.1-flash-1214` | 0.002699 / 0.010795 $ | $0.0043 | 112 | $0.0026 | ≤272K (haiku ≤100K, ds-abl ≤200K) |
| 2 | TrollLLM | PAYG 650₫/$1 · không cache | `claude-haiku-5-5` | 0.11 / 0.55 $ | $0.0050 | 129 | $0.0031 | giá đã nhân hệ số; không kiểm thử API |
| 3 | TrollLLM | PAYG 650₫/$1 · không cache | `deepseek-v4-flash` | 0.211 / 0.575 $ | $0.0071 | 184 | $0.0039 | giá đã nhân hệ số; không kiểm thử API |
| 4 | TrollLLM | PAYG 650₫/$1 · không cache | `deepseek-v4-1-flash` | 0.241 / 0.92 $ | $0.0094 | 245 | $0.0060 | giá đã nhân hệ số; không kiểm thử API |
| 5 | TrollLLM | PAYG 650₫/$1 · không cache | `gpt-oss-120b` | 0.42 / 0.9 $ | $0.0129 | 335 | $0.0124 | giá đã nhân hệ số; không kiểm thử API |
| 6 | TrollLLM | PAYG 650₫/$1 · không cache | `gpt-6-luna` | 0.36 / 1.2 $ | $0.0132 | 343 | $0.0085 | giá đã nhân hệ số; không kiểm thử API |
| 7 | InfinityRouter | PAYG · tier thấp nhất | `deepseek-v4.1-flash-abliterated` | 0.008996 / 0.044978 $ | $0.0162 | 421 | $0.0110 | ≤272K (haiku ≤100K, ds-abl ≤200K) |
| 8 | Experiential | top-up · greenference | `gpt-oss-20b` | 0.009 / 0.045 $ | $0.0162 | 421 | $0.0133 | uptime 100% |
| 9 | Techopenclaw | PAYG 100₫/cr | `gpt-6-luna` | 3 / 10 cr | $0.0169 | 440 | $0.0169 |  |
| 10 | TrollLLM | PAYG 650₫/$1 · không cache | `gpt-5.6-luna` | 0.36 / 2.16 $ | $0.0180 | 468 | $0.0123 | giá đã nhân hệ số; không kiểm thử API |

#### Opus (mọi phiên bản `claude-opus-*`)

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Techopenclaw | PAYG 100₫/cr | `claude-opus-4-6` | 5 / 15 cr | $0.0269 | 700 | $0.0269 | no_data (thiếu mẫu health) |
| 2 | Techopenclaw | PAYG 100₫/cr | `claude-opus-4-7` | 8 / 25 cr | $0.0438 | 1,140 | $0.0438 | no_data (thiếu mẫu health) |
| 3 | Techopenclaw | PAYG 100₫/cr | `claude-opus-4-8` | 12 / 25 cr | $0.0562 | 1,460 | $0.0562 |  |
| 4 | Techopenclaw | PAYG 100₫/cr | `claude-opus-5` | 15 / 30 cr | $0.0692 | 1,800 | $0.0692 |  |
| 5 | TrollLLM | PAYG 650₫/$1 · không cache | `claude-opus-5-5` | 4.4 / 22 $ | $0.1980 | 5,148 | $0.1228 | giá đã nhân hệ số; không kiểm thử API |
| 6 | TrollLLM | PAYG 650₫/$1 · không cache | `claude-opus-4-5` · `claude-opus-4-6` · `claude-opus-4-7` · `claude-opus-4-8` · `claude-opus-5` | 5.5 / 27.5 $ | $0.2475 | 6,435 | $0.1576 | giá đã nhân hệ số; không kiểm thử API |
| 7 | Techopenclaw | PAYG 100₫/cr | `claude-opus-5-5` · `claude-opus-5-6` | 35 / 264 cr | $0.3108 | 8,080 | $0.2443 |  |
| 8 | InfinityRouter | PAYG · tier thấp nhất | `claude-opus-5-5` | 0.3136 / 1.568 $ | $0.5645 | 14,676 | $0.3738 | ≤272K (haiku ≤100K, ds-abl ≤200K) |
| 9 | Experiential | top-up · anthropic | `claude-opus-5.5` · `claude-opus-5.6` | 4 / 20 $ | $7.2000 | 187,200 | $4.7680 | uptime 100% |
| 10 | Experiential | top-up · anthropic | `claude-opus-4.5` | 5 / 25 $ | $9.0000 | 234,000 | $6.1200 | uptime 93% |

#### Astra (`gpt-*-astra`)

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Techopenclaw | PAYG 100₫/cr | `gpt-6-astra` · `gpt-6.2-astra` · `gpt-6.3-astra` | 30 / 120 cr | $0.1846 | 4,800 | $0.1280 |  |
| 2 | InfinityRouter | PAYG · tier thấp nhất | `gpt-6.2-astra` · `gpt-6.3-astra` | 0.23988 / 1.1994 $ | $0.4318 | 11,226 | $0.2859 | ≤272K (haiku ≤100K, ds-abl ≤200K) |
| 3 | TrollLLM | PAYG 650₫/$1 · không cache | `gpt-6-2-astra` | 9.6 / 48 $ | $0.4320 | 11,232 | $0.2742 | giá đã nhân hệ số; không kiểm thử API |
| 4 | TrollLLM | PAYG 650₫/$1 · không cache | `gpt-6-astra` | 12 / 60 $ | $0.5400 | 14,040 | $0.3519 | giá đã nhân hệ số; không kiểm thử API |
| 5 | Experiential | top-up · openai | `gpt-6.2-astra` · `gpt-6.3-astra` | 8 / 40 $ | $14.4000 | 374,400 | $9.5360 | uptime 100% |
| 6 | Experiential | top-up · openai | `gpt-6-astra` | 10 / 50 $ | $18.0000 | 468,000 | $12.2400 | uptime 100% |

#### Sol (`gpt-*-sol`)

| # | Provider | Gói / route | Model | In / Out /1M | $/1M tổng | ₫/1M | 80% cache hit $ | Ghi chú |
|--:|---|---|---|---|--:|--:|--:|---|
| 1 | Techopenclaw | PAYG 100₫/cr | `gpt-5.6-sol` | 5 / 20 cr | $0.0308 | 800 | $0.0308 |  |
| 2 | Techopenclaw | PAYG 100₫/cr | `gpt-6-sol` | 10 / 20 cr | $0.0462 | 1,200 | $0.0462 |  |
| 3 | Techopenclaw | PAYG 100₫/cr | `gpt-6.1-sol` · `gpt-6.2-sol` | 12 / 20 cr | $0.0523 | 1,360 | $0.0523 |  |
| 4 | InfinityRouter | PAYG · tier thấp nhất | `gpt-6.1-sol` · `gpt-6.2-sol` | 0.05997 / 0.29985 $ | $0.1079 | 2,807 | $0.0715 | ≤272K (haiku ≤100K, ds-abl ≤200K) |
| 5 | TrollLLM | PAYG 650₫/$1 · không cache | `gpt-6-2-sol` · `gpt-6.1-sol` | 2.4 / 12 $ | $0.1080 | 2,808 | $0.0685 | giá đã nhân hệ số; không kiểm thử API |
| 6 | TrollLLM | PAYG 650₫/$1 · không cache | `gpt-6-sol` | 2.4 / 12 $ | $0.1080 | 2,808 | $0.0704 | giá đã nhân hệ số; không kiểm thử API |
| 7 | TrollLLM | PAYG 650₫/$1 · không cache | `gpt-5.6-sol` | 4.8 / 24 $ | $0.2160 | 5,616 | $0.1408 | giá đã nhân hệ số; không kiểm thử API |
| 8 | Experiential | top-up · openai | `gpt-6.2-sol` | 2 / 10 $ | $3.6000 | 93,600 | $2.3840 | uptime 98% |
| 9 | Experiential | top-up · openai | `gpt-6-sol` | 2 / 10 $ | $3.6000 | 93,600 | $2.4480 | uptime 100% |
| 10 | Experiential | top-up · openai | `gpt-6.1-sol` | 2 / 10 $ | $3.6000 | 93,600 | $2.3840 | uptime 100% |
| 11 | Experiential | top-up · openai | `gpt-5.6-sol` | 4 / 20 $ | $7.2000 | 187,200 | $4.8960 | uptime 100% |

### Tóm tắt nhanh

| Hạng mục | Sub rẻ nhất | PAYG rẻ nhất |
|---|---|---|
| Tất cả model (không tính model mini/free-tier) | Selora `glm-5.3-flash` ≈ $0.002 (lạc quan); Techopenclaw `gpt-6-luna` ≈ $0.012 | InfinityRouter `deepseek-v4.1-flash-1214` ≈ $0.0043; TrollLLM `claude-haiku-5-5` ≈ $0.0050 (650₫/$1); Techopenclaw `gpt-6-luna` ≈ $0.017 |
| Opus | Techopenclaw `claude-opus-4-6` ≈ $0.019 (`no_data`); `claude-opus-4-8` ≈ $0.040; `claude-opus-5` ≈ $0.050; dòng 5.5 chỉ Selora ≈ $0.033 (không nhất quán) | Techopenclaw `claude-opus-4-6` ≈ $0.027; `claude-opus-5` ≈ $0.069; `claude-opus-5-5` ≈ $0.31; TrollLLM `claude-opus-5-5` ≈ $0.198, `claude-opus-5` ≈ $0.248 |
| Astra | Selora `gpt-6-astra` ≈ $0.050 (lạc quan); Techopenclaw ≈ $0.133 | Techopenclaw ≈ $0.185 (InfinityRouter $0.43; TrollLLM `gpt-6-2-astra` ≈ $0.43) |
| Sol | Techopenclaw `gpt-5.6-sol` ≈ $0.022; `gpt-6.1/6.2-sol` ≈ $0.038 | Techopenclaw `gpt-5.6-sol` ≈ $0.031; `gpt-6.1/6.2-sol` ≈ $0.052 (InfinityRouter $0.108; TrollLLM `gpt-6.1-sol`/`gpt-6-2-sol` ≈ $0.108) |

**TrollLLM (2026-12-25, PAYG 650₫/$1):** giá đã nhân hệ số billing, không cache. Rẻ hơn InfinityRouter cho Opus 5-5 (×2,9), Astra gần bằng, Sol bằng IR; đắt hơn Techopenclaw PAYG ở Sol/Astra (×2–2,3), nhưng rẻ hơn Techopenclaw cho `claude-opus-5-5` ($0,198 vs $0,311) và `claude-haiku-5-5` ($0,0050 vs $0,0231). `/pricing` ghi 1.000₫/$1: ở mức đó mọi giá TrollLLM ×1,54 và Opus 5-5 ≈ $0,305 (ngang Techopenclaw). Giá 650₫ chưa xác minh bằng thanh toán thực.

Lưu ý: Techopenclaw output Opus 5-5/5-6 tăng lên 264 cr (cũ 35) nên `claude-opus-5-5` không còn rẻ nhất; Opus 5 / 4-8 là lựa chọn Opus rẻ nhất đang `ok`. PAYG InfinityRouter chỉ rẻ nhất cho DeepSeek Flash; với Sol/Astra/Opus Techopenclaw PAYG rẻ hơn 2–6×. Experiential rẻ hơn ở chỗ có model free-tier (GPT-6 Luna, DeepSeek Flash 1214 core, GPT-6.1 Terra cho Pro+), không phải Opus/Sol/Astra.

---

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
| OpenClaude VIP-100 | $100/ngày | $10,00 | 10,000M/ngày | **Lịch sử 2026-08-18** |

Không xếp hạng USD vs VND nếu chưa chọn tỷ giá; credit là đơn vị của từng provider, không so trực tiếp 8 cr với $7,20.[17][19]

Experiential allotment tháng không được coi là reset hàng ngày. OpenClaude chỉ làm mốc lịch sử, không phải báo giá hiện tại.[5][22]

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
| `gpt-5-6-sol` (alias `gpt-5.6-sol`) | $7.20 | $7.20 (OpenAI std) | $10.00 (lịch sử) | Giá/M total ngang Experiential OpenAI standard |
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
- OpenClaude chưa cập nhật được vì login gate. Các giá $5/$30 GPT 5.6 Sol, VIP-100/200 và cache rules cũ vẫn là **snapshot 2026-08-18**, không được xác nhận hiện tại.[22][23]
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
[24] https://api.experientiallabs.ai/api/models/claude-opus-5.5
[25] https://api.experientiallabs.ai/api/models/claude-haiku-5.5
[26] https://api.experientiallabs.ai/api/models/gemini-4-argon
[27] https://api.experientiallabs.ai/api/models/gemini-3.8-flash
[30] https://selora.lol/pricing
[31] https://selora.lol/#models
[32] https://infinityrouter.dev/payg-pricing
