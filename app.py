import streamlit as st
import yfinance as yf
import pandas as pd
import difflib
from streamlit_autorefresh import st_autorefresh

# إعداد الصفحة بتصميم عريض
st.set_page_config(page_title="محلل البورصة المصرية - محفظة Thndr Style", layout="wide")

# تصميم CSS مخصص لمحاكاة واجهة Thndr (ألوان هادئة، بطاقات ناعمة، وخطوط عصرية)
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: #161b22;
        padding: 10px;
        border-radius: 12px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #21262d;
        border-radius: 8px;
        color: #ffffff;
        font-weight: 600;
        padding: 10px 20px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1f6feb !important;
        color: #ffffff !important;
    }
    div.stButton > button {
        background-color: #238636;
        color: white;
        border-radius: 8px;
        font-weight: bold;
        border: none;
        padding: 8px 16px;
    }
    div.stButton > button:hover {
        background-color: #2ea043;
    }
    </style>
""", unsafe_allow_html=True)

# التحديث التلقائي كل دقيقة
st_autorefresh(interval=60 * 1000, key="egx_live_prices")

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

def resolve_egx_ticker(user_input: str) -> str:
    clean = user_input.strip().lower().replace(".ca", "").strip()
    if clean in EGX_STOCKS:
        return EGX_STOCKS[clean]
    for name, symbol in EGX_STOCKS.items():
        if clean in name or name in clean:
            return symbol
    all_keys = list(EGX_STOCKS.keys())
    closest_matches = difflib.get_close_matches(clean, all_keys, n=1, cutoff=0.4)
    if closest_matches:
        return EGX_STOCKS[closest_matches[0]]
    return f"{clean.upper()}.CA"

@st.cache_data(ttl=60)
def analyze_ticker_data(ticker: str):
    stock = yf.Ticker(ticker)
    hist = stock.history(period="6mo")
    info = stock.info
    if hist.empty:
        return None

    close = hist['Close'].iloc[-1]
    prev = hist['Close'].iloc[-2]
    high = hist['High'].iloc[-1]
    low = hist['Low'].iloc[-1]
    chg = ((close - prev) / prev) * 100

    sma_20 = hist['Close'].rolling(window=20).mean().iloc[-1]
    sma_50 = hist['Close'].rolling(window=50).mean().iloc[-1]

    delta = hist['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rsi = (100 - (100 / (1 + (gain / loss)))).iloc[-1]

    pivot = (high + low + close) / 3
    r1 = (2 * pivot) - low
    s1 = (2 * pivot) - high
    r2 = pivot + (high - low)
    s2 = pivot - (high - low)

    buy = max(close * 0.99, s1)
    target = r1
    stop = s2 * 0.98
    prof = ((target - buy) / buy) * 100

    score = 0
    if close > sma_20: score += 1
    else: score -= 1
    if sma_20 > sma_50: score += 1
    else: score -= 1
    if 40 <= rsi <= 65: score += 1
    elif rsi > 70: score -= 1
    elif rsi < 30: score += 1

    return {
        "ticker": ticker, "close": close, "chg": chg, "rsi": rsi,
        "pivot": pivot, "r1": r1, "r2": r2, "s1": s1, "s2": s2,
        "buy": buy, "target": target, "stop": stop, "prof": prof,
        "score": score, "pe": info.get('trailingPE', 'غير متوفر')
    }

def get_portfolio_advice_short(data: dict, avg_cost: float):
    close = data["close"]
    rsi = data["rsi"]
    r1 = data["r1"]
    s2 = data["s2"]
    pnl_pct = ((close - avg_cost) / avg_cost) * 100

    if close >= r1 * 0.99 and pnl_pct >= 5: return "💰 بيع / جني أرباح"
    if rsi > 72 and pnl_pct > 0: return "💰 بيع (تشبع شرائي)"
    if close < s2: return "🚨 خروج (وقف خسارة)"
    if rsi < 30 and pnl_pct < -5: return "🟢 شراء المزيد (تبريد)"
    if data["score"] >= 1: return "🟢 تعزيز عند الدعم"
    return "🟡 احتفاظ (Hold)"

if "portfolio" not in st.session_state:
    st.session_state.portfolio = [
        {"name": "كريست مارك", "ticker": "CRST.CA", "avg_cost": 0.45, "qty": 10000},
        {"name": "أوراسكوم للإنشاء", "ticker": "ORAS.CA", "avg_cost": 265.0, "qty": 50},
        {"name": "جولدين تكس", "ticker": "GTWL.CA", "avg_cost": 28.5, "qty": 500},
    ]

# رأس التطبيق بستايل هادئ يشبه Thndr
col_title, col_btn = st.columns([4, 1])
with col_title:
    st.title("📈 محفظة البورصة المصرية")
    st.caption("⚡ متابعة حية، تحليل فني، وإدارة استثمارية بأسلوب عصري وبسيط.")
with col_btn:
    st.write("")
    if st.button("🔄 تحديث الأسعار الآن"):
        st.rerun()

st.divider()

tab1, tab2, tab3 = st.tabs([
    "💼 محفظتي",
    "🔍 تحليل سهم",
    "🔥 أسهم مضاربية"
])

# ================= التبويب الأول: المحفظة =================
with tab1:
    # إضافة سهم جديد
    with st.expander("➕ إضافة سهم جديد للمحفظة", expanded=False):
        col_a, col_b, col_c, col_d = st.columns([2, 2, 2, 1])
        with col_a:
            new_stock_name = st.text_input("اسم السهم أو رمزه", placeholder="مثال: فوري أو CIB")
        with col_b:
            new_avg_cost = st.number_input("متوسط سعر الشراء (ج)", min_value=0.01, value=10.0, step=0.1)
        with col_c:
            new_qty = st.number_input("الكمية", min_value=1, value=100, step=10)
        with col_d:
            st.write("")
            st.write("")
            if st.button("إضافة"):
                if new_stock_name.strip():
                    resolved = resolve_egx_ticker(new_stock_name)
                    st.session_state.portfolio.append({
                        "name": new_stock_name.strip(),
                        "ticker": resolved,
                        "avg_cost": new_avg_cost,
                        "qty": new_qty
                    })
                    st.success("تمت الإضافة بنجاح!")
                    st.rerun()

    # تعديل بيانات سهم موجود
    if st.session_state.portfolio:
        with st.expander("✏️ تعديل سعر الشراء أو الكمية لسهم", expanded=False):
            stock_names = [s["name"] for s in st.session_state.portfolio]
            selected_to_edit = st.selectbox("اختر السهم لتعديله:", options=stock_names, key="edit_select")
            target_item = next((s for s in st.session_state.portfolio if s["name"] == selected_to_edit), None)
            if target_item:
                col_e1, col_e2, col_e3 = st.columns(3)
                with col_e1:
                    updated_cost = st.number_input("متوسط السعر الجديد", min_value=0.01, value=float(target_item["avg_cost"]), step=0.1)
                with col_e2:
                    updated_qty = st.number_input("الكمية الجديدة", min_value=1, value=int(target_item["qty"]), step=10)
                with col_e3:
                    st.write("")
                    st.write("")
                    if st.button("حفظ التعديل"):
                        target_item["avg_cost"] = updated_cost
                        target_item["qty"] = updated_qty
                        st.success("تم التحديث!")
                        st.rerun()

    if not st.session_state.portfolio:
        st.info("محفظتك فارغة حالياً. أضف أسهمك لبدء المتابعة.")
    else:
        table_data = []
        total_cost = 0.0
        total_current_val = 0.0

        for item in st.session_state.portfolio:
            d = analyze_ticker_data(item["ticker"])
            if d:
                close = d["close"]
                avg_cost = item["avg_cost"]
                qty = item["qty"]
                pos_cost = avg_cost * qty
                pos_val = close * qty
                pnl = pos_val - pos_cost
                pnl_pct = ((close - avg_cost) / avg_cost) * 100
                total_cost += pos_cost
                total_current_val += pos_val
                advice = get_portfolio_advice_short(d, avg_cost)

                table_data.append({
                    "السهم": item["name"],
                    "الرمز": item["ticker"],
                    "الكمية": f"{qty:,}",
                    "متوسط الشراء": f"{avg_cost:.2f} ج",
                    "السعر الحالي": f"{close:.2f} ج",
                    "القيمة": f"{pos_val:,.1f} ج",
                    "الربح / الخسارة": f"{pnl:+,.1f} ج ({pnl_pct:+.2f}%)",
                    "RSI": f"{d['rsi']:.1f}",
                    "النصيحة": advice
                })

        # عرض الجدول بشكل أنيق ومدمج
        df_portfolio = pd.DataFrame(table_data)
        st.dataframe(df_portfolio, use_container_width=True)

        # زر الحذف
        col_del1, col_del2 = st.columns([3, 1])
        with col_del1:
            stock_to_delete = st.selectbox("حذف سهم من المحفظة:", options=[s["name"] for s in st.session_state.portfolio], key="del_box")
        with col_del2:
            st.write("")
            if st.button("حذف السهم"):
                st.session_state.portfolio = [s for s in st.session_state.portfolio if s["name"] != stock_to_delete]
                st.success("تم الحذف!")
                st.rerun()

        # إجمالي المحفظة ببطاقات بارزة تشبه الثندر
        if total_cost > 0:
            st.divider()
            total_pnl = total_current_val - total_cost
            total_pnl_pct = (total_pnl / total_cost) * 100
            
            sc1, sc2, sc3 = st.columns(3)
            sc1.metric("إجمالي المحفظة (التكلفة)", f"{total_cost:,.2f} جنيه")
            sc2.metric("القيمة السوقية الحالية", f"{total_current_val:,.2f} جنيه")
            sc3.metric("صافي الربح / الخسارة الإجمالي", f"{total_pnl:+,.2f} ج", f"{total_pnl_pct:+.2f}%")

# ================= التبويب الثاني: التحليل الفردي =================
with tab2:
    st.subheader("🔍 البحث والتحليل الفني والمالي للسهم")
    user_input = st.text_input("ابحث عن اسم السهم أو رمزه (مثال: التجاري، فوري، عز):", "التجاري الدولي")
    if st.button("بدء التحليل الفوري"):
        ticker = resolve_egx_ticker(user_input)
        d = analyze_ticker_data(ticker)
        if d:
            st.success(f"الرمز المكتشف: `{ticker}`")
            m1, m2, m3 = st.columns(3)
            m1.metric("السعر الحالي", f"{d['close']:.2f} ج", f"{d['chg']:+.2f}%")
            m2.metric("مؤشر RSI", f"{d['rsi']:.1f}")
            m3.metric("مضاعف الربحية P/E", f"{d['pe']}")

            st.info(
                f"🎯 **خطة التداول المقترحة:**\n\n"
                f"• **منطقة الدخول المناسبة:** `{d['buy']:.2f} ج`\n\n"
                f"• **هدف البيع الأول (R1):** `{d['target']:.2f} ج` (ربح مستهدف: `+{d['prof']:.2f}%`)\n\n"
                f"• **وقف الخسارة الآمن:** `{d['stop']:.2f} ج`"
            )
        else:
            st.error("تعذر جلب بيانات السهم، تأكد من صحة الاسم.")

# ================= التبويب الثالث: رادار المضاربة =================
with tab3:
    st.subheader("🔥 رادار أفضل 5 أسهم مضاربية نشطة")
    TOP_5 = [
        {"name": "فوري لتكنولوجيا البنوك", "ticker": "FWRY.CA"},
        {"name": "بالم هيلز للتعمير", "ticker": "PHDC.CA"},
        {"name": "مجموعة طلعت مصطفى", "ticker": "TMGH.CA"},
        {"name": "عامر جروب القابضة", "ticker": "AMER.CA"},
        {"name": "الصعيد العامة للمقاولات", "ticker": "UEGC.CA"}
    ]
    
    for item in TOP_5:
        d = analyze_ticker_data(item["ticker"])
        if d:
            with st.container(border=True):
                c_n, c_p, c_t, c_s = st.columns([2, 1, 1, 1])
                c_n.write(f"**{item['name']}** (`{item['ticker']}`)")
                c_p.metric("السعر", f"{d['close']:.2f} ج", f"{d['chg']:+.2f}%")
                c_t.metric("الهدف (R1)", f"{d['target']:.2f} ج")
                c_s.metric("وقف الخسارة", f"{d['stop']:.2f} ج")
