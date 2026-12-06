import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="محلل البورصة المصرية وإدارة المحفظة (EGX)", layout="wide")

# قاموس الأسهم المصرية الشامل
EGX_STOCKS = {
    "التجاري الدولي": "COMI.CA", "cib": "COMI.CA", "comi": "COMI.CA",
    "فوري": "FWRY.CA", "fawry": "FWRY.CA", "fwry": "FWRY.CA",
    "حديد عز": "ESRS.CA", "ezz": "ESRS.CA", "esrs": "ESRS.CA",
    "طلعت مصطفى": "TMGH.CA", "tmgh": "TMGH.CA",
    "هيرميس": "HRHO.CA", "hrho": "HRHO.CA",
    "بلتون": "BTFH.CA", "btfh": "BTFH.CA",
    "القلعة": "CCAP.CA", "ccap": "CCAP.CA",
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
        if clean in name:
            return symbol
    return f"{clean.upper()}.CA"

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
    reasons = []
    if close > sma_20:
        score += 1
        reasons.append("السعر أعلى المتوسط المتحرك 20 يوم (زخم إيجابي).")
    else:
        score -= 1
        reasons.append("السعر أسفل المتوسط المتحرك 20 يوم (ضغط بيعي).")

    if sma_20 > sma_50:
        score += 1
        reasons.append("المتوسطات المتحركة تدعم الاتجاه الصاعد العام.")
    else:
        score -= 1
        reasons.append("اتجاه عرضي أو تصحيحي على المدى المتوسط.")

    if 40 <= rsi <= 65:
        score += 1
        reasons.append(f"مؤشر RSI ({rsi:.1f}) في منطقة صعود صحية.")
    elif rsi > 70:
        score -= 1
        reasons.append(f"تشبع شرائي على RSI ({rsi:.1f}) — احتمال جني أرباح.")
    elif rsi < 30:
        score += 1
        reasons.append(f"تشبع بيعي على RSI ({rsi:.1f}) — فرصة ارتداد قريبة.")

    return {
        "ticker": ticker, "close": close, "chg": chg, "rsi": rsi,
        "sma_20": sma_20, "sma_50": sma_50,
        "pivot": pivot, "r1": r1, "r2": r2, "s1": s1, "s2": s2,
        "buy": buy, "target": target, "stop": stop, "prof": prof,
        "score": score, "reasons": reasons,
        "pe": info.get('trailingPE', 'غير متوفر'),
        "eps": info.get('trailingEps', 'غير متوفر')
    }

def generate_portfolio_advice(data: dict, avg_cost: float):
    close = data["close"]
    rsi = data["rsi"]
    r1 = data["r1"]
    s1 = data["s1"]
    s2 = data["s2"]
    score = data["score"]
    pnl_pct = ((close - avg_cost) / avg_cost) * 100

    if close >= r1 * 0.99 and pnl_pct >= 5:
        return "💰 بيع / جني أرباح جزئي", "success", (
            f"السهم حقق ربحاً جيداً (+{pnl_pct:.1f}%) واقترب من المقاومة الأولى ({r1:.2f} ج). "
            "يُنصح بجني جزء من الأرباح وتأمين الباقي برفع وقف الخسارة."
        )
    if rsi > 72 and pnl_pct > 0:
        return "💰 بيع / جني أرباح (تشبع شرائي)", "warning", (
            f"مؤشر RSI وصل إلى منطقة تشبع شرائي مرتفعة ({rsi:.1f}) مع وجود ربح (+{pnl_pct:.1f}%). "
            "احتمال حدوث تهدئة أو تصحيح قريب؛ البيع الجزئي خيار حكيم."
        )
    if close < s2:
        return "🚨 خروج / تفعيل وقف الخسارة", "error", (
            f"السعر ({close:.2f} ج) كسر الدعم الثاني الرئيسي ({s2:.2f} ج) في اتجاه هابط. "
            "يُنصح بتخفيف المراكز أو تفعيل وقف الخسارة لحماية رأس المال."
        )
    if close <= s1 * 1.015 and close >= s2 and score >= 1:
        return "🟢 شراء المزيد (تعزيز عند الدعم)", "info", (
            f"السهم يرتكز حالياً قرب منطقة دعم قوية ({s1:.2f} ج) مع زخم فني إيجابي. "
            "مناسب لزيادة الكمية (التعزيز) لاستهداف المقاومة القادمة."
        )
    if rsi < 30 and close > s2 and pnl_pct < -5:
        return "🟢 شراء المزيد (تبريد من منطقة تشبع بيعي)", "info", (
            f"السهم في منطقة تشبع بيعي حاد (RSI: {rsi:.1f}) ويتماسك فوق الدعم الثاني ({s2:.2f} ج). "
            "يمكن شراء دفعة إضافية لتقليل متوسط التكلفة ({avg_cost:.2f} ج) قبل الارتداد."
        )
    return "🟡 احتفاظ (Hold)", "secondary", (
        f"السهم يتحرك في نطاق آمن بين الدعم ({s1:.2f} ج) والمقاومة ({r1:.2f} ج) "
        f"بصافي عائد ({pnl_pct:+.1f}%). احتفظ بالسهم مع الالتزام بوقف الخسارة عند {data['stop']:.2f} ج."
    )

if "portfolio" not in st.session_state:
    st.session_state.portfolio = [
        {"name": "كريست مارك", "ticker": "CRST.CA", "avg_cost": 0.45, "qty": 10000},
        {"name": "أوراسكوم للإنشاء", "ticker": "ORAS.CA", "avg_cost": 265.0, "qty": 50},
        {"name": "جولدين تكس", "ticker": "GTWL.CA", "avg_cost": 28.5, "qty": 500},
    ]

st.title("🇪🇬 محلل البورصة المصرية وإدارة المحفظة (EGX)")

tab1, tab2, tab3 = st.tabs([
    "💼 محفظتي الاستثمارية",
    "🔍 تحليل سهم محدد",
    "🔥 أفضل 5 أسهم مضاربية"
])

with tab1:
    st.subheader("💼 إدارة وتحليل أسهم محفظتك الخاصة")
    with st.expander("➕ إضافة سهم جديد إلى محفظتي", expanded=False):
        col_a, col_b, col_c, col_d = st.columns([2, 2, 2, 1])
        with col_a:
            new_stock_name = st.text_input("اسم السهم أو رمزه", placeholder="مثال: فوري أو FWRY")
        with col_b:
            new_avg_cost = st.number_input("متوسط سعر الشراء (جنيه)", min_value=0.01, value=10.0, step=0.1)
        with col_c:
            new_qty = st.number_input("الكمية (عدد الأسهم)", min_value=1, value=100, step=10)
        with col_d:
            st.write("")
            st.write("")
            if st.button("إضافة للمحفظة"):
                if new_stock_name.strip():
                    resolved = resolve_egx_ticker(new_stock_name)
                    st.session_state.portfolio.append({
                        "name": new_stock_name.strip(),
                        "ticker": resolved,
                        "avg_cost": new_avg_cost,
                        "qty": new_qty
                    })
                    st.success(f"تمت إضافة {new_stock_name} ({resolved}) بنجاح!")
                    st.rerun()

    if not st.session_state.portfolio:
        st.info("محفظتك فارغة حالياً. استخدم زر (إضافة سهم جديد) أعلاه لإضافة أسهمك.")
    else:
        if st.button("🔄 تحديث وتحليل جميع أسهم المحفظة الآن", type="primary"):
            st.session_state.analyze_portfolio_trigger = True

        total_cost = 0.0
        total_current_val = 0.0

        for idx, item in enumerate(st.session_state.portfolio):
            with st.container(border=True):
                h_col1, h_col2 = st.columns([5, 1])
                with h_col1:
                    st.markdown(f"### 📌 {item['name']} (`{item['ticker']}`)")
                with h_col2:
                    if st.button("🗑️ حذف", key=f"del_{idx}"):
                        st.session_state.portfolio.pop(idx)
                        st.rerun()

                d = analyze_ticker_data(item["ticker"])
                if d:
                    close = d["close"]
                    avg_cost = item["avg_cost"]
                    qty = item["qty"]

                    position_cost = avg_cost * qty
                    position_val = close * qty
                    pnl_egp = position_val - position_cost
                    pnl_pct = ((close - avg_cost) / avg_cost) * 100

                    total_cost += position_cost
                    total_current_val += position_val

                    m1, m2, m3, m4 = st.columns(4)
                    m1.metric("متوسط شرائك", f"{avg_cost:.2f} ج", f"الكمية: {qty:,}")
                    m2.metric("السعر الحالي", f"{close:.2f} ج", f"{d['chg']:+.2f}% اليوم")
                    m3.metric("الربح / الخسارة", f"{pnl_egp:+,.1f} ج", f"{pnl_pct:+.2f}%")
                    m4.metric("مؤشر RSI (14)", f"{d['rsi']:.1f}", f"P/E: {d['pe']}")

                    st.write(
                        f"🛡️ **الدعوم:** S1: `{d['s1']:.2f}` | S2: `{d['s2']:.2f}`   —   "
                        f"🚧 **المقاومات:** R1: `{d['r1']:.2f}` | R2: `{d['r2']:.2f}`   —   "
                        f"🎯 **نقطة تعزيز مقترحة:** `{d['buy']:.2f}` | **هدف خروج:** `{d['target']:.2f}`"
                    )

                    decision_title, box_type, decision_text = generate_portfolio_advice(d, avg_cost)
                    if box_type == "success":
                        st.success(f"**القرار المقترح: {decision_title}**\n\n{decision_text}")
                    elif box_type == "info":
                        st.info(f"**القرار المقترح: {decision_title}**\n\n{decision_text}")
                    elif box_type == "warning":
                        st.warning(f"**القرار المقترح: {decision_title}**\n\n{decision_text}")
                    elif box_type == "error":
                        st.error(f"**القرار المقترح: {decision_title}**\n\n{decision_text}")
                    else:
                        st.info(f"**القرار المقترح: {decision_title}**\n\n{decision_text}")
                else:
                    st.warning(f"تعذر جلب بيانات السهم ({item['ticker']}) حالياً من البورصة.")

        if total_cost > 0:
            st.divider()
            st.subheader("📊 ملخص الأداء الإجمالي للمحفظة")
            total_pnl = total_current_val - total_cost
            total_pnl_pct = (total_pnl / total_cost) * 100
            sc1, sc2, sc3 = st.columns(3)
            sc1.metric("إجمالي تكلفة الشراء", f"{total_cost:,.2f} جنيه")
            sc2.metric("القيمة السوقية الحالية", f"{total_current_val:,.2f} جنيه")
            sc3.metric("صافي ربح / خسارة المحفظة", f"{total_pnl:+,.2f} جنيه", f"{total_pnl_pct:+.2f}%")

with tab2:
    st.subheader("ادرس أي سهم في البورصة المصرية")
    user_input = st.text_input("اكتب اسم السهم بالعربي أو رمزه (مثال: التجاري الدولي، فوري، COMI):", "التجاري الدولي")

    if st.button("تحليل السهم وتوقع الاتجاه"):
        ticker = resolve_egx_ticker(user_input)
        with st.spinner("جاري جلب بيانات السهم وحساب المؤشرات..."):
            try:
                data = analyze_ticker_data(ticker)
                if not data:
                    st.error(f"❌ لم يتم العثور على بيانات للسهم ({ticker}). تأكد من صحة الاسم.")
                else:
                    if data["score"] >= 2:
                        st.success("### توقع الاتجاه المستقبلي: 🚀 فرصة قوية للصعود (اتجاه صاعد)")
                    elif data["score"] in [0, 1]:
                        st.info("### توقع الاتجاه المستقبلي: ⚖️ حركة عرضية مرتقبة (تذبذب / مراقبة)")
                    else:
                        st.warning("### توقع الاتجاه المستقبلي: ⚠️ احتمال حدوث تصحيح هبوطي (حذر)")

                    with st.expander("🔍 تفاصيل وأسباب هذا التوقع"):
                        for r in data["reasons"]:
                            st.write(f"- {r}")

                    c1, c2, c3 = st.columns(3)
                    c1.metric("السعر الحالي", f"{data['close']:.2f} جنيه", f"{data['chg']:+.2f}%")
                    c2.metric("مؤشر RSI (14)", f"{data['rsi']:.1f}")
                    c3.metric("نقطة الارتكاز", f"{data['pivot']:.2f}")

                    st.subheader("🎯 خطة التداول ونسبة الربح المتوقعة")
                    st.info(
                        f"• **منطقة الشراء المقترحة:** {data['buy']:.2f} جنيه\n\n"
                        f"• **هدف البيع الأول (R1):** {data['target']:.2f} جنيه (ربح متوقع: **+{data['prof']:.2f}%**)\n\n"
                        f"• **وقف الخسارة الآمن:** {data['stop']:.2f} جنيه"
                    )

                    col_sr, col_fin = st.columns(2)
                    with col_sr:
                        st.subheader("🛡️ الدعوم والمقاومات")
                        st.write(f"- مقاومة ثانية (R2): **{data['r2']:.2f}**")
                        st.write(f"- مقاومة أولى (R1): **{data['r1']:.2f}**")
                        st.write(f"- دعم أول (S1): **{data['s1']:.2f}**")
                        st.write(f"- دعم ثاني (S2): **{data['s2']:.2f}**")
                    with col_fin:
                        st.subheader("📌 البيانات المالية")
                        st.write(f"- مضاعف الربحية (P/E): **{data['pe']}**")
                        st.write(f"- ربحية السهم (EPS): **{data['eps']}**")

            except Exception as ex:
                st.error(f"حدث خطأ: {ex}")

with tab3:
    st.subheader("🔥 رادار أفضل 5 أسهم مضاربية نشطة في البورصة المصرية")
    st.write("يتم تحديث الأرقام ونقاط الدخول والأهداف لحظياً بناءً على بيانات السوق الحالية:")

    TOP_5_SPECULATIVE = [
        {"name": "فوري لتكنولوجيا البنوك", "ticker": "FWRY.CA", "note": "نمو تشغيلي قوي وسيولة مضاربية عالية في قطاع المدفوعات."},
        {"name": "بالم هيلز للتعمير", "ticker": "PHDC.CA", "note": "مبيعات قياسية ومضاعف ربحية جاذب مع ارتدادات متكررة من الدعوم."},
        {"name": "مجموعة طلعت مصطفى", "ticker": "TMGH.CA", "note": "ملاءة مالية قوية وحركة سعرية نشطة تحمي من التذبذبات العنيفة."},
        {"name": "عامر جروب القابضة", "ticker": "AMER.CA", "note": "سهم مضاربي نشط بأحجام تداول مليونية ونسب تذبذب سريعة."},
        {"name": "الصعيد العامة للمقاولات", "ticker": "UEGC.CA", "note": "تقييم مالي مستقر مقارنة بسعره السوقي مع فرص ارتداد سريعة."}
    ]

    if st.button("🔄 تحديث قائمة أفضل 5 أسهم الآن"):
        with st.spinner("جاري فحص وتحديث بيانات الأسهم الخمسة من البورصة..."):
            for item in TOP_5_SPECULATIVE:
                d = analyze_ticker_data(item["ticker"])
                if d:
                    with st.container(border=True):
                        st.markdown(f"### 📌 {item['name']} (`{item['ticker']}`)")
                        st.caption(f"💡 **الرؤية المالية والفنية:** {item['note']}")
                        
                        m1, m2, m3, m4 = st.columns(4)
                        m1.metric("السعر الحالي", f"{d['close']:.2f} ج", f"{d['chg']:+.2f}%")
                        m2.metric("🟢 نقطة الدخول", f"{d['buy']:.2f} ج")
                        m3.metric("🎯 الهدف (الربح)", f"{d['target']:.2f} ج", f"+{d['prof']:.2f}%")
                        m4.metric("🔴 وقف الخسارة", f"{d['stop']:.2f} ج")

                        st.write(f"🛡️ **الدعوم:** S1: `{d['s1']:.2f}` | S2: `{d['s2']:.2f}`   —   🚧 **المقاومات:** R1: `{d['r1']:.2f}` | R2: `{d['r2']:.2f}`")
                else:
                    st.warning(f"تعذر تحديث بيانات {item['name']} حالياً.")
