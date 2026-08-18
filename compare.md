# So sánh Token/Ngày theo Provider — Claude & GPT 5.6 series

> **Cập nhật:** 2026-08-18 — Bổ sung GPT 5.6 series (sol/terra/luna), OpenClaude model list (sau login), so sánh opus-5/opus-4-8/sonnet-5/fable-5, cập nhật giá OpenClaude thực tế (claude-sonnet-4-6 = $2/$10, rẻ hơn Anthropic gốc).
>
> **Giả định workload:** 80% prompt input + 20% output, tính trên 1 triệu tổng tokens.
>
> **Định nghĩa cache hit:** tỷ lệ của riêng phần prompt input được phục vụ bằng Cache Read. Output không được cache.

---

## 📋 Bảng giá gói đăng ký

### 🐾 Techopenclaw (techopenclaw.com)

| Gói | Giá/tháng (VND) | Credits/ngày | Token/ngày (ước tính) |
|-----|----------------:|-------------:|---------------------:|
| Trial | 10.000 đ/ngày | 30 | ~6,3M |
| Starter | 299.000 đ | 100 | ~20M |
| Pro | 599.000 đ | 250 | ~50M |
| Ultra | 1.199.000 đ | 600 | ~120M |
| Supreme | 2.290.000 đ | 1.200 | ~240M |
| Pay As Go | nạp tùy ý | không giới hạn/ngày | — |

> Token/ngày ước tính dựa theo công bố của provider (~20M/100 credits). Credits/tháng = credits/ngày × 30.

### 🦊 Claudible (claudible.io)

| Gói | Giá/tháng (VND) | Giá/tuần (VND) | Credits/ngày |
|-----|----------------:|---------------:|-------------:|
| Pro | 760.000 đ | 200.000 đ | ☘️180 |
| Ultra | 1.680.000 đ | 400.000 đ | ☘️400 |
| Super Ultra | 3.600.000 đ | 1.000.000 đ | ☘️1.000 |
| Custom | 7.200.000 đ | — | ☘️2.000 |
| Pay-as-You-Go | nạp tùy ý | — | không hết hạn |

### 🌐 OpenClaude (open-claude.com)

| Gói | Giá/tháng (VND) | Giá Crypto | Budget/ngày |
|-----|----------------:|-----------:|------------:|
| VIP-100 | 1.200.000 đ | $60 | $100/ngày |
| VIP-200 | 2.000.000 đ | $100 | $200/ngày |
| Pay-As-You-Go | nạp tùy ý (VND/Crypto) | bonus 5–30% | không giới hạn/ngày |

> Budget reset mỗi ngày. Pay-As-You-Go: bonus +12% từ 500K₫, +20% từ 1M₫, +30% từ 2M₫.

---

## 💰 Bảng giá từng model

### 🐾 Techopenclaw — Giá theo credit/1M token

#### Claude (tách giá cache)

| Model | Input | Cache Read | Cache Write | Output | Trạng thái |
|-------|------:|-----------:|------------:|-------:|-----------|
| claude-fable-5 | 120 cr | 30 cr | 120 cr | 420 cr | ✅ Hoạt động |
| claude-opus-5 | 30 cr | 8 cr | 35 cr | 125 cr | ✅ Hoạt động |
| claude-opus-4-8 | 25 cr | 7,50 cr | 31,25 cr | 125 cr | ✅ Hoạt động |

#### Claude (gộp cache vào đầu vào — không tách giá cache)

| Model | Input | Output | Trạng thái |
|-------|------:|-------:|-----------|
| claude-opus-4-7 | 8 cr | 25 cr | ✅ Hoạt động |
| claude-opus-5-kiro | 15 cr | 30 cr | ✅ Hoạt động |
| claude-opus-4-6 | 5 cr | 15 cr | ✅ Hoạt động |
| claude-sonnet-5 | 4 cr | 10 cr | ✅ Hoạt động |
| claude-sonnet-4-6 | 3 cr | 7 cr | ✅ Hoạt động |

