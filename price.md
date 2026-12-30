# Bảng Giá Dịch Vụ / Price List

> **Rà soát:** 2026-12-30 (thêm MartLLM + OpenGateway PAYG, family DeepSeek trên site). 2026-12-29 (Techopenclaw — bỏ subscription, PAYG only; OpenClaude mở lại — models + plans đọc được qua API public). Claudible/Experiential/Selora/InfinityRouter/TrollLLM từ 2026-12-25. Mỗi provider ghi riêng ngày xác minh; giá cũ chưa truy cập được không được coi là giá hiện hành.

---

## 🌐 OpenClaude (open-claude.com)

> **Xác minh:** 2026-12-29 qua `open-claude.com/api/models` (31 model, public, không cần login) và `open-claude.com/api/payment/plan-pricing` (5 gói VIP, public). Site Next.js render client-side; endpoint `/api/wallet/topup/crypto/tiers` vẫn 403 nhưng bảng PAYG nằm trong JS bundle trang chủ (`app/page-*.js`): 5 mốc nạp 100k–2M VND → $100–$2.600 quota, bonus +5% đến +30%.[22][23][40]
>
> **Đơn vị:** USD/1M tokens cho model; quota gói tính bằng "quota credit" ($1 quota ≈ $1 usage theo giá niêm yết — chưa kiểm chứng bằng request thật). OpenAI-compatible endpoint. **Không có cache pricing riêng.**
>
> Nguồn: [open-claude.com/api/models](https://open-claude.com/api/models) · [open-claude.com/api/payment/plan-pricing](https://open-claude.com/api/payment/plan-pricing) · [open-claude.com](https://open-claude.com)

### Gói VIP (reset hàng ngày, kỳ 30 ngày)

| Gói | Giá (VND) | Giá (Crypto) | Reset/ngày | Thời hạn |
|-----|----------:|-------------:|-----------:|---------|
| **VIP-100** | 1.200.000 đ | $60 | $100/ngày | 30 ngày |
| **VIP-200** | 2.000.000 đ | $100 | $200/ngày | 30 ngày |
| VIP-300 | 2.800.000 đ | — (chưa bật crypto) | $300/ngày | 30 ngày |
| VIP-500 | 4.400.000 đ | — | $500/ngày | 30 ngày |
| VIP-800 | 6.000.000 đ | — | $800/ngày | 30 ngày |

> API trả `allowance` = 50.000.000 / 100.000.000 / 150.000.000 / 250.000.000 / 400.000.000 đơn vị quota — khớp tên gói ($100–$800/ngày), đơn vị quy đổi chính xác chưa công bố. Chỉ VIP-100 và VIP-200 bật thanh toán crypto trên trang chủ; 3 gói lớn hơn chỉ nhận VND.

### Pay-As-You-Go (top-up)

| Nạp (VND) | Tương đương | Bonus |
|----------:|------------:|------:|
| 100.000 đ | $100 quota | — |
| 200.000 đ | $210 quota | +5% |
| 500.000 đ | $560 quota | +12% |
| 1.000.000 đ | $1.200 quota | +20% |
| 2.000.000 đ | $2.600 quota | +30% |

> Credit không hết hạn. Thanh toán bằng VND hoặc Crypto (PayOS/crypto invoice). Tỉ giá thực tế ~1.000đ/$1 quota ở mốc nhỏ nhất — rẻ hơn nhiều so với giá niêm yết model USD, cần kiểm chứng bằng request thật trước khi xếp hạng.

### Model Pricing (per 1M tokens)

Nguồn `/api/models` 2026-12-29 — 31 entry (30 model tính phí + 1 model image tính theo request). Biến thể `*-thinking` cùng giá với bản gốc.

#### 🟣 Anthropic

| Model | Tags | Input | Output |
|-------|------|------:|-------:|
| `fable-5` | Flagship | $10.00 | $50.00 |
| `claude-opus-4-8` | Flagship | $5.00 | $25.00 |
| `claude-opus-4-8-thinking` | Flagship | $5.00 | $25.00 |
| `claude-opus-4-7` | Flagship | $5.00 | $25.00 |
| `claude-opus-4-7-thinking` | Flagship | $5.00 | $25.00 |
| `claude-opus-4-6` | Flagship | $5.00 | $25.00 |
| `claude-opus-4-6-thinking` | Flagship | $5.00 | $25.00 |
| `claude-opus-4-5` | — | $5.00 | $25.00 |
| `claude-sonnet-5` | — | $3.00 | $15.00 |
| `claude-sonnet-4-6` | — | **$4.00** | **$12.00** |
| `claude-haiku-4-5` | Fast | $1.00 | $5.00 |

> ⚠️ `claude-sonnet-4-6` **tăng giá**: snapshot 2026-08-18 là $2/$10, nay $4/$12 — không còn rẻ hơn Anthropic gốc. `claude-sonnet-5` vẫn $3/$15.
> OpenClaude **không có `claude-opus-5`**. `fable-5` là Anthropic flagship cao nhất.

#### 🟢 OpenAI

| Model | Tags | Input | Output |
|-------|------|------:|-------:|
| `gpt-5.6-sol` | Code | $5.00 | $30.00 |
| `gpt-5.6-terra` | Code | $2.50 | $15.00 |
| `gpt-5.6` | Code | $5.00 | $30.00 |
| `gpt-5.6-luna` | — | $5.00 | $30.00 |
| `gpt-5.5-xhigh` | Code | $7.50 | $35.00 |
| `gpt-5.5-high` | Code | $5.00 | $30.00 |
| `gpt-5.5` | Code | $5.00 | $30.00 |
| `codex-auto-review` | Code | $5.00 | $30.00 |
| `gpt-5` | — | $1.25 | $10.00 |
| `gpt-5.4-mini` | Flagship | $2.50 | $15.00 |

#### 🔵 Xiaomi

| Model | Tags | Input | Output |
|-------|------|------:|-------:|
| `mimo-v2.5-tts` | — | $2.00 | $6.00 |
| `mimo-v2.5-pro` | Code, Fast | $1.00 | $3.00 |

#### ⚫ xAI / Other / Copilot

| Model | Provider | Tags | Input | Output |
|-------|----------|------|------:|-------:|
| `grok-4.5` | xai | — | $3.00 | $15.00 |
| `grok-4.6` | xai | — | $3.00 | $15.00 |
| `grok-imagine-image-quality` | xai | Image | $0.00 | $0.00 |
| `deepseek-v4.1-flash` | xai | — | $0.15 | $0.60 |
| `deepseek-v3.2` | xai | Fast | $0.30 | $0.50 |
| `deepseek-3.2` | copilot | — | $0.30 | $0.50 |
| `glm-5` | xai | — | $1.00 | $3.50 |
| `minimax-m2.1` | xai | Fast | $1.00 | $5.00 |

> `grok-imagine-image-quality` giá $0/$0 vì tính tiền theo request, không theo token — không đưa vào xếp hạng PAYG.

### Thay đổi so với snapshot 2026-08-18

- **Mở lại truy cập:** trước đây models + pricing đều login gate; nay `/api/models` và `/api/payment/plan-pricing` public, đọc được không cần tài khoản.
- **VIP plans mở rộng 2 → 5 gói:** thêm VIP-300 ($2,8M), VIP-500 ($4,4M), VIP-800 ($6M) — đều reset $300/$500/$800 mỗi ngày trong 30 ngày; chỉ VIP-100/200 nhận crypto.
- **Model mới:** `claude-opus-4-5`, `claude-opus-4-6/4-7/4-8-thinking`, `gpt-5.6`, `gpt-5.6-luna`, `grok-4.5`, `grok-4.6`, `deepseek-v4.1-flash`, `grok-imagine-image-quality`.
- **Giá đổi:** `claude-sonnet-4-6` $2/$10 → **$4/$12** (mất lợi thế rẻ); `claude-sonnet-5` xác nhận $3/$15.
- **Bị gỡ:** `mimo-v2.5` (bản non-pro) không còn trong catalog.
- Chưa kiểm chứng: đơn vị "quota credit" so với giá model USD, và tỉ giá VND thực tế khi thanh toán — bảng xếp hạng dùng giá niêm yết USD, xem caveat trong `compare.md`.

---

## Techopenclaw (techopenclaw.com)

> **Xác minh:** 2026-12-29 qua `techopenclaw.com/api/site` (154 model, trạng thái đo từ ~130k lượt gọi thật/7 ngày) và `api.techopenclaw.com/v1/catalog` (166 entry, giá niêm yết). **Đã bỏ gói subscription**: trang chủ ghi rõ "Không có gói tháng, số dư không hết hạn"; endpoint plans cũ (`user.top1data.com/v1/user/plans`, `/credit-packages`) trả 404.[18][19][39]
>
> **Đơn vị:** credit riêng; PAYG **100 VND/credit**, nạp tối thiểu **30.000 VND = 300 credits**, số dư không hết hạn. Có thưởng nạp +0,4% từ 1.000.000₫, +1% từ 3.000.000₫, +1,5% từ 10.000.000₫; nhận USDT (BSC) quy đổi 25.870₫/$1. Thanh toán PayOS/VN bank/USDT.[39]

### Model text — credit/1M tokens (83 model chat)

Giá chuyển từ VND trên `/api/site` sang credit (100 VND = 1 cr). Cột "Tỉ lệ OK" là % lượt gọi thành công trong 7 ngày gần nhất do website đo; `no_data` = chưa đủ mẫu, không phải outage. Hậu tố `-tier3`/`-standard` là biến thể upstream tier khác, giá riêng.[39]

| Model | Input | Cache Read | Cache Write | Output | Mode | Tỉ lệ OK |
| --- | --- | --- | --- | --- | --- | --- |
| `claude-fable-5-1-tier3` | 906.5 | 22.6625 | 1134.42 | 4532.5 | token_split | no_data |
| `claude-fable-5-tier3` | 2745.4 | 274.54 | 3444.7 | 13701.1 | token_split | 100% |
| `claude-haiku-5-5-standard` | 5.18 | 0.6915 | 6.475 | 25.9 | token_split | no_data |
| `claude-haiku-5-5-tier3` | 5.18 | 0.6915 | 6.475 | 25.9 | token_split | no_data |
| `claude-opus-4-6` | 5 | 1.25 | 6.25 | 15 | token_split | 87% |
| `claude-opus-4-7` | 8 | 2 | 10 | 25 | token_split | 96% |
| `claude-opus-4-8-tier3` | 113.96 | 11.396 | 142.45 | 569.8 | token_split | no_data |
| `claude-opus-5-5` | 35 | 8 | 66 | 264 | token_split | 100% |
| `claude-opus-5-5-standard` | 1098.16 | 54.908 | 1370.11 | 5490.8 | token_split | no_data |
| `claude-opus-5-5-tier3` | 157.99 | 31.598 | 549.08 | 789.95 | token_split | no_data |
| `claude-opus-5-6-tier3` | 21.9373 | 21.9373 | 21.9373 | 109.816 | token_split | no_data |
| `claude-opus-5-tier3` | 68.376 | 21.9373 | 85.47 | 341.88 | token_split | no_data |
| `claude-sonnet-5-5` | 20 | 5 | 62 | 250 | token_split | 99% |
| `claude-sonnet-5-5-tier3` | 131.831 | 6.6045 | 164.724 | 660.45 | token_split | no_data |
| `claude-sonnet-5-6` | 110 | 6 | 140 | 545 | token_split | 94% |
| `claude-sonnet-5-6-tier3` | 103.6 | 15.799 | 274.54 | 518 | token_split | no_data |
| `claude-sonnet-5-tier3` | 131.831 | 13.1831 | 164.724 | 660.45 | token_split | no_data |
| `deepseek-v4-flash-tier3` | 4.6102 | 0.0145 | 4.6102 | 13.7788 | token_split | no_data |
| `deepseek-v4-pro` | 4 | — | — | 10 | token_simple | 100% |
| `deepseek-v4-pro-tier3` | 43.771 | 1.5359 | 42.217 | 131.054 | token_split | no_data |
| `deepseek-v4.1-flash` | 4 | — | — | 10 | token_simple | 100% |
| `deepseek-v4.1-flash-1017` | 7.8 | 0.78 | 7.8 | 31.2 | token_split | 67% |
| `deepseek-v4.1-flash-1017-standard` | 2.849 | 2.849 | 4.1699 | 10.5413 | token_split | no_data |
| `deepseek-v4.1-flash-1017-tier3` | 1.3986 | 0.028 | 1.3986 | 5.5944 | token_split | no_data |
| `deepseek-v4.1-flash-1017-uncensored` | 20 | — | — | 100 | token_simple | 100% |
| `deepseek-v4.1-flash-1214` | 7.8 | 0.78 | 7.8 | 31.2 | token_split | 90% |
| `deepseek-v4.1-flash-1214-tier3` | 2.4139 | 0.0482 | 2.4139 | 9.6607 | token_split | 100% |
| `deepseek-v4.1-flash-1214-uncensored` | 20 | — | — | 100 | token_simple | 94% |
| `deepseek-v4.1-flash-1214-uncensored-tier3` | 56.462 | 15.3587 | 82.362 | 225.848 | token_split | 100% |
| `deepseek-v4.1-flash-standard` | 5.698 | 5.698 | 5.698 | 11.396 | token_split | 100% |
| `deepseek-v4.1-flash-tier3` | 2.7454 | 1.3157 | 2.7454 | 8.2362 | token_split | 100% |
| `gemini-3.5-flash-lite` | 11.5 | 1.2 | 14.4 | 94 | token_split | 100% |
| `gemini-3.5-flash-lite-tier3` | 9.7902 | 0.979 | 9.7902 | 81.585 | token_split | no_data |
| `gemini-3.8-flash` | 5 | — | — | 9 | token_simple | 97% |
| `gemini-3.8-flash-tier3` | 73.038 | 13.1572 | 91.427 | 365.19 | token_split | no_data |
| `gemini-4-argon` | 30 | — | — | 150 | token_simple | 100% |
| `gemini-4-argon-tier3` | 72.52 | 21.9373 | 105.413 | 362.6 | token_split | no_data |
| `gemini-4-carbon` | 35 | — | — | 175 | token_simple | 95% |
| `gemini-4-carbon-tier3` | 44.03 | 21.9373 | 109.816 | 153.587 | token_split | no_data |
| `gemini-4-helium-tier3` | 13.1572 | 1.3157 | 17.5343 | 52.836 | token_split | no_data |
| `gemini-4-hydrogen` | 18 | — | — | 30 | token_simple | 100% |
| `gemini-4-hydrogen-tier3` | 111.888 | 21.9373 | 111.888 | 551.67 | token_split | no_data |
| `gemini-4-neon` | 32 | — | — | 160 | token_simple | 56% |
| `gemini-4-neon-tier3` | 26.418 | 2.6418 | 32.893 | 87.801 | token_split | no_data |
| `gemini-flash-3.8-high` | 4 | — | — | 15 | token_simple | 89% |
| `gemma-4-26b-a4b-it-uncensored` | 40 | 12 | 40 | 40 | token_split | 24% |
| `glm-5.3-flash` | 5 | 1.25 | 6.25 | 15 | token_split | 90% |
| `glm-5.3-flash-tier3` | 5.439 | 1.0878 | 5.439 | 18.13 | token_split | no_data |
| `glm-5.3-flash-uncensored` | 50 | — | — | 260 | token_simple | 90% |
| `glm-5.3-tier3` | 10.9816 | 1.7534 | 13.7011 | 32.893 | token_split | 100% |
| `glm-5.4` | 5 | — | — | 15 | token_simple | 90% |
| `glm-5.4-tier3` | 20.202 | 3.7555 | 20.202 | 63.714 | token_split | no_data |
| `gpt-5.4` | 4 | 1 | 5 | 8 | token_split | 100% |
| `gpt-5.5` | 5 | 1.25 | 6.25 | 15 | token_split | 100% |
| `gpt-5.6-luna-tier3` | 1.5022 | 0.1502 | 1.8778 | 9.0132 | token_split | no_data |
| `gpt-5.6-sol` | 5 | — | — | 20 | token_simple | 100% |
| `gpt-5.6-sol-tier3` | 9.2722 | 0.9272 | 11.5773 | 46.361 | token_split | no_data |
| `gpt-5.6-terra` | 7 | 1.75 | 8.75 | 30 | token_split | 100% |
| `gpt-5.6-terra-tier3` | 4.403 | 0.4403 | 5.4908 | 21.9373 | token_split | no_data |
| `gpt-6-astra` | 30 | 7 | 60 | 120 | token_split | 100% |
| `gpt-6-astra-tier3` | 52.836 | 5.2836 | 219.373 | 264.18 | token_split | no_data |
| `gpt-6-luna` | 3 | — | — | 10 | token_simple | 100% |
| `gpt-6-luna-tier3` | 4.3512 | 0.4403 | 4.3512 | 20.1761 | token_split | no_data |
| `gpt-6-sol` | 10 | 2.5 | 12.5 | 20 | token_split | 100% |
| `gpt-6.1-sol` | 12 | 3 | 15 | 40 | token_split | 100% |
| `gpt-6.1-sol-tier3` | 5.9052 | 0.2953 | 5.9052 | 29.526 | token_split | no_data |
| `gpt-6.2-astra` | 30 | 7 | 60 | 120 | token_split | 100% |
| `gpt-6.2-sol` | 12 | 3 | 15 | 40 | token_split | 99% |
| `gpt-6.2-sol-standard` | 14.4781 | 0.9868 | 44.03 | 72.779 | token_split | no_data |
| `gpt-6.2-sol-tier3` | 11.396 | 0.9738 | 11.396 | 56.98 | token_split | no_data |
| `gpt-6.3-astra` | 30 | 7 | 60 | 120 | token_split | 100% |
| `gpt-6.3-astra-tier3` | 21.9373 | 5.4908 | 40.663 | 109.816 | token_split | no_data |
| `hy4-flash` | 5 | 0.25 | 6.25 | 20 | token_split | 100% |
| `hy4-flash-tier3` | 3.626 | 0.1554 | 3.626 | 14.5558 | token_split | 100% |
| `kimi-k3` | 7 | 1.75 | 8.75 | 15 | token_split | 20% |
| `kimi-k3.1-pro` | 15 | 3.75 | 18.75 | 30 | token_split | 93% |
| `kimi-k3.1-pro-uncensored` | 91 | 26 | 113.75 | 325 | token_split | 90% |
| `kimi-k3.1-pro-uncensored-tier3` | 97.902 | 36.519 | 134.939 | 489.51 | token_split | 100% |
| `kimi-k3.2-flash` | 30 | 15 | 37.5 | 150 | token_split | 99% |
| `kimi-k3.2-flash-tier3` | 21.9373 | 10.9816 | 21.9373 | 109.816 | token_split | no_data |
| `minimax-m3.1-flash` | 4 | 0.4 | 5 | 15 | token_split | 100% |
| `minimax-m3.1-flash-tier3` | 2.7195 | 0.272 | 2.7195 | 10.878 | token_split | no_data |
| `minimax-m4-tier3` | 20.72 | 1.295 | 20.72 | 80.29 | token_split | no_data |

`token_simple` tính **toàn bộ prompt, gồm cached tokens, theo Input**; dấu — không phải cache miễn phí. `token_split` tách fresh input/read/write. Nhiều model trước đây `token_simple` (Opus 4-6/4-7, GPT-5.x, Kimi, GLM…) nay đã có cache read/write riêng → chuyển `token_split`. Output `gpt-5.6-terra`, `gpt-6.1-sol`, `gpt-6.2-sol` tăng gấp đôi (15→30, 20→40, 20→40 cr).

### Model phi text (71 model: image 20, video 35, voice 12, embed 4)

Catalog còn `stt-avevoice` (per-second, không giá niêm yết công khai). Giá niêm yết trên site tính bằng VND/request hoặc VND/giây, không phải credit token:

- **Embedding** (credit/request): `gpt-embedding-3-small` 0,08; `gpt-embedding-3-larged` 0,10; `gemini-embedding` 0,20; `gemini-embedding-2` 0,30.
- **Image** (credit/request): `gpt-image-2` / `gpt-image-2.5-flare` 2; `gpt-image-2.6*` 33,33; `seedream-4.5/5.5` 20; `seedream-4.7` 33,33; `seedream-5-pro` 15; `nano-banana-3` 6,67; `nano-banana-2.1`/`kling-*-image`/`minimax-h3-image`/`ideogram-4.5`/`seedream-5.0-flash` 46,8; `midjourney` 111,67; `kling-o1-image` 6,67.
- **Voice** (credit/1.000 ký tự, quy đổi từ credit/ký tự ×1000): `tts-avevoice(-1.5-max)` 14,85; `tts-avevoice-fast(-1.5-mini)`, `tts-eleven-v3/v4/multilingual-v2` 9,9; `tts-eleven-v4-turbo`, `tts-eleven-flash-v2/v2.5`, `tts-eleven-turbo-v2/v2.5` 4,95.
- **Video** (credit/giây hoặc credit/clip theo độ phân giải): `seedance_2.0_fast` 14,56 cr/s (1080p 20); `seedance_2.5` 19,5 (1080p 10); `Veo-3.1` 11,44; `grok-imagine-video(-1.5)` 3,9 (480p 2,34); `minimax-h3*` 3,15–8,06; `wan-3.0` 11,44; `seedance_2.0_pro` 26 (1080p 37, 4K 123,33); `kling-*` 14,56–27,56; `ltx-2.5-*` 1,78–3,26; `flux-3.1-video` 6,3; `happywan*` 10–46,65 theo resolution. `happy-horse-1.1`, `minimax-h3-v0.1`, `veo-3.1-fast/relaxed` tính theo clip (không có đơn giá/giây công bố). Xem `/api/site` cho bảng duration×resolution đầy đủ.[39]

### Thay đổi so với 2026-12-25

- **Bỏ subscription hoàn toàn:** Trial/Pro/Ultra/Supreme không còn trong catalog bán; trang chủ xác nhận "Không có gói tháng". Mọi so sánh sub trước đây của Techopenclaw không còn áp dụng — chỉ còn PAYG 100 VND/credit. Endpoint `user.top1data.com/v1/user/plans` và `/credit-packages` trả 404.[39]
- **Thêm biến thể tier:** ~44 model mới dạng `*-tier3` / `*-standard` (upstream Tier 2/3 của từng hãng), đa số `no_data` (chưa có lượt gọi). Giá tier3 thường cao hơn nhiều (vd `claude-opus-5-5-tier3` 157,99/789,95 cr) nhưng có ngoại lệ rẻ hơn hẳn (`deepseek-v4.1-flash-1214-tier3` 2,41/9,66 cr; `gpt-6.1-sol-tier3` 5,9/29,5 cr).
- **Đổi mode tính phí:** `claude-opus-4-6/4-7`, `gpt-5.4/5.5/5.6-terra/6-sol/6.1-sol/6.2-sol`, `kimi-k3*`, `glm-5.3-flash`, `hy4-flash`, `minimax-m3.1-flash`, `deepseek-v4.1-flash-1017/1214`… chuyển từ `token_simple` sang `token_split` (có cache read/write riêng).
- **Giá đổi:** `gpt-5.6-terra` output 15→30; `gpt-6.1-sol`/`gpt-6.2-sol` output 20→40; `claude-sonnet-5-6` mới (110/545); `kimi-k3.2-flash`, `hy4-flash`, `minimax-m3.1-flash`, `gemini-3.5-flash-lite`, `deepseek-v4.1-flash-1017` mới ở kênh thường.
- **Gỡ khỏi storefront:** `claude-opus-4-8`, `claude-opus-5`, `claude-opus-5-6`, `claude-sonnet-4-6`, `claude-sonnet-5`, `claude-fable-5-1`, `claude-fable-5-2`, `claude-haiku-5-5`, `glm-5.2`, `glm-5.3`, `grok-4.7`, `qwen-3.8-max` không còn là model chat riêng trên site — một số chỉ còn bản `-tier3`/`-standard` (vd `claude-opus-4-8-tier3`, `claude-haiku-5-5-tier3/standard`). `claude-opus-4-6/4-7`, `claude-opus-5-5`, `claude-sonnet-5-5/5-6` vẫn bán kênh thường. Catalog `/v1/catalog` vẫn liệt kê 94 entry token-priced; site bán 83 model chat.
- Trạng thái mới là % thành công 7 ngày thật: `kimi-k3` 20%, `gemma-4-26b…uncensored` 24%, `gemini-4-neon` 56%, `deepseek-v4.1-flash-1017` 67%, `claude-opus-4-6` 87%, `deepseek-v4.1-flash-1214` 90%, `gemini-flash-3.8-high` 89% — các model này nên tránh hoặc chấp nhận fallback.

---

## Claudible (claudible.io)

> **Xác minh:** 2026-12-25 (`/api/model-hub`, `/docs/pricing`). Credit riêng, reset hàng ngày lúc nửa đêm; timezone chưa công bố. Giá model theo **endpoint**, không gộp các cổng có cùng ID.[16][17]

### Gói đăng ký

| Gói | VND/tháng | VND/tuần | Credit/ngày |
| --- | --- | --- | --- |
| Pro | 760.000 | 200.000 | 180 |
| Ultra | 1.680.000 | 400.000 | 400 |
| Super Ultra | 3.600.000 | 1.000.000 | 1000 |
| Custom | 7.200.000 | — | 2000 |

Giá subscription không đổi so với snapshot cũ. PAYG không hết hạn, giá/credit cao hơn gói tháng nhưng **chưa công bố VND/credit chính xác**; không tự quy đổi. Free MCP Answer Engine không được xác nhận trên pricing hiện tại.[16]

### Model hub — 53 cặp endpoint/model

Tất cả giá là credit/1M tokens. Cache — = chưa công bố, không phải $0. Trạng thái là nhãn health của cổng lúc rà soát, không phải kiểm thử API. Cổng `claude.claudible.io` (GPT 5.4/5.5/5.6 giá subscription) và `grok.claudible.io` không còn trong hub.[17]

#### `https://vip.claudible.io`

`/v1/messages`, `/v1/messages/count_tokens`, `/v1/models`. Cổng: **healthy**. Nguồn: model hub.[17]

| Model | Input | Cache Write | Cache Read | Output | Trạng thái công bố |
| --- | --- | --- | --- | --- | --- |
| `claude-haiku-4-5` | 3 | 3.75 | 0.3 | 15 | healthy |
| `claude-haiku-4-5-20251001` | 3 | 3.75 | 0.3 | 15 | healthy |
| `claude-haiku-5-5` | 3 | 3.75 | 0.3 | 15 | healthy |
| `claude-opus-4-6` | 20 | 25 | 2 | 50 | healthy |
| `claude-opus-4-7` | 20 | 25 | 2 | 50 | healthy |
| `claude-opus-4-8` | 20 | 25 | 2 | 50 | healthy |
| `claude-opus-5` | 20 | 25 | 2 | 50 | healthy |
| `claude-opus-5-5` | 20 | 25 | 2 | 50 | down |
| `claude-sonnet-4-6` | 10 | 12.5 | 1 | 40 | healthy |
| `claude-sonnet-5` | 10 | 12.5 | 1 | 40 | healthy |
| `claude-sonnet-5-5` | 10 | 12.5 | 1 | 40 | healthy |
| `deepseek-3.2` | 30 | 37.5 | 3 | 150 | down |
| `glm-5` | 30 | 37.5 | 3 | 150 | down |
| `gpt-5.6-luna` | 30 | 37.5 | 3 | 150 | down |
| `gpt-5.6-sol` | 30 | 37.5 | 3 | 150 | down |
| `gpt-5.6-terra` | 30 | 37.5 | 3 | 150 | down |
| `grok-4.7` | 30 | 37.5 | 3 | 150 | down |
| `kimi-k3` | 30 | 37.5 | 3 | 150 | down |
| `minimax-m2.1` | 30 | 37.5 | 3 | 150 | down |
| `minimax-m2.5` | 30 | 37.5 | 3 | 150 | down |
| `qwen3-coder-next` | 30 | 37.5 | 3 | 150 | down |

#### `https://codex.claudible.io`

`/v1/responses` (context 272K). Cổng: **down**. Nguồn: model hub.[17]

| Model | Input | Cache Write | Cache Read | Output | Trạng thái công bố |
| --- | --- | --- | --- | --- | --- |
| `gpt-5.6-luna` | 5 | — | — | 20 | down |
| `gpt-5.6-sol` | 30 | — | — | 100 | down |
| `gpt-5.6-terra` | 15 | — | — | 40 | down |
| `gpt-6-astra` | 100 | — | — | 400 | down |
| `gpt-6-luna` | 3 | — | — | 15 | down |
| `gpt-6-sol` | 20 | — | — | 70 | down |

#### `https://cn.claudible.io`

`/v1/chat/completions`, `/chat/completions`. Cổng: **healthy**. Nguồn: model hub.[17]

| Model | Input | Cache Write | Cache Read | Output | Trạng thái công bố |
| --- | --- | --- | --- | --- | --- |
| `deepseek-flash` | 8 | — | — | 16 | healthy |
| `deepseek-v4-flash` | 8 | — | — | 16 | healthy |
| `deepseek-v4-flash-vision-exp` | 8 | — | — | 16 | healthy |
| `deepseek-v4-pro` | 80 | — | — | 160 | healthy |
| `glm-5.1` | 320 | — | — | 640 | healthy |
| `glm-5.2` | 320 | — | — | 640 | healthy |
| `glm-5.3` | 320 | — | — | 640 | healthy |
| `glm-5.3-flash` | 34 | — | — | 73 | healthy |
| `hy3` | 8 | — | — | 33 | healthy |
| `hy4-preview` | 48 | — | — | 143 | healthy |
| `kimi-k2.6` | 240 | — | — | 480 | healthy |
| `kimi-k2.7-code` | 240 | — | — | 480 | healthy |
| `kimi-k3` | 758 | — | — | 1800 | healthy |
| `longcat-2.0` | 17 | — | — | 69 | healthy |
| `mimo-v2.5` | 8 | — | — | 16 | healthy |
| `mimo-v2.5-pro` | 80 | — | — | 160 | healthy |
| `minimax-m2.5` | 17 | — | — | 69 | healthy |
| `minimax-m3` | 17 | — | — | 69 | healthy |
| `qwen3.6-plus` | 84 | — | — | 168 | healthy |
| `qwen3.7-max` | 115 | — | — | 345 | healthy |
| `qwen3.7-plus` | 18 | — | — | 74 | healthy |
| `qwen3.8-flash` | 7 | — | — | 22 | healthy |
| `qwen3.8-max` | 92 | — | — | 276 | healthy |

#### `https://cc.claudible.io`

`/v1/messages`, `/messages`. Cổng: **healthy**. Nguồn: model hub.[17]

| Model | Input | Cache Write | Cache Read | Output | Trạng thái công bố |
| --- | --- | --- | --- | --- | --- |
| `claude-haiku-5-5` | 2 | — | — | 7 | healthy |
| `claude-opus-5-5` | 50 | — | — | 250 | healthy |
| `claude-sonnet-5-5` | 25 | — | — | 125 | healthy |

VIP Opus/Sonnet/Haiku 5-5 là experimental preview; `claude-opus-5-5` VIP hiện `down`, mọi model GPT/Grok/Kimi trên VIP giá 30/150 đều `down`. CN quảng bá prompt caching nhưng không ghi cache rate. Cổng `minimax.claudible.io` cũ không còn trong hub; không giữ giá/request cũ như giá hiện hành.[17]

### Thay đổi so với 2026-10-26

Giá subscription không đổi. VIP Claude không đổi (Opus 20/50, Sonnet 10/40, Haiku 3/15). VIP có thêm `claude-haiku-5-5` và nhóm model giá 30/150 (GPT 5.6 Sol/Terra/Luna, Kimi K3, Grok 4.7…) nhưng toàn bộ đang `down`. Cổng `cc` đổi sang dòng 5-5: Opus **50/250**, Sonnet **25/125**, Haiku **2/7** (cũ: Opus 4-8/5 125/625, Sonnet 5 50/250, Fable 5 250/1250 đã bị bỏ). Cổng `codex` vẫn **down** (giá không đổi). Cổng `claude` (GPT subscription) và `grok` đã gỡ.[17]

---

## Experiential Labs (experientiallabs.ai)

> **Xác minh:** 2026-12-25 (`api.experientiallabs.ai/api/models`, `/pricing`, `/docs/billing`). Gateway: `https://api.experientiallabs.ai/v1`; hỗ trợ Chat Completions và Responses, bao gồm streaming. BYOK được provider gốc tính phí, không trừ ví platform.[6]
>
> **Đơn vị:** 1 credit = $0.01; giá bên dưới là USD/1M tokens, không phải credit của Techopenclaw hoặc Claudible.[5]

### Gói tháng và top-up

| Gói | Giá/tháng | Credit/tháng | Giá trị usage từ credit | Core models (không tính phí token trong giới hạn) |
|-----|----------:|-------------:|-----------------------:|------|
| **Free** | $0 (hold $1 xác minh thẻ) | 0 | — | GPT-6 Luna, DeepSeek Flash Latest 1214, Clef; 1M tokens/ngày dùng chung, 10 RPM / 250K TPM mỗi model |
| **Pro** | $20 | 1,000 | **$10** | + GPT-6.1 Terra |
| **Max** | $200 | 10,000 | **$100** | + GPT-6.1 Terra |
| **Ultra** | $2,000 | 100,000 | **$1,000** | + GPT-6.1 Terra |

1 credit = $0.01. **Thay đổi lớn so với 2026-10-26:** credit gói giảm một nửa (Pro 2,000 → 1,000 credit; Max 20,000 → 10,000; Ultra 200,000 → 100,000). Docs billing ghi rõ Pro $20 chỉ cấp 1,000 credit = $10 usage; phần còn lại là daily core allowance (reset hàng ngày, không cộng dồn). Vì vậy với model tính phí (Opus, Sol, Astra) chi phí thực tế của gói tháng ≈ **2× list** trừ discount. Top-up không cần subscription; credit top-up không hết hạn; đơn đầu tiên được match 100% tới 2,500 credit ($25), một lần, bonus hết hạn sau 90 ngày. Rollover subscription: monthly tối đa 2× allotment mới.[4][5][15]

Free đã chốt: $0/tháng, cần xác minh thẻ $1 (hold, tự nhả). Hai bản trang pricing trước đây ($5/500 credit; "không có general credits") không còn; hiện chỉ có core models + 1M token/ngày. Trang `credits?plan=pro` vẫn yêu cầu đăng nhập; không thực hiện đăng ký hay thanh toán.[4][5][15]

### GPT Sol — giá theo serving route

| Model / Route | Input | Cache Read | Cache Write | Output | Context | Max output |
|---------------|------:|-----------:|------------:|-------:|--------:|-----------:|
| `gpt-6.2-sol` / OpenAI, ≤272K input | $2.00 | $0.10 | $2.50 (5m) | $10.00 | 1.05M | 128K |
| `gpt-6.2-sol` / OpenAI, >272K input | $4.00 | $0.20 | $5.00 (5m) | $15.00 | 1.05M | 128K |
| `gpt-6.1-sol` / OpenAI | $2.00 | $0.10 | $2.50 (5m) | $10.00 | 1.05M | 128K |
| `gpt-6-sol` / OpenAI, ≤272K input | $2.00 | $0.20 | $2.50 (5m) | $10.00 | 1.05M | 128K |
| `gpt-6-sol` / OpenAI, >272K input | $4.00 | $0.40 | $5.00 (5m) | $15.00 | 1.05M | 128K |
| `gpt-5.6-sol` / OpenAI, ≤272K input | $4.00 | $0.40 | $5.00 (5m) | $20.00 | 1.05M | 128K |
| `gpt-5.6-sol` / OpenAI, >272K input | $8.00 | $0.80 | $10.00 (5m) | $30.00 | 1.05M | 128K |
| `gpt-5.6-sol` / OpenAI Flex, giá cơ sở | $2.00 | $0.20 | — | $10.00 | 1.05M | 128K |
| `gpt-5.6-sol` / Experiential Cloud, giá cơ sở | $4.00 | $0.40 | $5.00 | $20.00 | 1.05M | 128K |
| `gpt-5.6-sol` / Azure fallback | $5.00 | $0.50 | — | $30.00 | 1.05M | 128K |

Nguồn từng model và API public xác nhận các route, ngưỡng long-context và cache. `gpt-6.2-sol`, `gpt-6.1-sol`, `gpt-6-sol`, `gpt-5.6-sol` là **bốn ID khác nhau**, không được coi là cùng model. `gpt-6.2-sol` và `gpt-6.1-sol` yêu cầu đã mua (top-up/plan), chỉ xác minh thẻ không đủ.[11][12][13]

- `gpt-6.1-sol` và route OpenAI của `gpt-6-sol` không công bố plan discount trong API snapshot.[11][12]
- Riêng route **Experiential Cloud** của `gpt-5.6-sol` ghi Pro **6,25%**, Max **12,5%**, Ultra **25%** off (cũ 5/10/20). Route OpenAI không ghi plan discount; Flex là lựa chọn `service_tier: "flex"`, không phải giá mặc định hay cam kết cùng latency.[13]
- Discount áp dụng tới mức usage trong allotment tháng, sau đó list price; nếu có promotion thì dùng discount lớn hơn, không cộng dồn. Fallback có thể đổi route và giá thực tế.[5][8]

### Opus, Astra, Fable — list price (host-managed, route rẻ nhất)

| Model | Route | Input | Cache Read | Output | Plan discount (Pro/Max/Ultra) | Ghi chú |
|-------|-------|------:|-----------:|-------:|------------------------------|---------|
| `claude-opus-5.6` | Anthropic | $4.00 | $0.20 | $20.00 | — | không cần mua trước |
| `claude-opus-5.5` | Anthropic / Cloud | $4.00 | $0.20 | $20.00 | 4% / 8% / 16% (Cloud) | |
| `claude-opus-5` | Anthropic / Cloud | $5.00 | $0.50 | $25.00 | 4% / 8% / 16% (Cloud) | |
| `claude-opus-4.8` / `4.7` / `4.6` | Anthropic / Cloud | $5.00 | $0.50 (Cloud 4.7/4.8: —) | $25.00 | — | |
| `claude-fable-5.2` | Anthropic | $8.00 | $0.20 | $40.00 | — | |
| `claude-fable-5.1` / `5` | Anthropic / Cloud | $10.00 | $0.25 / $1.00 | $50.00 | 4% / 8% / 16% (Cloud) | |
| `gpt-6.3-astra` / `gpt-6.2-astra` | OpenAI | $8.00 | $0.40 | $40.00 | — | >272K: $16/$60 |
| `gpt-6-astra` | OpenAI / Cloud | $10.00 | $1.00 | $50.00 | 6,25% / 12,5% / 25% (Cloud) | >272K: $20/$75 |

Nguồn: `api.experientiallabs.ai/api/models` (983 model, route `host_managed`, `routable`, `active`).[24][33]

### Model khác — list price, không áp mặc định giá promotional

| Model | Input | Cache Read | Output | Context |
|-------|------:|-----------:|-------:|--------:|
| `claude-opus-5.5` | $4.00 | $0.20 | $20.00 | 1M |
| `claude-sonnet-5.5` | $2.00 | $0.10 | $10.00 | 1M |
| `claude-haiku-5.5` | $0.10 | $0.01 | $0.50 | 1M |
| `gemini-4-argon` | $2.00 | $0.10 | $10.00 | 1.05M |
| `gemini-3.8-flash` | $0.75 | $0.075 | $3.75 | 1.05M |
| `gpt-6-luna` | $0.10 | $0.01 | $0.50 | 1.05M |
| `deepseek-v4.1-flash` / Experiential Cloud | $0.30 | $0.006 | $1.20 | 1.05M |

Nguồn API cho Opus, Haiku và Gemini Argon.[24][25][26]

Gemini Flash, Luna và DeepSeek được đối chiếu riêng qua API model.[27][28][29]

`claude-haiku-5.5` >100K input tăng list price lên $0.50 input / $2.50 output; bảng cơ sở chỉ áp dụng tới 100K input.[25]

Bảng trên là giá cơ sở theo public model API ngày rà soát; không phải toàn bộ catalog. `claude-sonnet-5.5` Max/Ultra giảm 20% ($1.60/$8), Pro không giảm. Catalog landing hiển thị giá $1.60/$8 và Haiku $0/$0 mà không đủ điều kiện gói trong bảng; không áp chúng cho mọi tài khoản.[3][14]

Public pricing hiện ghi **core models không tính phí token trong giới hạn plan**: GPT-6 Luna, DeepSeek Flash Latest 1214, Clef (mọi gói, kể cả Free với 1M token/ngày dùng chung) và GPT-6.1 Terra (Pro/Max/Ultra). Bảng discount "model khác" theo gói: Haiku 5.5 Pro 4% / Max 75% / Ultra $0; Sonnet 5.5 Pro 4% / Max 20% / Ultra 20%; Sonnet 5, Opus 5.5, Fable 5/5.1 Pro 4% / Max 8% / Ultra 16%; Kimi K3 10/20/40%; GLM 5.3 7,5/15/30%. Discount chia sẻ daily core credits (reset hàng ngày, không cộng dồn).[3][10][15]

> Không suy ra tokens/ngày vô hạn từ giá $0. Cần biết daily/hourly cap, RPM/TPM và overflow sang paid credits. Cache Write, long-context, phí tool/search và reasoning tokens có thể làm chi phí thực tế cao hơn công thức 80/20.[5]

---

## Selora (selora.lol)

> **Xác minh:** 2026-12-25 qua trang public `/pricing` và `/` (model zoo); không đổi so với 2026-12-04. Gateway OpenAI-compatible `https://api.selora.lol/v1`, 1 key cho mọi model. Membership tháng + **rolling spend window kép**: cap 4 giờ và cap tuần; hết window thì pause tới khi reset, không phải quota token hàng ngày. Trial Nova 14 ngày, xác minh Telegram, không cần thẻ. Không có giá cache riêng; không có PAYG top-up trong trang public.[30][31]
>
> **Lưu ý nhất quán:** `claude-opus-5-5` được niêm yết **$5 in / $10 out** ở model zoo nhưng **$2 in / $10 out** ở khối flagship và Plan Matrix; `gpt-6-astra` là $5/$25 ở model zoo nhưng $2/$10 trong Plan Matrix. Cần dùng $2/$10 làm giá chuẩn (flagship + matrix) hay $5/$25 (model zoo) là chưa rõ; bảng dưới ghi cả hai. Trạng thái "Healthy" là nhãn website, không phải kiểm thử API.

### Gói membership

|| Gói | Phí/tháng | Cap 4h | Cap tuần | RPM | Stream song song | API keys |
|| --- | ---: | ---: | ---: | ---: | ---: | ---: |
|| Nova (trial 14 ngày) | Free | $10 | $60 | 30 | 2 | 3 |
|| Lunar | $10 | $60 | $420 | 360 | 18 | 5 |
|| Orbit | $20 | $120 | $840 | 900 | 36 | 10 |
|| Nebula | $50 | $300 | $2,100 | 2,400 | 72 | 25 |
|| Cosmos | $100 | $600 | $4,200 | 6,000 | 144 | 60 |
|| Supernova | $200 | $1,200 | $8,400 | 12,000 | 288 | 150 |

Cap là **USD chi tiêu** trong rolling window (tối đa 6 lần reset 4h/ngày, 42 lần reset tuần), không phải token; plan credit dùng trong 30 ngày. Mức chi này không trừ thêm phí nạp crypto. Không có tier nào "unlimited tokens"; giới hạn thực tế = min(cap window, RPM, stream).

### Model pricing (USD / 1M tokens, 15 model)

|| Model | Input | Output | Ghi chú |
|| --- | ---: | ---: | --- |
|| `claude-fable-5-1` | $10.00 | $50.00 | |
|| `claude-fable-5` | $10.00 | $50.00 | |
|| `claude-opus-5` | $5.00 | $25.00 | |
|| `claude-opus-4-8` | $5.00 | $25.00 | |
|| `claude-opus-4-7` | $5.00 | $25.00 | |
|| `claude-opus-4-6` | $5.00 | $25.00 | |
|| `claude-sonnet-5` | $2.00 | $10.00 | |
|| `claude-haiku-4-5` | $1.00 | $5.00 | |
|| `claude-opus-5-5` | **$5.00 / $2.00** | $10.00 | model zoo $5 in; flagship + Plan Matrix $2 in |
|| `kimi-k3` | $3.00 | $15.00 | Plan Matrix ghi $3/$15, khớp |
|| `gpt-5-6-sol` | $4.00 | $20.00 | |
|| `gpt-5-6-luna` | $0.20 | $1.20 | |
|| `gpt-6-astra` | **$5.00 / $2.00** | $25.00 / $10.00 | model zoo $5/$25; Plan Matrix $2/$10 |
|| `glm-5.3` | $1.50 | $3.00 | Plan Matrix ghi $1.50/$3.00, khớp |
|| `glm-5.3-flash` | $0.30 | $0.60 | Plan Matrix $0.30/$0.60, khớp |

Khối flagship quảng bá `claude-opus-5-5` với "1M+ context", ledger hash cho mỗi request, failover 0ms. Các thông số tok/s và TTFT là nhãn marketing trên trang, không đo độc lập.

---

## InfinityRouter (infinityrouter.dev)

> **Xác minh:** 2026-12-25 qua `/pricing` và `/payg-pricing` (render bằng trình duyệt). PAYG áp dụng khi **Always FullSpeed** bật và vượt quota 12h/7-day; usage trong quota vẫn included. Wallet phải > $5. Giá USD/1M tokens, không credit trung gian. Hết quota: dịch vụ tiếp tục ở tốc độ giảm thay vì dừng. Quota 12h/7-day của từng gói **không công bố con số** trên trang public.[32][34]

### Gói subscription

| Gói | Giá/tháng | Model | Ghi chú |
| --- | ---: | ---: | --- |
| Free | $0 | 4 | `claude-sonnet-5-5`, `claude-haiku-5-5`, `deepseek-v4.1-flash-1017/-1214`; cần wallet ≥ $5 |
| Entry | $15 | 4 | cùng model Free, quota lớn hơn |
| Basic | $39 | 11 | thêm `claude-opus-5-5`, `gpt-6.1-sol`, `gpt-6.2-sol`, `gpt-6.1-terra`, `kimi-k3`, `qwen3.8-max`, `gemini-3.8-flash` |
| Pro | $69 | 16 | thêm `gemini-4-argon/carbon/neon/hydrogen`, `kimi-k3.1-pro`; ưu tiên request |
| Max | $129 | 20 | thêm `gpt-6.2-astra`, `gpt-6.3-astra`, `claude-fable-5-1`, `deepseek-v4.1-flash-abliterated`; ưu tiên cao nhất |
| Pro trial 24h | $5 một lần | 16 | catalog + quota của Pro |

Vì quota không công bố nên **không quy ra $/1M token cho subscription** được; không đưa vào bảng xếp hạng sub.

### Model pricing PAYG (USD / 1M tokens, tier context thấp nhất)

| Model | Discount | Input | Output | Cache Read | Cache Write | Tier cao |
|-------|----------|------:|-------:|-----------:|------------:|----------|
| `claude-fable-5-1` | 92,2% off | $0.784 | $3.92 | $0.0196 | $0.98 (1h $1.568) | — |
| `claude-opus-5-5` | 92,2% off | $0.3136 | $1.568 | $0.01568 | $0.392 (1h $0.6272) | — |
| `claude-sonnet-5-5` | 90% off | $0.20 | $1.00 | $0.01 | $0.25 (1h $0.40) | — |
| `claude-haiku-5-5` ≤100K | 70% off | $0.029985 | $0.149925 | $0.002999 | $0.037481 (1h $0.05997) | >100K: $0.149925 / $0.749625 |
| `gpt-6.1-sol` ≤272K | 97% off | $0.05997 | $0.29985 | $0.002999 | $0.074963 (12h $0.149925) | >272K: $0.11994 / $0.449775 |
| `gpt-6.2-sol` ≤272K | 97% off | $0.05997 | $0.29985 | $0.002999 | $0.074963 (12h $0.149925) | >272K: $0.11994 / $0.449775 |
| `gpt-6.1-terra` ≤272K | 98,5% off | $0.014993 | $0.074963 | $0.00075 | $0.018741 (12h $0.037481) | >272K: $0.029985 / $0.112444 |
| `gpt-6.2-astra` ≤272K | 97% off | $0.23988 | $1.1994 | $0.011994 | $0.29985 (12h $0.5997) | >272K: $0.47976 / $1.7991 |
| `gpt-6.3-astra` ≤272K | 97% off | $0.23988 | $1.1994 | $0.011994 | $0.29985 (12h $0.5997) | >272K: $0.47976 / $1.7991 |
| `kimi-k3` | 97% off | $0.089955 | $0.449775 | $0.008996 | $0.089955 (1h $0.17991) | — |
| `kimi-k3.1-pro` | 97% off | $0.05997 | $0.29985 | $0.005997 | $0.05997 (1h $0.11994) | — |
| `qwen3.8-max` | 97% off | $0.05997 | $0.17991 | $0.007496 | $0.074963 | — |
| `deepseek-v4.1-flash-1214` | 98,2% off | $0.002699 | $0.010795 | $0.000054 | — | — |
| `deepseek-v4.1-flash-abliterated` ≤200K | 97% off | $0.008996 | $0.044978 | $0.0009 | — | >200K: $0.17991 / $0.674663 |
| `gemini-3.8-flash` | 0% off | $0.75 | $3.75 | $0.075 | — | — |
| `gemini-4-argon` | 0% off | $4.00 | $20.00 | $0.20 | — | — |
| `gemini-4-carbon` | 83,5% off | $0.65967 | $3.2984 | $0.032984 | — | — |
| `gemini-4-hydrogen` | 0% off | $1.50 | $7.50 | $0.075 | — | — |
| `gemini-4-neon` | 0% off | $3.00 | $15.00 | $0.15 | — | — |

Discount là % off so với giá upstream gốc theo trang, không xác minh độc lập. Bảng hiện chỉ có 19 model; `glm-5.3`, `glm-5.3-flashx`, `deepseek-v4-pro`, `deepseek-v4.1-flash`, `hy4-preview`, `mimo-v2.6-*`, `qwen3.7-max`, `gpt-6-astra`, `minimax-m3` không còn trong bảng này.[32]

### Thay đổi so với 2026-12-04

**Giảm:** `gpt-6.1-sol` $0.12/$0.60 → **$0.06/$0.30**; `claude-opus-5-5` $0.48/$2.40 → **$0.31/$1.57**. **Tăng:** `claude-sonnet-5-5` $0.108/$0.54 → **$0.20/$1.00**; `claude-fable-5-1` $0.60/$3.00 → **$0.78/$3.92**; `gpt-6.2-astra` $0.13/$0.66 → **$0.24/$1.20**; `gpt-6.2-sol` $0.033/$0.165 → **$0.06/$0.30**; `gemini-4-argon` $0.48/$2.40 → **$4/$20** (0% off).[32]

---

## TrollLLM (trollllm.xyz)

> **Xác minh:** 2026-12-25 qua `/models` (render bằng trình duyệt, tab Credits/PAYG) và `/api/public/billing-multipliers`. `/dashboard/models` yêu cầu đăng nhập nên **không** dùng; không có phiên đăng nhập. Gateway: `https://chat.trollllm.xyz/v1` (OpenAI-compatible) và `/v1/messages` (Anthropic). 30 model.[35][36]
>
> **Đơn vị:** USD/1M tokens đã nhân hệ số billing, trừ credit $1 = **650₫** theo trang chủ (user xác nhận dùng 650₫). **Mâu thuẫn nguồn:** `/pricing` ghi 1.000₫ = $1 và mốc thưởng $100/$500/$1000; trang chủ ghi 650₫ = $1 và mốc $200/$1500/$3000; FAQ ghi 1000₫. Chưa xác minh được giá thanh toán thực tế; bảng so sánh dùng 650₫.[37][38]

### Gói PAYG

PAYG: nạp theo credit, hiệu lực 30 ngày, 240 RPM, hỗ trợ prompt caching; thưởng tới +20% theo mốc nạp (mốc khác nhau giữa trang chủ và `/pricing`). Gói Plan (credit hàng ngày reset 23:00) không có giá trong snapshot này: `/pricing` chỉ hiển thị PAYG, `/api/public/tiers` trả `[]`.[37][38]

### Hệ số billing Credits (PAYG)

| Nhóm | Có cache | Cache miss |
| --- | ---: | ---: |
| Claude | ×1,03 | ×1,10 |
| GPT / Codex | ×1,15 | ×1,20 |
| DeepSeek | ×1,10 | ×1,15 |

Giá đã nhân hệ số; hệ số có thể đổi bất kỳ lúc nào. Cột "Không cache" là giá request không có cache read/write (hệ số cache miss), dùng cho xếp hạng 80/20 không cache.[36]

### Model — USD/1M tokens, Credits (PAYG)

| Model | Context | Input | Cache Read | Cache Write | Output | Không cache (in / out) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `claude-fable-5-2` | 1M | $8.24 | $0.206 | $10.3 | $41.2 | $8.8 / $44 |
| `claude-fable-5-1` | 1M | $10.3 | $0.258 | $12.875 | $51.5 | $11 / $55 |
| `claude-fable-5` | 1M | $10.3 | $1.03 | $12.875 | $51.5 | $11 / $55 |
| `claude-opus-5-5` | 1M | $4.12 | $0.206 | $5.15 | $20.6 | $4.4 / $22 |
| `claude-opus-5` | 1M | $5.15 | $0.515 | $6.438 | $25.75 | $5.5 / $27.5 |
| `claude-opus-4-8` | 1M | $5.15 | $0.515 | $6.438 | $25.75 | $5.5 / $27.5 |
| `claude-opus-4-7` | 1M | $5.15 | $0.515 | $6.438 | $25.75 | $5.5 / $27.5 |
| `claude-opus-4-6` | 1M | $5.15 | $0.515 | $6.438 | $25.75 | $5.5 / $27.5 |
| `claude-opus-4-5` | 200K | $5.15 | $0.515 | $6.438 | $25.75 | $5.5 / $27.5 |
| `claude-sonnet-5-5` | 1M | $2.06 | $0.103 | $2.575 | $10.3 | $2.2 / $11 |
| `claude-sonnet-5` | 1M | $2.06 | $0.206 | $2.575 | $10.3 | $2.2 / $11 |
| `claude-sonnet-4-6` | 1M | $3.09 | $0.309 | $3.863 | $15.45 | $3.3 / $16.5 |
| `claude-sonnet-4-5` | 1M | $3.09 | $0.309 | $3.863 | $15.45 | $3.3 / $16.5 |
| `claude-haiku-5-5` | 1M | $0.103 | $0.01 | $0.134 | $0.515 | $0.11 / $0.55 |
| `claude-haiku-4-5` | 200K | $1.03 | $0.103 | $1.288 | $5.15 | $1.1 / $5.5 |
| `gpt-6-astra` | 272K | $11.5 | $1.15 | $14.375 | $57.5 | $12 / $60 |
| `gpt-6-2-astra` | 272K | $9.2 | $0.46 | $11.5 | $46 | $9.6 / $48 |
| `gpt-6-2-sol` | 272K | $2.3 | $0.115 | $2.875 | $11.5 | $2.4 / $12 |
| `gpt-6-sol` | 272K | $2.3 | $0.23 | $2.875 | $11.5 | $2.4 / $12 |
| `gpt-6.1-sol` | 272K | $2.3 | $0.115 | $5.75 | $11.5 | $2.4 / $12 |
| `gpt-6.1-terra` | 272K | $1.15 | $0.057 | $2.875 | $5.75 | $1.2 / $6 |
| `gpt-6-luna` | 272K | $0.345 | $0.086 | $0.259 | $1.15 | $0.36 / $1.2 |
| `gpt-5.6-sol` | 272K | $4.6 | $0.46 | $5.75 | $23 | $4.8 / $24 |
| `gpt-5.6-terra` | 272K | $2.3 | $0.23 | $2.875 | $13.8 | $2.4 / $14.4 |
| `gpt-5.6-luna` | 272K | $0.345 | $0.034 | $0.431 | $2.07 | $0.36 / $2.16 |
| `gpt-5-4` | 272K | $2.875 | $0.287 | — | $17.25 | $3 / $18 |
| `gpt-oss-120b` | 131K | $0.402 | $0.402 | — | $0.862 | $0.42 / $0.9 |
| `deepseek-v4-pro` | 1M | $0.454 | $0.318 | — | $6.6 | $0.474 / $6.9 |
| `deepseek-v4-flash` | 1M | $0.202 | $0.024 | — | $0.55 | $0.211 / $0.575 |
| `deepseek-v4-1-flash` | 1.3M | $0.231 | $0.042 | — | $0.88 | $0.241 / $0.92 |

`claude-fable-5*` không dùng được với credit Plan (PAYG only). Trang chủ trước đó liệt kê `claude-fable-*` với nhãn "Không dùng plan credits". Giá Plan (hệ số cao hơn ~1,4×) có trên `/models` nhưng không dùng cho so sánh PAYG.[35]

**Lưu ý đối chiếu:** trang `/models/claude|gpt|deepseek` ghi giá *catalog* thấp hơn (Opus 5.5 $4/$20, Sonnet 5.5 $2/$10, GPT-6.2 Sol $2/$10) — đó là giá gốc **trước** hệ số. Giá phải trả bằng Credits là bảng trên (Opus 5.5 $4,12/$20,6 có cache; $4,4/$22 không cache). `/usage` còn ghi bảng giá cũ (Claude Opus 5 $15/$75, GPT-4o) tháng 6/2026 — không dùng.[35]

---

## MartLLM (martllm.com, cyxoio.com)

> **Xác minh:** 2026-12-30 qua `api.martllm.com/v1/models/<id>` (public, không cần key) và `api.martllm.com/api/v1/public/models` (1.552 model). cyxoio.com là landing page quảng cáo MartLLM cho DeepSeek V4.1 Flash 1214, không phải provider riêng.
>
> **Đơn vị:** USD/1M tokens, PAYG marketplace. Giá `input_usd`/`output_usd` là **cheapest offer now** (`offers_now`) hoặc **trung bình 7 ngày người mua trả** (`paid_7d`); range `paid_range_*` cho thấy phân tán lớn. Nạp thẻ +5,5% + $0,50; PayPal tương tự. Credit không hết hạn. Có thể cap giá mỗi call bằng `provider.max_price`.[41][42]
>
> Nguồn: [api.martllm.com/v1/models](https://api.martllm.com/v1/models) · [martllm.com/models/family/deepseek](https://martllm.com/models/family/deepseek) · [cyxoio.com](https://cyxoio.com)

### DeepSeek V4.1 Flash — các biến thể (USD/1M tokens)

Giá lấy từ `api.martllm.com/v1/models/deepseek/<id>` ngày 2026-12-30. `paid_7d` = trung bình thực trả 7 ngày; `offers_now` = offer rẻ nhất hiện tại.

| Model ID | Input | Output | Cache Read | Basis | Ghi chú |
|----------|------:|-------:|-----------:|-------|---------|
| `deepseek/deepseek-v4.1-flash-1017` | $0.0040 | $0.0161 | $0.000047 | offers_now | rẻ nhất; paid_7d avg $0.0175/$0.0635 |
| `deepseek/deepseek-v4.1-flash` | $0.0047 | $0.0169 | $0.000095 | offers_now | generic alias; paid_7d $0.0133/$0.0513 |
| `deepseek/deepseek-v4.1-flash-1214` | $0.0195 | $0.0780 | $0.00039 | offers_now | bản cyxoio quảng cáo; paid_7d $0.0258/$0.1033 |
| `deepseek/deepseek-v4-flash` | $0.0168 | $0.0349 | $0.003359 | offers_now | V4 Flash thường; paid_7d $0.0209/$0.0435 |
| `deepseek/deepseek-v4-pro` | $0.1104 | $0.2209 | $0.003682 | offers_now | paid_7d $0.2174/$0.4348 |
| `deepseek/deepseek-v4.1-flash-1214-fast` | $0.3078 | $1.2310 | $0.006155 | paid_7d | fast tier; range in $0.014–$0.563 |
| `deepseek/deepseek-v4.1-flash-1017-fast` | $0.3528 | $1.4110 | $0.008231 | paid_7d | fast tier |
| `deepseek/deepseek-v4.1-flash-fast` | $0.5625 | $2.2500 | $0.013125 | offers_now | không có paid data |
| `deepseek/deepseek-v4.1-flash-1214-ultrafast` | $0.3534 | $1.4134 | $0.007067 | paid_7d | ultrafast; range out $0.938–$2.895 |
| `deepseek/deepseek-v4.1-flash-1017-ultrafast` | $0.9824 | $3.9295 | $0.019648 | paid_7d | ultrafast; đắt gấp ~50× standard |

> **Lưu ý:** MartLLM là open market — cùng model có nhiều seller, giá dao động theo offer. `offers_now` là snapshot một thời điểm; `paid_7d` ổn định hơn nhưng vẫn là trung bình, không phải cam kết. Không có subscription; mọi model đều PAYG.

---

## OpenGateway (opengateway.ai)

> **Xác minh:** 2026-12-30 qua `apis.opengateway.ai/v1/models` (public, không cần key) và `opengateway.ai/models/deepseek/*`. Gateway OpenAI-compatible `https://apis.opengateway.ai/v1`.
>
> **Đơn vị:** USD/1M tokens, PAYG schedule price. Giá thay đổi theo khung giờ (ultrafast có chu kỳ −70% → −40% → −60% trong ngày). `team_discount_stackable` cho biết có cộng dồn discount team không.[43][44]
>
> Nguồn: [apis.opengateway.ai/v1/models](https://apis.opengateway.ai/v1/models) · [opengateway.ai/models/deepseek/deepseek-v4.1-flash-ultrafast](https://opengateway.ai/models/deepseek/deepseek-v4.1-flash-ultrafast) · [opengateway.ai/llms.txt](https://opengateway.ai/llms.txt)

### DeepSeek — các biến thể (USD/1M tokens)

Giá lấy từ `apis.opengateway.ai/v1/models` ngày 2026-12-30. Ultrfast đang trong khung −60% (từ 2026-12-30 06:00 UTC); trước đó −40% ($0.36/$1.44).

| Model ID | Input | Output | Cache Read | Discount | Ghi chú |
|----------|------:|-------:|-----------:|---------:|---------|
| `deepseek/deepseek-v4.1-flash-eco` | $0.030 | $0.120 | $0.0006 | −90% | always-on; throughput-first, chậm hơn ultrafast |
| `deepseek/deepseek-v4.1-flash-ultrafast` | $0.240 | $0.960 | $0.0048 | −60% | sau 06:00 UTC; trước đó $0.36/$1.44 (−40%) |
| `deepseek/deepseek-flash` | $0.150 | $0.600 | $0.003 | list | official route |
| `deepseek/deepseek-v4-flash` | $0.396 | $1.190 | $0.0126 | −10% | limited |
| `deepseek/deepseek-v4-pro` | $1.188 | $3.564 | $0.0396 | −10% | limited |

> **Auto-route:** `deepseek/deepseek-v4.1-flash-autoroute` bắt đầu ở Eco, tự chuyển UltraFast khi Eco đầy/chậm; billing theo model thực serve. Không có giá cố định riêng.
>
> **UltraFast hiệu năng:** đo 848 tok/s (p50, concurrency 1), context 1M, max output 128K, served by sionic-ai. Phù hợp agent cần latency thấp; Eco rẻ hơn ~8× nhưng chậm hơn.

---

## Sources

[3] https://platform.experientiallabs.ai/models
[4] https://experientiallabs.ai/pricing
[5] https://platform.experientiallabs.ai/docs/billing
[6] https://platform.experientiallabs.ai/docs
[8] https://platform.experientiallabs.ai/models/gpt-5.6-sol
[10] https://platform.experientiallabs.ai/models/gpt-6-luna
[11] https://api.experientiallabs.ai/api/models/gpt-6.1-sol
[12] https://api.experientiallabs.ai/api/models/gpt-6-sol
[13] https://api.experientiallabs.ai/api/models/gpt-5.6-sol
[14] https://api.experientiallabs.ai/api/models/claude-sonnet-5.5
[15] https://www.experientiallabs.ai/pricing
[16] https://claudible.io/docs/pricing
[17] https://claudible.io/model-hub
[18] https://techopenclaw.com
[19] https://api.techopenclaw.com/v1/catalog
[20] https://user.top1data.com/v1/user/plans
[21] https://user.top1data.com/v1/user/credit-packages
[22] https://open-claude.com/models
[23] https://open-claude.com
[24] https://api.experientiallabs.ai/api/models/claude-opus-5.5
[25] https://api.experientiallabs.ai/api/models/claude-haiku-5.5
[26] https://api.experientiallabs.ai/api/models/gemini-4-argon
[27] https://api.experientiallabs.ai/api/models/gemini-3.8-flash
[28] https://api.experientiallabs.ai/api/models/gpt-6-luna
[29] https://api.experientiallabs.ai/api/models/deepseek-v4.1-flash
[30] https://selora.lol/pricing
[31] https://selora.lol/#models
[32] https://infinityrouter.dev/payg-pricing
[33] https://api.experientiallabs.ai/api/models
[34] https://infinityrouter.dev/pricing
[35] https://trollllm.xyz/models
[36] https://trollllm.xyz/api/public/billing-multipliers
[37] https://trollllm.xyz/
[38] https://trollllm.xyz/pricing
[39] https://techopenclaw.com/api/site
[40] https://open-claude.com/api/payment/plan-pricing
[41] https://api.martllm.com/v1/models
[42] https://martllm.com/models/family/deepseek
[43] https://apis.opengateway.ai/v1/models
[44] https://opengateway.ai/models/deepseek/deepseek-v4.1-flash-ultrafast
