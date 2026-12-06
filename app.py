import streamlit as st
import yfinance as yf
import pandas as pd
import difflib
from streamlit_autorefresh import st_autorefresh

# إعداد الصفحة
st.set_page_config(page_title="محفظة البورصة المصرية - Thndr Style", layout="wide")

# تصميم CSS دقيق يطابق هوية ألوان تطبيق ثندر حصرياً
st.markdown("""
    <style>
    .main, .stApp {
        background-color: #121212 !important;
        color: #ffffff !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 6px;
        background-color: #1e1e1e;
        padding: 8px;
        border-radius: 12px;
        border: 1px solid #2d2d2d;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #1e1e1e;
        border-radius: 8px;
        color: #b0b0b0;
        font-weight: 600;
        padding: 8px 16px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #00c853 !important;
        color: #121212 !important;
        font-weight: bold !important;
    }
    div.stButton > button {
        background-color: #00c853 !important;
        color: #121212 !important;
        border-radius: 8px;
        font-weight: bold;
        border: none;
        padding: 8px 16px;
    }
    div.stButton > button:hover {
        background-color: #00b047 !important;
        color: #121212 !important;
    }
    .streamlit-expanderHeader, div[data-baseweb="input"] input, div[data-baseweb="select"] div {
        background-color: #1e1e1e !important;
        color: #ffffff !important;
        border-color: #2d2d2d !important;
        border-radius: 8px !important;
    }
    div[data-testid="stVerticalBlock"] > div[style*="border"] {
        background-color: #1e1e1e !important;
        border: 1px solid #2d2d2d !important;
        border-radius: 12px !important;
    }
    </style>
""", unsafe_allow_html=True)

# التحديث التلقائي كل ثانية للأسعار الحية
st_autorefresh(interval=1000, key="thndr_live_ticker")

# قاموس الأسهم المصرية الشامل
EGX_STOCKS = {
    "التجاري الدولي": "COMI.CA", "cib": "COMI.CA", "comi": "COMI.CA",
    "فوري": "FWRY.CA", "fawry": "FWRY.CA", "fwry": "FWRY.CA",
    "حديد عز": "ESRS.CA", "ezz": "ESRS.CA", "esrs": "ESRS.CA",
    "طلعت مصطفى": "TMGH.CA", "tmgh": "TMGH.CA",
    "هيرميس": "HRHO.CA", "hrho": "HRHO.CA",
    "بلتون": "BTFH.CA", "beltone": "BTFH.CA", "btfh": "BTFH.CA",
    "القلعة": "CCAP.CA", "qalaa": "CCAP.CA", "ccap": "CCAP.CA",
    "ابو قير": "ABUK.CA", "abuk": "ABUK.CA",
    "موبكو": "MFPC.CA", "mfpc": "MFPC.CA",
    "بالم هيلز": "PHDC.CA", "phdc": "PHDC.CA",
    "مدينة مصر": "MASR.CA", "masr": "MASR.CA",
    "المصرية للاتصالات": "ETEL.CA", "etel": "ETEL.CA",
    "عامر جروب": "AMER.CA", "amer": "AMER.CA",
    "الصعيد العامة للمقاولات": "UEGC.CA", "uegc": "UEGC.CA",
    "أوراسكوم للإنشاء": "ORAS.CA", "oras": "ORAS.CA",
    "كريست مارك": "CRST.CA", "crst": "CRST.CA",
    "المركز الطبي": "MCRO.CA", "mcro": "MCRO.CA",
    "جولدين تكس": "GTWL.CA", "gtwl": "GTWL.CA",
    "قرة": "KRRA.CA", "krra": "KRRA.CA",
    "هيبكو": "HBCO.CA", "hbco": "HBCO.CA",
    "بريميم هيلثكير": "PHAR.CA", "phar": "PHAR.CA",
}

def resolve_egx_ticker_with_suggestion(user_input: str):
    clean = user_input.strip().lower().replace(".ca", "").strip()
    if clean in EGX_STOCKS:
        official_name = [k for k, v in EGX_STOCKS.items() if v == EGX_STOCKS[clean]][0]
        return EGX_STOCKS[clean], official_name, False
    for name, symbol in EGX_STOCKS.items():
        if clean in name or name in clean:
            return symbol, name, True
    all_keys = list(EGX_STOCKS.keys())
    closest_matches = difflib.get_close_matches(clean, all_keys, n=1, cutoff=0.3)
    if closest_matches:
        matched_name = closest_matches[0]
        return EGX_STOCKS[matched_name], matched_name, True
    return f"{clean.upper()}.CA", user_input.upper(), True