#### Các model khác

| Nhóm | Model | Input | Output | Trạng thái |
|------|-------|------:|-------:|-----------|
| Gemini | gemini-3.1-pro | 3 cr | 8 cr | ✅ Hoạt động |
| Gemini | gemini-3.6-flash | 3 cr | 8 cr | ✅ Hoạt động |
| GLM | glm-5.1 | 3 cr | 10 cr | ✅ Hoạt động |
| GLM | glm-5.2 | 6 cr | 12 cr | ✅ Hoạt động |
| GLM | glm-5.3 | 7 cr | 15 cr | ✅ Hoạt động |
| GPT | gpt-5.4 | 4 cr | 8 cr | ✅ Hoạt động |
| GPT | gpt-5.5 | 6 cr | 15 cr | ✅ Hoạt động |
| GPT | gpt-5.6-sol | 12 cr | 25 cr | ✅ Hoạt động |
| GPT | gpt-5.6-terra | 8 cr | 15 cr | ✅ Hoạt động |
| GROK | grok-4-6 | 7 cr | 15 cr | ✅ Hoạt động |
| GROK | grok-4.5 | 8 cr | 15 cr | ⚠️ Chập chờn |
| KIMI | kimi-k3 | 7 cr | 15 cr | ⚠️ Chập chờn |
| DeepSeek | deepseek-v4-flash | 2 cr | 6 cr | ⚠️ Chập chờn |
| DeepSeek | deepseek-v4-pro | 4 cr | 10 cr | ⚠️ Chập chờn |
| QWEN | qwen-3.8-max | 7 cr | 15 cr | ⚠️ Chập chờn |

---

### 🦊 Claudible — Giá theo ☘️ credit/1M token

#### Cổng VIP (vip.claudible.io) — Anthropic endpoint

| Model | Input | Cache Write | Cache Read | Output | Trạng thái |
|-------|------:|------------:|-----------:|-------:|-----------|
| claude-opus-5 | ☘️10,00 | ☘️12,50 | ☘️1,00 | ☘️35,00 | ✅ Operational |
| claude-opus-4-8 | ☘️10,00 | ☘️12,50 | ☘️1,00 | ☘️35,00 | ✅ Operational |
| claude-opus-4-7 | ☘️10,00 | — | — | ☘️35,00 | ✅ Operational |
| claude-opus-4-6 | ☘️10,00 | — | — | ☘️35,00 | ✅ Operational |
| claude-sonnet-5 | ☘️5,00 | ☘️6,25 | ☘️0,50 | ☘️20,00 | ✅ Operational |
| claude-sonnet-4-6 | ☘️3,00 | — | — | ☘️15,00 | ✅ Operational |
| claude-haiku-4-5 | ☘️1,00 | — | — | ☘️5,00 | ✅ Operational |
| claude-haiku-4-5-20251001 | ☘️1,00 | — | — | ☘️5,00 | ✅ Operational |

#### Cổng GPT (claude.claudible.io) — OpenAI Responses endpoint

| Model | Input | Cache Write | Cache Hit | Output | Trạng thái |
|-------|------:|------------:|----------:|-------:|-----------|
| gpt-5.6-sol | ☘️400 | ☘️500 | ☘️40 | ☘️2.000 | ✅ Operational |
| gpt-5.6-terra | ☘️200 | ☘️250 | ☘️20 | ☘️1.000 | ✅ Operational |
| gpt-5.6-luna | ☘️100 | ☘️125 | ☘️10 | ☘️400 | ✅ Operational |
| gpt-5.5 | ☘️400 | — | ☘️40 | ☘️2.000 | ✅ Operational |
| gpt-5.4 | ☘️200 | — | ☘️20 | ☘️1.000 | ✅ Operational |
| gpt-5.4-mini | ☘️67 | — | ☘️7 | ☘️333 | ✅ Operational |

