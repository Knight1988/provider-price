#!/usr/bin/env python3
"""Parse price.md into data.json for the price explorer site."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRICE_MD = ROOT / "price.md"
OUT = ROOT / "data.json"

text = PRICE_MD.read_text(encoding="utf-8")

VERIFIED = {
    "openclaude": "2026-12-29",
    "techopenclaw": "2026-12-29",
    "claudible": "2026-12-25",
    "experiential": "2026-12-25",
    "selora": "2026-12-25",
    "infinityrouter": "2026-12-25",
    "trollllm": "2026-12-25",
    "martllm": "2026-12-30",
    "opengateway": "2026-12-30",
}

PROVIDERS = {
    "openclaude": {"name": "OpenClaude", "site": "open-claude.com"},
    "techopenclaw": {"name": "Techopenclaw", "site": "techopenclaw.com"},
    "claudible": {"name": "Claudible", "site": "claudible.io"},
    "experiential": {"name": "Experiential Labs", "site": "experientiallabs.ai"},
    "selora": {"name": "Selora", "site": "selora.lol"},
    "infinityrouter": {"name": "InfinityRouter", "site": "infinityrouter.dev"},
    "trollllm": {"name": "TrollLLM", "site": "trollllm.xyz"},
    "martllm": {"name": "MartLLM", "site": "martllm.com"},
    "opengateway": {"name": "OpenGateway", "site": "opengateway.ai"},
}

# ---------- helpers ----------

def split_row(line):
    line = line.strip()
    if not line.startswith("|"):
        return None
    cells = [c.strip() for c in line.strip("|").split("|")]
    # drop separator rows
    if all(set(c) <= set("-: ") for c in cells):
        return None
    return cells


def rows_between(start_marker, end_marker=None):
    """Yield table rows (list of cells) between two markers in the md."""
    lines = text.splitlines()
    collecting = False
    for line in lines:
        if start_marker in line:
            collecting = True
            continue
        if collecting and end_marker and end_marker in line:
            break
        if collecting:
            r = split_row(line)
            if r:
                yield r


def num(s):
    """Parse a price cell -> float or None. Handles $, cr, VND, ranges, —."""
    s = s.strip().strip("`")
    if s in ("—", "-", "", "—"):
        return None
    # take first numeric token (for "0.784 / 1.568" style we keep caller to pass whole)
    m = re.search(r"-?\d+(?:\.\d+)?", s.replace(",", ""))
    return float(m.group()) if m else None


def family(model_id):
    m = model_id.lower()
    if "opus" in m:
        return "opus"
    if "astra" in m:
        return "astra"
    # sol as a whole token (regex (^|[-_/])sol($|[-_.]))
    if re.search(r"(^|[-_/])sol($|[-_.])", m):
        return "sol"
    # deepseek family: any deepseek model id
    if "deepseek" in m:
        return "deepseek"
    return "all"


entries = []  # each: provider, model, family, sub:{in,out,unit,plan,note} or None, payg:{...}


def add(provider, model, family_, sub=None, payg=None, note=None, status=None):
    entries.append({
        "provider": provider,
        "model": model,
        "family": family(model) if family_ == "auto" else family_,
        "sub": sub,
        "payg": payg,
        "note": note,
        "status": status,
    })


# =================== Techopenclaw ===================
# PAYG only since 2026-12-29 (subscriptions removed). credit/1M tokens; PAYG = 100 VND/cr.
TECH_CREDIT_VND = 100.0          # PAYG per credit
FX = 26000.0                     # VND per USD
TECH_PAYG = "PAYG 100₫/cr"

for cells in rows_between("### Model text — credit/1M tokens", "### Model phi text"):
    model = cells[0].strip("`")
    if not model or model == "Model":
        continue
    inp, cr, cw, out = num(cells[1]), num(cells[2]), num(cells[3]), num(cells[4])
    mode = cells[5] if len(cells) > 5 else ""
    status = cells[6] if len(cells) > 6 else ""
    if inp is None or out is None:
        continue
    payg_in = inp * TECH_CREDIT_VND / FX
    payg_out = out * TECH_CREDIT_VND / FX
    cache_read_usd = None
    if cr is not None:
        cache_read_usd = cr * TECH_CREDIT_VND / FX
    note = None
    pct = None
    if status == "no_data":
        note = "chưa đủ mẫu health"
        status_flag = "no_data"
    elif status.endswith("%"):
        pct = float(status.rstrip("%"))
        status_flag = "ok" if pct >= 95 else "degraded"
        if status_flag == "degraded":
            note = f"thành công {pct:.0f}%/7 ngày — loại khỏi xếp hạng"
    else:
        status_flag = status
    payg = {"in": payg_in, "out": payg_out, "unit": "USD/1M", "plan": TECH_PAYG}
    if cache_read_usd is not None:
        payg["cache_read"] = cache_read_usd
    add("techopenclaw", model, "auto",
        sub=None,
        payg=payg,
        note=note, status=status_flag)

# =================== Claudible ===================
# credit/1M; sub = Super Ultra 120 VND/cr effective; PAYG price unpublished -> mark unavailable.
CLAUD_SUB_VND_PER_CR = 120.0
CLAUD_SUB = "Super Ultra 3.6M₫ (120₫/cr)"

# Collect per-endpoint sections — only inside the Claudible block (lines between
# "## Claudible" and the next "## " heading).
cl_start = text.index("## Claudible")
cl_end = text.index("\n## ", cl_start + 10)
cl_block = text[cl_start:cl_end]

sections = []
cur_ep = None
cur_health = None
in_table = False
for line in cl_block.splitlines():
    m = re.match(r"#### `(https://[^`]+)`", line)
    if m:
        cur_ep = m.group(1)
        cur_health = None
        in_table = False
        continue
    if cur_ep is None:
        continue
    if line.strip().startswith("|"):
        cells = split_row(line)
        if cells is None:
            continue
        if cells[0] == "Model":
            in_table = True
            continue
        if in_table and len(cells) >= 6:
            sections.append((cur_ep, cur_health, cells))
        continue
    # non-table line: keep collecting (health line follows header)
    if cur_ep and "Cổng:" in line and cur_health is None:
        hm = re.search(r"Cổng:\s*\*\*([a-z]+)\*\*", line)
        cur_health = hm.group(1) if hm else None

for ep, health, cells in sections:
    model = cells[0].strip("`")
    if not model:
        continue
    inp = num(cells[1]); cw = num(cells[2]); cr = num(cells[3]); out = num(cells[4])
    status = cells[5] if len(cells) > 5 else (health or "")
    if inp is None or out is None:
        continue
    sub_in = inp * CLAUD_SUB_VND_PER_CR / FX
    sub_out = out * CLAUD_SUB_VND_PER_CR / FX
    note = f"endpoint {ep.replace('https://','')}"
    if status in ("down", "degraded"):
        note += f" · {status} — excluded from ranking"
    add("claudible", model, "auto",
        sub={"in": sub_in, "out": sub_out, "unit": "USD/1M", "plan": CLAUD_SUB + " · " + ep.split("//")[1].split(".")[0]},
        payg=None,  # PAYG VND/credit unpublished
        note=note, status=status)

# =================== Experiential Labs ===================
# USD list price; sub = plan credit = half fee -> effective = list * fee/usage_value /(1-discount).
# Use Pro $20 -> $10 usage => factor 2.0 for paid models (approximation used in compare.md).
# PAYG = top-up list price (USD).
EXP_SUB_FACTOR = 2.0   # Pro: $20 fee grants $10 usage
EXP_SUB = "Pro $20 (credit = ½ phí)"

def exp_add(model, inp, cr, out, route="", note=None, status="ok"):
    sub_in = inp * EXP_SUB_FACTOR
    sub_out = out * EXP_SUB_FACTOR
    add("experiential", model, "auto",
        sub={"in": sub_in, "out": sub_out, "unit": "USD/1M", "plan": EXP_SUB},
        payg={"in": inp, "out": out, "unit": "USD/1M", "plan": "top-up" + (f" · {route}" if route else "")},
        note=note, status=status)

# GPT Sol routes — take OpenAI <=272K tier as canonical payg, sub via factor
sol_routes = [
    ("gpt-6.2-sol", 2.00, 0.10, 10.00),
    ("gpt-6.1-sol", 2.00, 0.10, 10.00),
    ("gpt-6-sol",   2.00, 0.20, 10.00),
    ("gpt-5.6-sol", 4.00, 0.40, 20.00),
]
for model, i, cr, o in sol_routes:
    exp_add(model, i, cr, o, route="OpenAI", note="OpenAI route, ≤272K tier")

# Opus / Astra / Fable list (host-managed cheapest route)
exp_list = [
    ("claude-opus-5.6", 4.00, 0.20, 20.00),
    ("claude-opus-5.5", 4.00, 0.20, 20.00),
    ("claude-opus-5",   5.00, 0.50, 25.00),
    ("claude-opus-4.8", 5.00, 0.50, 25.00),
    ("claude-opus-4.7", 5.00, 0.50, 25.00),
    ("claude-opus-4.6", 5.00, 0.50, 25.00),
    ("claude-fable-5.2",8.00, 0.20, 40.00),
    ("claude-fable-5.1",10.00,0.25, 50.00),
    ("claude-fable-5",  10.00,1.00, 50.00),
    ("gpt-6.3-astra",   8.00, 0.40, 40.00),
    ("gpt-6.2-astra",   8.00, 0.40, 40.00),
    ("gpt-6-astra",    10.00, 1.00, 50.00),
    ("claude-sonnet-5.5",2.00,0.10,10.00),
    ("claude-haiku-5.5", 0.10,0.01, 0.50),
    ("gemini-4-argon",  2.00, 0.10, 10.00),
    ("gemini-3.8-flash",0.75, 0.075,3.75),
    ("gpt-6-luna",      0.10, 0.01,  0.50),
    ("deepseek-v4.1-flash",0.30,0.006,1.20),
]
for model, i, cr, o in exp_list:
    exp_add(model, i, cr, o)

# =================== Selora ===================
# USD list; sub = Lunar $10 with weekly cap $420 -> effective factor.
# cap weekly $420 spend -> monthly spend capacity = 420*30/7 = $1800; fee $10 -> factor 180.
# i.e. effective $/token = list * (10 / 1800) = list/180. But only up to cap; use compare.md approach:
# Selora sub cost = list_price * fee / (weekly_cap * 30/7)
SELORA_FACTOR = 10.0 / (420.0 * 30.0 / 7.0)   # = 10/1800
SELORA_SUB = "Lunar $10 (trần tuần $420)"

selora_models = [
    ("claude-fable-5-1", 10.00, 50.00),
    ("claude-fable-5",    10.00, 50.00),
    ("claude-opus-5",      5.00, 25.00),
    ("claude-opus-4-8",    5.00, 25.00),
    ("claude-opus-4-7",    5.00, 25.00),
    ("claude-opus-4-6",    5.00, 25.00),
    ("claude-sonnet-5",    2.00, 10.00),
    ("claude-haiku-4-5",   1.00,  5.00),
    ("claude-opus-5-5",    5.00, 10.00),  # conservative zoo price
    ("kimi-k3",            3.00, 15.00),
    ("gpt-5-6-sol",        4.00, 20.00),
    ("gpt-5-6-luna",       0.20,  1.20),
    ("gpt-6-astra",        5.00, 25.00),  # zoo price conservative
    ("glm-5.3",            1.50,  3.00),
    ("glm-5.3-flash",      0.30,  0.60),
]
for model, i, o in selora_models:
    add("selora", model, "auto",
        sub={"in": i * SELORA_FACTOR, "out": o * SELORA_FACTOR, "unit": "USD/1M", "plan": SELORA_SUB},
        payg=None,  # no public PAYG top-up
        note="giá zoo cao hơn; cap USD rolling window")

# =================== InfinityRouter ===================
# PAYG USD list (lowest tier). sub: quota unpublished -> sub=None.
IR_MODELS = [
    ("claude-fable-5-1", 0.784, 3.92),
    ("claude-opus-5-5",  0.3136, 1.568),
    ("claude-sonnet-5-5",0.20, 1.00),
    ("claude-haiku-5-5", 0.029985, 0.149925),
    ("gpt-6.1-sol",      0.05997, 0.29985),
    ("gpt-6.2-sol",      0.05997, 0.29985),
    ("gpt-6.1-terra",    0.014993, 0.074963),
    ("gpt-6.2-astra",    0.23988, 1.1994),
    ("gpt-6.3-astra",    0.23988, 1.1994),
    ("kimi-k3",          0.089955, 0.449775),
    ("kimi-k3.1-pro",    0.05997, 0.29985),
    ("qwen3.8-max",      0.05997, 0.17991),
    ("deepseek-v4.1-flash-1214", 0.002699, 0.010795),
    ("deepseek-v4.1-flash-abliterated", 0.008996, 0.044978),
    ("gemini-3.8-flash", 0.75, 3.75),
    ("gemini-4-argon",   4.00, 20.00),
    ("gemini-4-carbon",  0.65967, 3.2984),
    ("gemini-4-hydrogen",1.50, 7.50),
    ("gemini-4-neon",    3.00, 15.00),
]
for model, i, o in IR_MODELS:
    add("infinityrouter", model, "auto",
        sub=None,
        payg={"in": i, "out": o, "unit": "USD/1M", "plan": "PAYG · tier thấp nhất"},
        note="PAYG sau khi hết quota 12h/7-day; sub quota không công bố")

# =================== TrollLLM ===================
# PAYG USD/1M already includes billing multiplier; use "Không cache" col for no-cache ranking
# and cache cols for cache variant. We store payg with cache-read for the 80% cache-hit calc,
# plus a no_cache variant.
TROLL_MODELS = [
    # model, in, cache_read, cache_write, out, no_cache_in, no_cache_out
    ("claude-fable-5-2", 8.24, 0.206, 10.3, 41.2, 8.8, 44),
    ("claude-fable-5-1", 10.3, 0.258, 12.875, 51.5, 11, 55),
    ("claude-fable-5",   10.3, 1.03, 12.875, 51.5, 11, 55),
    ("claude-opus-5-5",  4.12, 0.206, 5.15, 20.6, 4.4, 22),
    ("claude-opus-5",    5.15, 0.515, 6.438, 25.75, 5.5, 27.5),
    ("claude-opus-4-8",  5.15, 0.515, 6.438, 25.75, 5.5, 27.5),
    ("claude-opus-4-7",  5.15, 0.515, 6.438, 25.75, 5.5, 27.5),
    ("claude-opus-4-6",  5.15, 0.515, 6.438, 25.75, 5.5, 27.5),
    ("claude-opus-4-5",  5.15, 0.515, 6.438, 25.75, 5.5, 27.5),
    ("claude-sonnet-5-5",2.06, 0.103, 2.575, 10.3, 2.2, 11),
    ("claude-sonnet-5",  2.06, 0.206, 2.575, 10.3, 2.2, 11),
    ("claude-sonnet-4-6",3.09, 0.309, 3.863, 15.45, 3.3, 16.5),
    ("claude-sonnet-4-5",3.09, 0.309, 3.863, 15.45, 3.3, 16.5),
    ("claude-haiku-5-5", 0.103, 0.01, 0.134, 0.515, 0.11, 0.55),
    ("claude-haiku-4-5", 1.03, 0.103, 1.288, 5.15, 1.1, 5.5),
    ("gpt-6-astra",     11.5, 1.15, 14.375, 57.5, 12, 60),
    ("gpt-6-2-astra",    9.2, 0.46, 11.5, 46, 9.6, 48),
    ("gpt-6-2-sol",      2.3, 0.115, 2.875, 11.5, 2.4, 12),
    ("gpt-6-sol",        2.3, 0.23, 2.875, 11.5, 2.4, 12),
    ("gpt-6.1-sol",      2.3, 0.115, 5.75, 11.5, 2.4, 12),
    ("gpt-6.1-terra",    1.15, 0.057, 2.875, 5.75, 1.2, 6),
    ("gpt-6-luna",       0.345, 0.086, 0.259, 1.15, 0.36, 1.2),
    ("gpt-5.6-sol",      4.6, 0.46, 5.75, 23, 4.8, 24),
    ("gpt-5.6-terra",    2.3, 0.23, 2.875, 13.8, 2.4, 14.4),
    ("gpt-5.6-luna",     0.345, 0.034, 0.431, 2.07, 0.36, 2.16),
    ("gpt-5-4",          2.875, 0.287, None, 17.25, 3, 18),
    ("gpt-oss-120b",     0.402, 0.402, None, 0.862, 0.42, 0.9),
    ("deepseek-v4-pro",  0.454, 0.318, None, 6.6, 0.474, 6.9),
    ("deepseek-v4-flash",0.202, 0.024, None, 0.55, 0.211, 0.575),
    ("deepseek-v4-1-flash",0.231,0.042,None,0.88,0.241,0.92),
]
for model, i, cr, cw, o, nci, nco in TROLL_MODELS:
    add("trollllm", model, "auto",
        sub=None,
        payg={"in": nci, "out": nco, "unit": "USD/1M",
              "plan": "PAYG 650₫/$1 · không cache",
              "cache_read": cr, "cache_in": i, "cache_out": o},
        note="giá đã nhân hệ số; FX 650₫/$1 chưa xác minh thanh toán")

# =================== OpenClaude ===================
# USD per 1M list price from /api/models (verified 2026-12-29, public).
# PAYG top-up quota unit ("$100 quota" per 100k VND) is NOT verified against real usage —
# do not convert to VND ranking; keep payg = list USD with caveat note.
# VIP plans publish $/day reset quota but unit mapping to token cost is unverified -> sub=None.
OC_MODELS = [
    ("fable-5", 10.00, 50.00),
    ("claude-opus-4-8", 5.00, 25.00),
    ("claude-opus-4-8-thinking", 5.00, 25.00),
    ("claude-opus-4-7", 5.00, 25.00),
    ("claude-opus-4-7-thinking", 5.00, 25.00),
    ("claude-opus-4-6", 5.00, 25.00),
    ("claude-opus-4-6-thinking", 5.00, 25.00),
    ("claude-opus-4-5", 5.00, 25.00),
    ("claude-sonnet-5", 3.00, 15.00),
    ("claude-sonnet-4-6", 4.00, 12.00),
    ("claude-haiku-4-5", 1.00, 5.00),
    ("gpt-5.6-sol", 5.00, 30.00),
    ("gpt-5.6-terra", 2.50, 15.00),
    ("gpt-5.6", 5.00, 30.00),
    ("gpt-5.6-luna", 5.00, 30.00),
    ("gpt-5.5-xhigh", 7.50, 35.00),
    ("gpt-5.5-high", 5.00, 30.00),
    ("gpt-5.5", 5.00, 30.00),
    ("codex-auto-review", 5.00, 30.00),
    ("gpt-5", 1.25, 10.00),
    ("gpt-5.4-mini", 2.50, 15.00),
    ("mimo-v2.5-tts", 2.00, 6.00),
    ("mimo-v2.5-pro", 1.00, 3.00),
    ("grok-4.5", 3.00, 15.00),
    ("grok-4.6", 3.00, 15.00),
    ("deepseek-v4.1-flash", 0.15, 0.60),
    ("deepseek-v3.2", 0.30, 0.50),
    ("deepseek-3.2", 0.30, 0.50),
    ("glm-5", 1.00, 3.50),
    ("minimax-m2.1", 1.00, 5.00),
]
for model, i, o in OC_MODELS:
    add("openclaude", model, "auto",
        sub=None,
        payg={"in": i, "out": o, "unit": "USD/1M", "plan": "PAYG top-up (quota chưa kiểm chứng)"},
        note="giá niêm yết USD; đơn vị quota top-up/VIP chưa đối chiếu request thật")

# =================== MartLLM ===================
# Marketplace PAYG, USD/1M. Prices from api.martllm.com/v1/models/<id> on 2026-12-30.
# price_basis offers_now = cheapest offer now; paid_7d = average of what buyers paid last 7d.
# Note in each entry which basis was used.
MART_MODELS = [
    # model, in, out, cache_read, basis_note
    ("deepseek-v4.1-flash-1017",        0.004018, 0.016073, 0.000047, "offers_now"),
    ("deepseek-v4.1-flash",             0.004744, 0.016869, 0.000095, "offers_now"),
    ("deepseek-v4.1-flash-1214",        0.0195,   0.078,    0.00039,  "offers_now"),
    ("deepseek-v4-flash",               0.016797,0.034887, 0.003359, "offers_now"),
    ("deepseek-v4-pro",                 0.110448,0.220896, 0.003682, "offers_now"),
    ("deepseek-v4.1-flash-1214-fast",   0.30776, 1.231039, 0.006155, "paid_7d"),
    ("deepseek-v4.1-flash-1017-fast",   0.35276, 1.411041, 0.008231, "paid_7d"),
    ("deepseek-v4.1-flash-fast",        0.5625,  2.25,     0.013125,"offers_now"),
    ("deepseek-v4.1-flash-1214-ultrafast",0.353359,1.413432,0.007067,"paid_7d"),
    ("deepseek-v4.1-flash-1017-ultrafast",0.982376,3.929502,0.019648,"paid_7d"),
]
for model, i, o, cr, basis in MART_MODELS:
    note = f"giá {basis.replace('_',' ')}; marketplace, giá biến động"
    if "ultrafast" in model:
        note += "; ultrafast tier, đắt gấp ~10-50× standard"
    elif "fast" in model:
        note += "; fast tier"
    add("martllm", "deepseek/" + model, "auto",
        sub=None,
        payg={"in": i, "out": o, "unit": "USD/1M",
              "plan": f"PAYG · {basis.replace('_',' ')}",
              "cache_read": cr},
        note=note)

# =================== OpenGateway ===================
# USD/1M from apis.opengateway.ai/v1/models on 2026-12-30.
# Prices are schedule-based; ultrafast has a pending price change at 2026-12-30T06:00:00Z.
OG_MODELS = [
    # model, in, out, cache_read, note
    ("deepseek-v4.1-flash-eco",      0.030, 0.120, 0.0006,  "−90% always-on; throughput-first tier"),
    ("deepseek-v4.1-flash-ultrafast",0.240, 0.960, 0.0048,  "−60% sau 2026-12-30 06:00 UTC; trước đó $0.36/$1.44"),
    ("deepseek-flash",               0.150, 0.600, 0.003,   "official route"),
    ("deepseek-v4-flash",            0.396, 1.190, 0.0126,  "−10% limited"),
    ("deepseek-v4-pro",              1.188, 3.564, 0.0396,  "−10% limited"),
]
for model, i, o, cr, note in OG_MODELS:
    add("opengateway", "deepseek/" + model, "auto",
        sub=None,
        payg={"in": i, "out": o, "unit": "USD/1M",
              "plan": "PAYG · schedule price",
              "cache_read": cr},
        note=note)

# ---------- compute cost metrics ----------
# workload: 80% input / 20% output over 1M total tokens.
def cost(price):
    if not price:
        return None
    i = price.get("in"); o = price.get("out")
    if i is None or o is None:
        return None
    return 0.8 * i + 0.2 * o

def cost_cache(price):
    """80% of input served by cache read."""
    if not price:
        return None
    i = price.get("in"); o = price.get("out")
    cr = price.get("cache_read")
    if i is None or o is None:
        return None
    if cr is None:
        return cost(price)
    # 80% of the 0.8 input fraction hits cache
    return 0.8 * (0.2 * i + 0.8 * cr) + 0.2 * o

out_entries = []
for e in entries:
    e2 = dict(e)
    for mode in ("sub", "payg"):
        p = e.get(mode)
        if p:
            e2[mode] = dict(p)
            e2[mode]["cost"] = cost(p)
            e2[mode]["cost_cache"] = cost_cache(p)
    out_entries.append(e2)

data = {
    "generated": "2026-12-30",
    "fx_vnd_per_usd": FX,
    "workload": "80% input / 20% output, 1M total tokens",
    "providers": PROVIDERS,
    "verified": VERIFIED,
    "entries": out_entries,
}
OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"wrote {OUT} with {len(out_entries)} entries")
# quick sanity
subs = [e for e in out_entries if e.get("sub") and e["sub"].get("cost")]
pays = [e for e in out_entries if e.get("payg") and e["payg"].get("cost")]
print("with sub:", len(subs), "with payg:", len(pays))