def analyze_ticker_data(ticker: str):
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1mo")
        if hist.empty or len(hist) < 2:
            return None
        close = hist['Close'].iloc[-1]
        prev = hist['Close'].iloc[-2]
        high = hist['High'].iloc[-1]
        low = hist['Low'].iloc[-1]
        chg = ((close - prev) / prev) * 100

        sma_20 = hist['Close'].rolling(window=min(20, len(hist))).mean().iloc[-1]
        delta = hist['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rsi = 50.0
        if not gain.empty and not loss.empty:
            g_val = gain.iloc[-1]
            l_val = loss.iloc[-1]
            if l_val != 0 and pd.notna(l_val) and pd.notna(g_val):
                rsi = 100 - (100 / (1 + (g_val / l_val)))

        pivot = (high + low + close) / 3
        r1 = (2 * pivot) - low
        s1 = (2 * pivot) - high
        r2 = pivot + (high - low)
        s2 = pivot - (high - low)

        buy = max(close * 0.99, s1)
        target = r1
        stop = s2 * 0.98
        prof = ((target - buy) / buy) * 100
        score = 1 if close > sma_20 else -1

        try:
            pe = stock.info.get('trailingPE', 'غير متوفر')
        except:
            pe = 'غير متوفر'

        return {"close": close, "chg": chg, "rsi": rsi, "r1": r1, "s2": s2, "buy": buy, "target": target, "stop": stop, "prof": prof, "score": score, "pe": pe}
    except Exception:
        return None

def get_portfolio_advice_short(data: dict, avg_cost: float):
    if not data or "close" not in data or "r1" not in data:
        return "⏳ جاري التحديث"
    
    close = data["close"]
    rsi = data.get("rsi", 50)
    r1 = data["r1"]
    s2 = data.get("s2", close * 0.95)
    pnl_pct = ((close - avg_cost) / avg_cost) * 100

    if close >= r1 * 0.99 and pnl_pct >= 5: return "💰 جني أرباح / بيع"
    if rsi > 72 and pnl_pct > 0: return "💰 بيع (تشبع شرائي)"
    if close < s2: return "🚨 وقف خسارة"
    if rsi < 30 and pnl_pct < -5: return "🟢 شراء إضافي / تعديل المتوسط"
    if data.get("score", 0) >= 1: return "🟢 تعزيز عند الدعم"
    return "🟡 احتفاظ (Hold)"

if "portfolio" not in st.session_state:
    st.session_state.portfolio = [
        {"name": "كريست مارك", "ticker": "CRST.CA", "avg_cost": 0.45, "qty": 10000},
        {"name": "أوراسكوم للإنشاء", "ticker": "ORAS.CA", "avg_cost": 265.0, "qty": 50},
        {"name": "جولدين تكس", "ticker": "GTWL.CA", "avg_cost": 28.5, "qty": 500},
    ]

# رأس التطبيق
c_head, c_refresh = st.columns([4, 1])
with c_head:
    st.title("⚡ محفظتي (Thndr Style)")
    st.caption("إدارة المحفظة، التعديل المخصص، ومتابعة المؤشرات الفنية اللحظية.")
with c_refresh:
    st.write("")
    if st.button("🔄 تحديث"):
        st.rerun()

st.divider()

tab1, tab2, tab3 = st.tabs(["💼 المحفظة", "🔍 تحليل سهم", "🔥 فرص مضاربية"])

# ================= التبويب الأول: المحفظة =================
with tab1:
    with st.expander("➕ إضافة سهم جديد للمحفظة", expanded=False):
        ca, cb, cc, cd = st.columns([2, 2, 2, 1])
        with ca:
            s_name = st.text_input("اسم السهم أو رمزه", placeholder="مثال: فوري، CIB")
        with cb:
            s_cost = st.number_input("متوسط سعر الشراء (ج)", min_value=0.01, value=10.0, step=0.1)
        with cc:
            s_qty = st.number_input("الكمية", min_value=1, value=100, step=10)
        with cd:
            st.write("")
            st.write("")
            if st.button("إضافة"):
                if s_name.strip():
                    resolved_ticker, suggested_name, is_fuzzy = resolve_egx_ticker_with_suggestion(s_name)
                    if is_fuzzy:
                        st.info(f"💡 **اقتراح ذكي:** تم مطابقة الاسم إلى **'{suggested_name}'** (`{resolved_ticker}`).")

                    existing_item = next((item for item in st.session_state.portfolio if item["ticker"] == resolved_ticker), None)
                    if existing_item:
                        old_qty = existing_item["qty"]
                        old_cost = existing_item["avg_cost"]
                        new_total_qty = old_qty + s_qty
                        new_avg_cost = ((old_cost * old_qty) + (s_cost * s_qty)) / new_total_qty
                        existing_item["qty"] = new_total_qty
                        existing_item["avg_cost"] = new_avg_cost
                        st.success(f"⚠️ السهم موجود مسبقاً! تم دمج الكميات وتحديث متوسط التكلفة ({new_avg_cost:.2f} ج).")
                    else:
                        st.session_state.portfolio.append({"name": suggested_name, "ticker": resolved_ticker, "avg_cost": s_cost, "qty": s_qty})
                        st.success(f"تمت إضافة {suggested_name} بنجاح!")
                    st.rerun()

    if not st.session_state.portfolio:
        st.info("محفظتك فارغة حالياً.")
    else:
        # قائمة اختيار السهم لفتح قائمة التعديل المخصصة (العدد ومتوسط السعر فقط)
        with st.expander("✏️ قائمة تعديل السهم (اختر السهم لتعديل الكمية ومتوسط السعر)", expanded=True):
            portfolio_names = [s["name"] for s in st.session_state.portfolio]
            selected_stock_to_edit = st.selectbox("اختر السهم:", options=portfolio_names, key="select_stock_edit")
            
            target_stock = next((s for s in st.session_state.portfolio if s["name"] == selected_stock_to_edit), None)
            
            if target_stock:
                ed1, ed2, ed3 = st.columns([2, 2, 1])
                with ed1:
                    new_edit_qty = st.number_input("عدد الأسهم (الكمية الجديدة)", min_value=1, value=int(target_stock["qty"]), step=1, key="edit_q_input")
                with ed2:
                    new_edit_cost = st.number_input("متوسط سعر الشراء الجديد (ج)", min_value=0.01, value=float(target_stock["avg_cost"]), step=0.1, key="edit_c_input")
                with ed3:
                    st.write("")
                    st.write("")
                    if st.button("💾 حفظ التعديل"):
                        target_stock["qty"] = int(new_edit_qty)
                        target_stock["avg_cost"] = float(new_edit_cost)
                        st.success(f"تم تحديث بيانات {target_stock['name']} بنجاح!")
                        st.rerun()

        st.divider()

        # بناء الجدول التفصيلي مع المؤشرات الفنية (الدعم، المقاومة، نقطة الدخول، والنصيحة)
        table_rows = []
        tot_cost = 0.0
        tot_val = 0.0

        for item in st.session_state.portfolio:
            d = analyze_ticker_data(item["ticker"])
            if d:
                close = d["close"]
                avg = item["avg_cost"]
                qty = item["qty"]
                p_cost = avg * qty
                p_val = close * qty
                pnl = p_val - p_cost
                pnl_p = ((close - avg) / avg) * 100
                tot_cost += p_cost
                tot_val += p_val
                
                advice = get_portfolio_advice_short(d, avg)

                table_rows.append({
                    "السهم": item["name"],
                    "الرمز": item["ticker"],
                    "الكمية": f"{qty:,}",
                    "متوسط الشراء": f"{avg:.2f} ج",
                    "السعر الحالي": f"{close:.2f} ج",
                    "القيمة": f"{p_val:,.1f} ج",
                    "الربح/الخسارة": f"{pnl:+,.1f} ج ({pnl_p:+.2f}%)",
                    "نقطة الدخول": f"{d['buy']:.2f} ج",
                    "الدعم (S2)": f"{d['s2']:.2f} ج",
                    "المقاومة (R1)": f"{d['r1']:.2f} ج",
                    "التصنيف والنصيحة": advice
                })
            else:
                table_rows.append({
                    "السهم": item["name"],
                    "الرمز": item["ticker"],
                    "الكمية": f"{item['qty']:,}",
                    "متوسط الشراء": f"{item['avg_cost']:.2f} ج",
                    "السعر الحالي": "جاري الجلب...",
                    "القيمة": "...",
                    "الربح/الخسارة": "...",
                    "نقطة الدخول": "...",
                    "الدعم (S2)": "...",
                    "المقاومة (R1)": "...",
                    "التصنيف والنصيحة": "جاري التحليل..."
                })

        if table_rows:
            st.subheader("📊 جدول المحفظة والمؤشرات الفنية اللحظية")
            st.dataframe(pd.DataFrame(table_rows), use_container_width=True)

        # خيار حذف سهم
        cd1, cd2 = st.columns([3, 1])
        with cd1:
            to_del = st.selectbox("حذف سهم من المحفظة:", options=[s["name"] for s in st.session_state.portfolio], key="del_k")
        with cd2:
            st.write("")
            if st.button("حذف السهم المختار"):
                st.session_state.portfolio = [s for s in st.session_state.portfolio if s["name"] != to_del]
                st.success("تم الحذف!")
                st.rerun()

        if tot_cost > 0:
            st.divider()
            tot_pnl = tot_val - tot_cost
            tot_pnl_p = (tot_pnl / tot_cost) * 100
            
            mc1, mc2, mc3 = st.columns(3)
            mc1.metric("إجمالي التكلفة", f"{tot_cost:,.2f} جنيه")
            mc2.metric("القيمة السوقية", f"{tot_val:,.2f} جنيه")
            mc3.metric("صافي الربح / الخسارة اللحظي", f"{tot_pnl:+,.2f} ج", f"{tot_pnl_p:+.2f}%")

# ================= التبويب الثاني: تحليل سهم =================
with tab2:
    st.subheader("🔍 البحث والتحليل الفوري")
    u_in = st.text_input("ابحث عن اسم السهم أو رمزه:", "التجاري الدولي")
    if st.button("تحليـل"):
        t_sym, s_name_sugg, is_fuzzy_s = resolve_egx_ticker_with_suggestion(u_in)
        if is_fuzzy_s:
            st.info(f"💡 الاسم المقترح المعتمد: **{s_name_sugg}** (`{t_sym}`)")
            
        d_res = analyze_ticker_data(t_sym)
        if d_res:
            st.success(f"الرمز المعتمد: `{t_sym}`")
            ac1, ac2, ac3 = st.columns(3)
            ac1.metric("السعر الحالي", f"{d_res['close']:.2f} ج", f"{d_res['chg']:+.2f}%")
            ac2.metric("مؤشر RSI", f"{d_res['rsi']:.1f}")
            ac3.metric("مضاعف الربحية P/E", f"{d_res['pe']}")

            st.info(
                f"🎯 **الخطة الفنية:**\n\n"
                f"• **منطقة الدخول:** `{d_res['buy']:.2f} ج`\n\n"
                f"• **هدف البيع (R1):** `{d_res['target']:.2f} ج` (ربح مستهدف: `+{d_res['prof']:.2f}%`)\n\n"
                f"• **وقف الخسارة:** `{d_res['stop']:.2f} ج`"
            )
        else:
            st.error("تعذر جلب بيانات السهم حالياً.")

# ================= التبويب الثالث: الأسهم المضاربية =================
with tab3:
    st.subheader("🔥 رادار الأسهم المضاربية (تحديث لحظي)")
    sp_list = [
        {"name": "فوري لتكنولوجيا البنوك", "ticker": "FWRY.CA"},
        {"name": "بالم هيلز للتعمير", "ticker": "PHDC.CA"},
        {"name": "مجموعة طلعت مصطفى", "ticker": "TMGH.CA"},
        {"name": "عامر جروب القابضة", "ticker": "AMER.CA"},
        {"name": "الصعيد العامة للمقاولات", "ticker": "UEGC.CA"}
    ]
    for sp in sp_list:
        sd = analyze_ticker_data(sp["ticker"])
        if sd:
            with st.container(border=True):
                sc1, sc2, sc3, sc4 = st.columns([2, 1, 1, 1])
                sc1.write(f"**{sp['name']}** (`{sp['ticker']}`)")
                sc2.metric("السعر", f"{sd['close']:.2f} ج", f"{sd['chg']:+.2f}%")
                sc3.metric("الهدف", f"{sd['target']:.2f} ج")
                sc4.metric("وقف الخسارة", f"{sd['stop']:.2f} ج")