#### Cổng Grok (grok.claudible.io)

| Model | Input | Cache Hit | Output | Trạng thái |
|-------|------:|----------:|-------:|-----------|
| grok-4.5 | ☘️20 | ☘️5 | ☘️50 | ⚠️ Degraded |
| grok-4.5-cli | ☘️20 | ☘️5 | ☘️50 | ⚠️ Degraded |

#### Cổng Trung (cn.claudible.io) — OpenAI-compatible

| Model | Input | Output | Trạng thái |
|-------|------:|-------:|-----------|
| deepseek-v4-flash | ☘️8 | ☘️16 | ✅ Operational |
| deepseek-v4-pro | ☘️80 | ☘️160 | ✅ Operational |
| glm-5.1 | ☘️320 | ☘️640 | ✅ Operational |
| kimi-k2.6 | ☘️240 | ☘️480 | ✅ Operational |
| mimo-v2.5 | ☘️8 | ☘️16 | ✅ Operational |
| mimo-v2.5-pro | ☘️80 | ☘️160 | ✅ Operational |
| qwen3.6-plus | ☘️84 | ☘️168 | ✅ Operational |
| qwen3.7-max | ☘️115 | ☘️345 | ✅ Operational |
| qwen3.7-plus | ☘️18 | ☘️74 | ✅ Operational |

#### Cổng Minimax (minimax.claudible.io) — tính theo request

| Model | Giá/request | Trạng thái |
|-------|------------:|-----------|
| MiniMax-CodingPlan | ☘️0,15/req | ❌ Outage |
| MiniMax-M2.7 | ☘️0,15/req | ❌ Outage |
| MiniMax-M2.7-highspeed | ☘️0,15/req | ❌ Outage |
| MiniMax-M3 | ☘️0,20/req | ❌ Outage |

---

### 🌐 OpenClaude — Giá theo USD/1M token (giá thực tế sau login)

> OpenClaude dùng giá riêng, **rẻ hơn Anthropic gốc** ở một số model (sonnet-4-6 chỉ $2/$10 thay vì $3/$15). Không có cache pricing riêng — tất cả qua OpenAI-compatible endpoint.

| Model | Input | Output | Ghi chú |
|-------|------:|-------:|---------|
| fable-5 | $10,00 | $50,00 | Claude Fable 5 — Flagship |
| claude-opus-4-8 | $5,00 | $25,00 | Flagship |
| claude-opus-4-8-thinking | $5,00 | $25,00 | Flagship + thinking |
| claude-opus-4-7 | $5,00 | $25,00 | Flagship |
| claude-opus-4-7-thinking | $5,00 | $25,00 | Flagship + thinking |
| claude-opus-4-6 | $5,00 | $25,00 | Flagship |
| claude-opus-4-6-thinking | $5,00 | $25,00 | Flagship + thinking |
| claude-opus-4-5 | $5,00 | $25,00 | Powerful |
| claude-sonnet-5 | $3,00 | $15,00 | |
| claude-sonnet-4-6 | **$2,00** | **$10,00** | ⚡ Rẻ hơn Anthropic 33% |
| claude-haiku-4-5 | $1,00 | $5,00 | Fast |

> **Lưu ý:** OpenClaude **không có claude-opus-5** trong danh sách. Fable-5 là flagship cao nhất.
> Ngoài ra còn có: gpt-5, gpt-5.5, gpt-5.6, gpt-5.6-sol/terra, gpt-5.5-xhigh, gpt-5.4-mini, codex-auto-review, glm-5, deepseek-v3.2, minimax-m2.1, mimo-v2.5-pro/tts.

---

## 📐 Công thức tính — 80% input / 20% output

Chi phí/1M tổng tokens = `0,8 × input_price + 0,2 × output_price`

### 🌐 OpenClaude ($/1M)

