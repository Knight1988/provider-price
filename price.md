# Bảng Giá Dịch Vụ / Price List

---

## 🥇 VIP-100

| Thông tin | Chi tiết |
|-----------|----------|
| **Giá (VND)** | 1.200.000 đ |
| **Giá (Crypto)** | $60 |
| **Credit hàng ngày** | $100 / ngày (reset mỗi ngày) |
| **Thời hạn** | 30 ngày |
| **AI Models** | Tất cả các mô hình AI |

### Tính năng:
- ✅ Reset $100 credit mỗi ngày
- ✅ 30 ngày sử dụng
- ✅ Bao gồm tất cả các mô hình AI

### Thanh toán:
- 💳 **[Buy Now](#)** — Thanh toán thông thường
- 🪙 **[Mua bằng Crypto](#)** — Thanh toán bằng tiền điện tử ($60)

---

## 🥈 VIP-200

| Thông tin | Chi tiết |
|-----------|----------|
| **Giá (VND)** | 2.000.000 đ |
| **Giá (Crypto)** | $100 |
| **Credit hàng ngày** | $200 / ngày (reset mỗi ngày) |
| **Thời hạn** | 30 ngày |
| **AI Models** | Tất cả các mô hình AI |

### Tính năng:
- ✅ Reset $200 credit mỗi ngày
- ✅ 30 ngày sử dụng
- ✅ Bao gồm tất cả các mô hình AI

### Thanh toán:
- 💳 **[Buy Now](#)** — Thanh toán thông thường
- 🪙 **[Mua bằng Crypto](#)** — Thanh toán bằng tiền điện tử ($100)

---

> **Lưu ý:** "Reset $100/ngày" hay "Reset $200/ngày" có nghĩa là **credit sử dụng AI được nạp lại mỗi ngày** theo mức gói tương ứng. Credit không dùng hết trong ngày sẽ **không cộng dồn** sang ngày tiếp theo.

---

## 🤖 Model Pricing (per 1M tokens)

> Nguồn: [open-claude.com/models](https://open-claude.com/models)

### 🟣 Anthropic

| Model | Tags | Input | Cache Read | Cache Write 5m | Cache Write 1h | Output |
|-------|------|-------|------------|----------------|----------------|--------|
| `claude-opus-4-7` | Flagship | $5.00 | $0.50 | $6.25 | $10.00 | $25.00 |
| `claude-opus-4-8` | Flagship | $5.00 | $0.50 | $6.25 | $10.00 | $25.00 |
| `claude-opus-4-6` | Flagship | $5.00 | $0.50 | $6.25 | $10.00 | $25.00 |
| `claude-opus-4-5` | Powerful | $5.00 | $0.50 | $6.25 | $10.00 | $25.00 |
| `claude-sonnet-4-6` | — | $3.00 | $0.30 | $3.75 | $6.00 | $15.00 |
| `claude-sonnet-4-5` | — | $3.00 | $0.30 | $3.75 | $6.00 | $15.00 |
| `claude-haiku-4-5` | Fast | $1.00 | $0.10 | $1.25 | $2.00 | $5.00 |

> **Prompt cache:** Cache Read = 10% giá input thường; Cache Write 5m = 125%; Cache Write 1h = 200%. Đơn vị của tất cả cột là **USD/1M tokens**.

#### Đối chiếu chi phí OpenClaude

Công thức khi không có Cache Write:

```text
Cost = Input × Input rate + Cached × Cache Read rate + Output × Output rate
```

| Model | Input | Cached | Output | Chi phí cache | Tổng chính xác | OpenClaude |
|-------|------:|-------:|-------:|--------------:|---------------:|-----------:|
| `claude-sonnet-4-6` | 30.321 | 268 | 6.631 | $0.0000804 | $0.1905084 | $0.1905 |
| `claude-opus-4-8` | 46 | 65 | 1.274 | $0.0000325 | $0.0321125 | $0.0321 |
| `claude-opus-4-8` | 30.062 | 268 | 341 | $0.0001340 | $0.1589690 | $0.1590 |

- Tổng 3 request thành công: **$0.3815899** (hiển thị **$0.3816**).
- 601 cached tokens tốn **$0.0002469**, thay vì **$0.0024690** theo giá input thường.
- Tiết kiệm nhờ cache: **$0.0022221** (90% trên phần cached, khoảng 0,58% tổng hóa đơn).
- Cache hit của mẫu là **601 / (60.429 + 601) ≈ 0,98%** tổng prompt tokens; tỷ lệ này thấp nên mức tiết kiệm trên toàn hóa đơn còn nhỏ.
- Cột `Input` là token không cache; `Cached` được tính riêng. Hai request `Failed` không có usage nên không phát sinh phí token trong bảng này.

### 🟢 OpenAI

| Model | Tags | Input | Output |
|-------|------|-------|--------|
| `gpt-5.4-image` | Flagship | $40.00 | $150.00 |
| `gpt-5.5-xhigh` | Code | $7.50 | $35.00 |
| `gpt-5.5` | Code | $5.00 | $30.00 |
| `gpt-5.4-xhigh` | Flagship | $3.00 | $20.00 |
| `gpt-5.4` | Flagship | $2.50 | $15.00 |
| `gpt-5` | — | $1.25 | $10.00 |
| `gpt-image-2` | — | $8.00 | $30.00 |

### 🔵 Xiaomi

| Model | Tags | Input | Output |
|-------|------|-------|--------|
| `mimo-v2.5-tts` | — | $2.00 | $6.00 |
| `mimo-v2.5-pro` | Code, Fast | $1.00 | $3.00 |
| `mimo-v2.5` | Fast | $1.00 | $5.00 |

### ⚫ xAI

| Model | Tags | Input | Output |
|-------|------|-------|--------|
| `glm-5.1` | — | $1.50 | $5.00 |
| `deepseek-v4-flash` | Fast | $0.14 | $0.28 |

---

## 🐾 Techopenclaw Pricing

> Nguồn: [techopenclaw.com/#pricing](https://techopenclaw.com/#pricing)
> Thanh toán bằng VND qua PayOS. Đơn vị: **credit** (xem bảng quy đổi bên dưới).

### Gói dịch vụ

| Gói | Giá | Credit/ngày | Credit/tháng | Thời hạn | Models |
|-----|-----|-------------|--------------|----------|--------|
| **Trial** | 10.000 ₫ | 50 | — | 1 ngày | Claude, Gemini, OpenAI |
| **Starter** | 299.000 ₫ | 100 | 3.000 | 1 tháng | Claude, Gemini, OpenAI |
| **Pro** ⭐ | 599.000 ₫ | 250 | 7.500 | 1 tháng | Claude, Gemini, OpenAI |
| **Ultra** | 1.199.000 ₫ | 600 | 18.000 | 1 tháng | Claude, Gemini, OpenAI |

### Quy đổi Credit theo Model (per 1M tokens)

| Model | Input | Output |
|-------|-------|--------|
| `claude-opus-4-8` | 10 credit | 30 credit |
| `claude-opus-4-6` | 5 credit | 10 credit |
| `claude-sonnet-4-6` | 3 credit | 7 credit |
| `gemini-3.5-flash` | 4 credit | 8 credit |
| `gemini-3.1-pro` | 5 credit | 15 credit |
| `gpt-5.5` | 5 credit | 10 credit |
| `gpt-5.4` | 5 credit | 12 credit |
| `gpt-5.3-codex` | 3 credit | 10 credit |
| `gpt-5.2-codex` | 3 credit | 10 credit |
| `glm-5.1` | 5 credit | 10 credit |

> **Lưu ý:** Hạn mức credit reset theo **Rolling Window** (chu kỳ 2h hoặc 5h). Credit top-up không hết hạn và chỉ được dùng sau khi hạn mức gói trong window đã hết.

---

## 🦊 Claudible Pricing

> Nguồn: [claudible.io/docs/pricing](https://claudible.io/docs/pricing) · [claudible.io/model-hub](https://claudible.io/model-hub)
> Đơn vị: **☘️ credit**. Credit reset hàng ngày lúc nửa đêm.

### Gói đăng ký tháng

| Gói | Giá | Credit/ngày | Ghi chú |
|-----|-----|-------------|---------|
| **Pro** | 760.000 ₫/tháng | 180 | Balanced for most users |
| **Ultra** ⭐ | 1.680.000 ₫/tháng | 400 | Early access to new models |
| **Super Ultra** | 3.600.000 ₫/tháng | 1.000 | For power users |
| **Custom** | 7.200.000 ₫/tháng | 2.000 | Maximum capacity |

> Tất cả gói đều bao gồm: Free MCP Answer Engine (web search & Q&A).
> Pay-as-you-go: nạp bất kỳ mức nào, credit không hết hạn (giá cao hơn gói tháng).

### Model Hub — Cổng VIP (`vip.claudible.io`)

> Endpoint: `/v1/chat/completions`, `/v1/messages`, `/v1/messages/count_tokens`

| Model | Input | Output |
|-------|-------|--------|
| `claude-haiku-4-5` | ☘️1.00 | ☘️5.00 |
| `claude-haiku-4-5-20251001` | ☘️1.00 | ☘️5.00 |
| `claude-sonnet-4-6` | ☘️3.00 | ☘️15.00 |
| `claudible` | ☘️4.00 | ☘️10.00 |
| `claude-opus-4-6` | ☘️10.00 | ☘️35.00 |
| `claude-opus-4-7` | ☘️10.00 | ☘️35.00 |
| `claude-opus-4-8` | ☘️10.00 | ☘️35.00 |

### Model Hub — Cổng Model Trung (`cn.claudible.io`)

> Endpoint: `/v1/chat/completions`, `/chat/completions` · Có prompt caching

| Model | Input | Output |
|-------|-------|--------|
| `deepseek-v4-flash` | ☘️8.00 | ☘️16.00 |
| `qwen3.6-plus` | ☘️84.00 | ☘️168.00 |
| `deepseek-v4-pro` | ☘️80.00 | ☘️160.00 |
| `kimi-k2.6` | ☘️240.00 | ☘️480.00 |
| `glm-5.1` | ☘️320.00 | ☘️640.00 |

### Model Hub — Cổng Minimax (`minimax.claudible.io`)

> Endpoint: `/messages`, `/v1/messages`, `/v1/chat/completions`, `/v1/coding_plan` · Giá: **☘️/request**

| Model | Giá |
|-------|-----|
| `MiniMax-CodingPlan` | ☘️0.15/req |
| `MiniMax-M2.7` | ☘️0.15/req |
| `MiniMax-M2.7-highspeed` | ☘️0.15/req |
| `MiniMax-M3` | ☘️0.20/req |

### Model Hub — Cổng Claude Subscription & GPT (`claude.claudible.io`)

> Endpoint: `/v1/messages`, `/v1/responses` · *Claude đang tắt, chỉ available GPT qua Responses*

| Model | Input | Output | Cache Hit |
|-------|-------|--------|-----------|
| `gpt-5.4` | ☘️200.00 | ☘️1000.00 | ☘️20.00 |
| `gpt-5.4-mini` | ☘️67.00 | ☘️333.00 | ☘️7.00 |
| `gpt-5.5` | ☘️400.00 | ☘️2000.00 | ☘️40.00 |

### Model Hub — Cổng Codex (`codex.claudible.io`)

> Endpoint: `/v1/responses` · Dùng được Openclaw, Codex CLI, Opencode

| Model | Tags | Input | Output |
|-------|------|-------|--------|
| `codex-auto-review` | code, analysis | ☘️10.00 | ☘️20.00 |
| `gpt-5.3-codex` | code, analysis | ☘️15.00 | ☘️40.00 |
| `gpt-5.4` | code, analysis | ☘️15.00 | ☘️40.00 |
| `gpt-5.4-mini` | code, analysis | ☘️5.00 | ☘️20.00 |
| `gpt-5.5` | code, analysis | ☘️20.00 | ☘️70.00 |