| Model | Input | Output | Chi phí/1M tổng tokens |
|-------|------:|-------:|------------------------:|
| fable-5 | $10,00 | $50,00 | **$18,00** |
| claude-opus-4-8 | $5,00 | $25,00 | **$9,00** |
| claude-sonnet-5 | $3,00 | $15,00 | **$5,40** |
| claude-sonnet-4-6 | $2,00 | $10,00 | **$3,60** |
| claude-haiku-4-5 | $1,00 | $5,00 | **$1,80** |

### 🐾 Techopenclaw (credit/1M)

| Model | Input | Output | Chi phí/1M tổng tokens |
|-------|------:|-------:|------------------------:|
| claude-fable-5 | 120 cr | 420 cr | **180 cr** |
| claude-opus-5 | 30 cr | 125 cr | **49 cr** |
| claude-opus-4-8 | 25 cr | 125 cr | **45 cr** |
| claude-opus-5-kiro | 15 cr | 30 cr | **18 cr** |
| claude-opus-4-7 | 8 cr | 25 cr | **11,4 cr** |
| claude-sonnet-5 | 4 cr | 10 cr | **5,2 cr** |
| claude-sonnet-4-6 | 3 cr | 7 cr | **3,8 cr** |

### 🦊 Claudible VIP (☘️/1M)

| Model | Input | Output | Chi phí/1M tổng tokens |
|-------|------:|-------:|------------------------:|
| claude-opus-5 | ☘️10,00 | ☘️35,00 | **☘️15,00** |
| claude-opus-4-8 | ☘️10,00 | ☘️35,00 | **☘️15,00** |
| claude-sonnet-5 | ☘️5,00 | ☘️20,00 | **☘️8,00** |
| claude-sonnet-4-6 | ☘️3,00 | ☘️15,00 | **☘️5,40** |
| claude-haiku-4-5 | ☘️1,00 | ☘️5,00 | **☘️1,80** |

---

## 🧮 Tokens/ngày theo model và gói

### Model: `claude-sonnet-5`

| Provider | Gói | Giá/tháng (VND) | Budget/ngày | Tokens/ngày |
|----------|-----|-----------------:|-------------:|-------------:|
| 🌐 OpenClaude | VIP-100 | 1.200.000 đ | $100 | **~18,5M** |
| 🌐 OpenClaude | VIP-200 | 2.000.000 đ | $200 | **~37,0M** |
| 🐾 Techopenclaw | Starter | 299.000 đ | 100 cr | **~19,2M** |
| 🐾 Techopenclaw | Pro | 599.000 đ | 250 cr | **~48,1M** |
| 🐾 Techopenclaw | Ultra | 1.199.000 đ | 600 cr | **~115,4M** |
| 🐾 Techopenclaw | Supreme ⭐ | 2.290.000 đ | 1.200 cr | **~230,8M** |
| 🦊 Claudible | Pro | 760.000 đ | ☘️180 | **~22,5M** |
| 🦊 Claudible | Ultra | 1.680.000 đ | ☘️400 | **~50,0M** |
| 🦊 Claudible | Super Ultra | 3.600.000 đ | ☘️1.000 | **~125,0M** |
| 🦊 Claudible | Custom | 7.200.000 đ | ☘️2.000 | **~250,0M** |

> Techopenclaw Starter (299K₫, ~19,2M) nhỉnh hơn OpenClaude VIP-100 (1,2M₫, ~18,5M) với chi phí chỉ **1/4** — đây là điểm nổi bật nhất của sonnet-5.

### Model: `claude-sonnet-4-6`

| Provider | Gói | Giá/tháng (VND) | Budget/ngày | Tokens/ngày |
|----------|-----|-----------------:|-------------:|-------------:|
| 🌐 OpenClaude | VIP-100 | 1.200.000 đ | $100 | **~27,8M** |
| 🌐 OpenClaude | VIP-200 | 2.000.000 đ | $200 | **~55,6M** |
| 🐾 Techopenclaw | Starter | 299.000 đ | 100 cr | **~26,3M** |
| 🐾 Techopenclaw | Pro | 599.000 đ | 250 cr | **~65,8M** |
| 🐾 Techopenclaw | Ultra | 1.199.000 đ | 600 cr | **~157,9M** |
| 🐾 Techopenclaw | Supreme ⭐ | 2.290.000 đ | 1.200 cr | **~315,8M** |
| 🦊 Claudible | Pro | 760.000 đ | ☘️180 | **~33,3M** |
| 🦊 Claudible | Ultra | 1.680.000 đ | ☘️400 | **~74,1M** |
| 🦊 Claudible | Super Ultra | 3.600.000 đ | ☘️1.000 | **~185,2M** |
| 🦊 Claudible | Custom | 7.200.000 đ | ☘️2.000 | **~370,4M** |

> ⚡ OpenClaude sonnet-4-6 ($2/$10) cho **~27,8M/ngày** với VIP-100 — nhiều hơn **50%** so với giá Anthropic gốc ($3/$15 → 18,5M).

### Model: `claude-opus-4-8`

| Provider | Gói | Giá/tháng (VND) | Budget/ngày | Tokens/ngày |
|----------|-----|-----------------:|-------------:|-------------:|
| 🌐 OpenClaude | VIP-100 | 1.200.000 đ | $100 | **~11,1M** |
| 🌐 OpenClaude | VIP-200 | 2.000.000 đ | $200 | **~22,2M** |
| 🐾 Techopenclaw | Starter | 299.000 đ | 100 cr | **~2,2M** |
| 🐾 Techopenclaw | Pro | 599.000 đ | 250 cr | **~5,6M** |
| 🐾 Techopenclaw | Ultra | 1.199.000 đ | 600 cr | **~13,3M** |
| 🐾 Techopenclaw | Supreme ⭐ | 2.290.000 đ | 1.200 cr | **~26,7M** |
| 🦊 Claudible | Pro | 760.000 đ | ☘️180 | **~12,0M** |
| 🦊 Claudible | Ultra | 1.680.000 đ | ☘️400 | **~26,7M** |
| 🦊 Claudible | Super Ultra | 3.600.000 đ | ☘️1.000 | **~66,7M** |
| 🦊 Claudible | Custom | 7.200.000 đ | ☘️2.000 | **~133,3M** |

### Model: `claude-opus-5`

> OpenClaude không có claude-opus-5 — opus-4-8 ($5/$25) là gần nhất, cùng giá trên Techopenclaw/Claudible.

| Provider | Gói | Giá/tháng (VND) | Budget/ngày | Tokens/ngày |
|----------|-----|-----------------:|-------------:|-------------:|
| 🐾 Techopenclaw | Starter | 299.000 đ | 100 cr | **~2,0M** |
| 🐾 Techopenclaw | Pro | 599.000 đ | 250 cr | **~5,1M** |
| 🐾 Techopenclaw | Ultra | 1.199.000 đ | 600 cr | **~12,2M** |
| 🐾 Techopenclaw | Supreme ⭐ | 2.290.000 đ | 1.200 cr | **~24,5M** |
| 🦊 Claudible | Pro | 760.000 đ | ☘️180 | **~12,0M** |
| 🦊 Claudible | Ultra | 1.680.000 đ | ☘️400 | **~26,7M** |
| 🦊 Claudible | Super Ultra | 3.600.000 đ | ☘️1.000 | **~66,7M** |
| 🦊 Claudible | Custom | 7.200.000 đ | ☘️2.000 | **~133,3M** |

### Model: `claude-fable-5`

> Claudible không có fable-5.

| Provider | Gói | Giá/tháng (VND) | Budget/ngày | Tokens/ngày |
|----------|-----|-----------------:|-------------:|-------------:|
| 🌐 OpenClaude | VIP-100 | 1.200.000 đ | $100 | **~5,56M** |
| 🌐 OpenClaude | VIP-200 | 2.000.000 đ | $200 | **~11,1M** |
| 🐾 Techopenclaw | Starter | 299.000 đ | 100 cr | **~0,56M** |
| 🐾 Techopenclaw | Pro | 599.000 đ | 250 cr | **~1,39M** |
| 🐾 Techopenclaw | Ultra | 1.199.000 đ | 600 cr | **~3,33M** |
| 🐾 Techopenclaw | Supreme ⭐ | 2.290.000 đ | 1.200 cr | **~6,67M** |

> OpenClaude VIP-100 (~5,56M) thắng Techopenclaw Supreme (~6,67M) ở mức giá ~1,2M₫ so với 2,29M₫ — **hiệu quả hơn gần 2× về giá** với fable-5.

---

## 🧮 Tokens/ngày — GPT 5.6 series

> GPT 5.6 có mặt trên **OpenClaude** (OpenAI-compat) và **Techopenclaw** (credit). Claudible cung cấp riêng qua cổng GPT với giá ☘️ rất cao — chủ yếu phù hợp với Pay-as-You-Go, không khuyến nghị dùng gói tháng.

### Công thức (80% input / 20% output)

| Model | OpenClaude ($/1M) | Techopenclaw (cr/1M) | Claudible GPT (☘️/1M) |
|-------|------------------:|---------------------:|----------------------:|
| `gpt-5.6-sol` | 0,8×$5+0,2×$30 = **$10,00** | 0,8×12+0,2×25 = **14,6 cr** | 0,8×☘️400+0,2×☘️2000 = **☘️720** |
| `gpt-5.6-terra` | 0,8×$2,5+0,2×$15 = **$5,00** | 0,8×8+0,2×15 = **9,4 cr** | 0,8×☘️200+0,2×☘️1000 = **☘️360** |
| `gpt-5.6` | 0,8×$5+0,2×$30 = **$10,00** | — | — |
| `gpt-5.6-luna` | — | — | 0,8×☘️100+0,2×☘️400 = **☘️160** |

### Model: `gpt-5.6-sol`

| Provider | Gói | Giá/tháng (VND) | Budget/ngày | Tokens/ngày |
|----------|-----|-----------------:|-------------:|-------------:|
| 🌐 OpenClaude | VIP-100 | 1.200.000 đ | $100 | **~10,0M** |
| 🌐 OpenClaude | VIP-200 | 2.000.000 đ | $200 | **~20,0M** |
| 🐾 Techopenclaw | Starter | 299.000 đ | 100 cr | **~6,8M** |
| 🐾 Techopenclaw | Pro | 599.000 đ | 250 cr | **~17,1M** |
| 🐾 Techopenclaw | Ultra | 1.199.000 đ | 600 cr | **~41,1M** |
| 🐾 Techopenclaw | Supreme ⭐ | 2.290.000 đ | 1.200 cr | **~82,2M** |
| 🦊 Claudible GPT | Pro | 760.000 đ | ☘️180 | **~0,25M** |
| 🦊 Claudible GPT | Ultra | 1.680.000 đ | ☘️400 | **~0,56M** |

### Model: `gpt-5.6-terra`

| Provider | Gói | Giá/tháng (VND) | Budget/ngày | Tokens/ngày |
|----------|-----|-----------------:|-------------:|-------------:|
| 🌐 OpenClaude | VIP-100 | 1.200.000 đ | $100 | **~20,0M** |
| 🌐 OpenClaude | VIP-200 | 2.000.000 đ | $200 | **~40,0M** |
| 🐾 Techopenclaw | Starter | 299.000 đ | 100 cr | **~10,6M** |
| 🐾 Techopenclaw | Pro | 599.000 đ | 250 cr | **~26,6M** |
| 🐾 Techopenclaw | Ultra | 1.199.000 đ | 600 cr | **~63,8M** |
| 🐾 Techopenclaw | Supreme ⭐ | 2.290.000 đ | 1.200 cr | **~127,7M** |
| 🦊 Claudible GPT | Pro | 760.000 đ | ☘️180 | **~0,50M** |
| 🦊 Claudible GPT | Ultra | 1.680.000 đ | ☘️400 | **~1,11M** |

### Model: `gpt-5.6-luna` (Claudible only)

| Provider | Gói | Giá/tháng (VND) | Budget/ngày | Tokens/ngày |
|----------|-----|-----------------:|-------------:|-------------:|
| 🦊 Claudible GPT | Pro | 760.000 đ | ☘️180 | **~1,13M** |
| 🦊 Claudible GPT | Ultra | 1.680.000 đ | ☘️400 | **~2,50M** |
| 🦊 Claudible GPT | Super Ultra | 3.600.000 đ | ☘️1.000 | **~6,25M** |

### So sánh GPT 5.6 cùng mức giá ~1,2M₫

| Provider | Gói | gpt-5.6-sol | gpt-5.6-terra | gpt-5.6-luna |
|----------|-----|------------:|--------------:|-------------:|
| 🌐 OpenClaude | VIP-100 | **~10,0M** | **~20,0M** | — |
| 🐾 Techopenclaw | Ultra | **~41,1M** | **~63,8M** | — |
| 🦊 Claudible GPT | Ultra (1,68M₫) | **~0,56M** | **~1,11M** | **~2,50M** |

> **Kết luận GPT 5.6:** Techopenclaw thắng tuyệt đối về tokens/ngày cho gpt-5.6-sol (~4× OpenClaude) và gpt-5.6-terra (~3,2× OpenClaude). Claudible GPT rất đắt — chỉ phù hợp nếu cần tính năng riêng của cổng này. `gpt-5.6-luna` chỉ có trên Claudible.

---

## 📊 So sánh cùng mức giá — tất cả model

### ~600.000–760.000 đ/tháng

| Provider | Gói | Giá/tháng | sonnet-4-6 | sonnet-5 | opus-4-8 | opus-5 | fable-5 |
|----------|-----|-----------:|-----------:|---------:|---------:|-------:|--------:|
| 🐾 Techopenclaw | Pro | 599.000 đ | **~65,8M** | **~48,1M** | **~5,6M** | **~5,1M** | **~1,39M** |
| 🦊 Claudible | Pro | 760.000 đ | **~33,3M** | **~22,5M** | **~12,0M** | **~12,0M** | — |

→ Techopenclaw thắng về sonnet. Claudible thắng về opus-4-8/opus-5 (**2,1×**).

### ~1.200.000–1.680.000 đ/tháng

| Provider | Gói | Giá/tháng | sonnet-4-6 | sonnet-5 | opus-4-8 | opus-5 | fable-5 |
|----------|-----|-----------:|-----------:|---------:|---------:|-------:|--------:|
| 🌐 OpenClaude | VIP-100 | 1.200.000 đ | **~27,8M** | **~18,5M** | **~11,1M** | — | **~5,56M** |
| 🐾 Techopenclaw | Ultra | 1.199.000 đ | **~157,9M** | **~115,4M** | **~13,3M** | **~12,2M** | **~3,33M** |
| 🦊 Claudible | Ultra | 1.680.000 đ | **~74,1M** | **~50,0M** | **~26,7M** | **~26,7M** | — |

→ Claudible Ultra thắng về opus-4-8/opus-5 (**2×** Techopenclaw). OpenClaude thắng về fable-5.

### ~2.000.000–2.300.000 đ/tháng

| Provider | Gói | Giá/tháng | sonnet-4-6 | sonnet-5 | opus-4-8 | opus-5 | fable-5 |
|----------|-----|-----------:|-----------:|---------:|---------:|-------:|--------:|
| 🌐 OpenClaude | VIP-200 | 2.000.000 đ | **~55,6M** | **~37,0M** | **~22,2M** | — | **~11,1M** |
| 🐾 Techopenclaw | Supreme ⭐ | 2.290.000 đ | **~315,8M** | **~230,8M** | **~26,7M** | **~24,5M** | **~6,67M** |

---

## 💾 Cache — Techopenclaw vs Anthropic gốc

### Techopenclaw (credit/1M) — các model có cache riêng

| Model | Input | Cache Read | Cache Write | Output |
|-------|------:|-----------:|------------:|-------:|
| claude-fable-5 | 120 cr | 30 cr | 120 cr | 420 cr |
| claude-opus-5 | 30 cr | 8 cr | 35 cr | 125 cr |
| claude-opus-4-8 | 25 cr | 7,5 cr | 31,25 cr | 125 cr |

### Anthropic API gốc (tham khảo) — `claude-sonnet-4-6`

| TTL | Cache Write | Cache Read | So với input |
|-----|------------:|-----------:|-------------:|
| 5 phút | $3,75/1M | $0,30/1M | Write 1,25× / Read 0,1× |
| 1 giờ | $6,00/1M | $0,30/1M | Write 2× / Read 0,1× |

- Cache 5 phút có lợi từ **request thứ hai**; cache 1 giờ từ **request thứ ba**.

---

## 💡 Kết luận

| Model | Provider tốt nhất | Lý do |
|-------|-------------------|-------|
| **sonnet-4-6** | 🐾 Techopenclaw | Token/ngày cao nhất ở mọi mức giá |
| **sonnet-5** | 🐾 Techopenclaw | Techopenclaw Starter (299K₫) ~19,2M ≈ OpenClaude VIP-100 (1,2M₫) ~18,5M |
| **opus-4-8** | 🦊 Claudible | ~2× Techopenclaw ở cùng mức giá; OpenClaude tương đương Claudible Pro |
| **opus-5** | 🦊 Claudible | ~2× Techopenclaw ở cùng mức giá |
| **fable-5** | 🌐 OpenClaude | VIP-100 (1,2M₫) = 5,56M — hiệu quả hơn Techopenclaw Supreme (2,29M₫) |

- **OpenClaude:** giá thực tế rẻ hơn Anthropic gốc — sonnet-4-6 chỉ $2/$10, cho ~27,8M tokens/ngày VIP-100. Fable-5 hiệu quả nhất về giá/token. Không có claude-opus-5.
- **Techopenclaw:** token/ngày cao nhất cho dòng sonnet. Với opus và fable, lợi thế giảm mạnh. Điểm nổi bật: Starter (299K₫) cho sonnet-5 ~19,2M/ngày — tương đương OpenClaude VIP-100 (1,2M₫).
- **Claudible:** lợi thế rõ nhất với opus-4-8 và opus-5 — ~2× Techopenclaw ở cùng mức giá. Không có fable-5.

> Giả định 80% input / 20% output. Workload output nhiều hơn sẽ bất lợi hơn với model đắt tiền. Các đơn vị `$`, `credit` và `☘️` là hệ thống budget riêng biệt của từng provider.

---

## 📎 Nguồn dữ liệu

| Provider | URL | Ngày cập nhật |
|----------|-----|--------------|
| Claudible Model Hub | https://claudible.io/model-hub | 2026-08-18 |
| Claudible Pricing | https://claudible.io/docs/pricing | 2026-08-18 |
| OpenClaude Pricing | https://open-claude.com/#pricing | 2026-08-18 |
| OpenClaude Models | https://open-claude.com/models | 2026-08-18 |
| Techopenclaw Pricing | https://techopenclaw.com/#pricing | 2026-08-18 |
| Anthropic API (claude-api skill) | https://anthropic.com | 2026-08-18 |
