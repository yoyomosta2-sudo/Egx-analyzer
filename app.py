import streamlit as st
import yfinance as yf

# إعداد الصفحة
st.set_page_config(
    page_title="EGX Analyzer",
    page_icon="📈",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# دالة لتنسيق الأرقام بدون علامة عشرية أو أصفار زائدة إذا كانت القيمة صحيحة
def format_price(value):
    try:
        val = float(value)
        if val.is_integer():
            return f"{int(val):,}"
        else:
            return f"{val:,.2f}"
    except:
        return str(value)

# تهيئة بيانات المحفظة والسيولة في الجلسة
if 'total_deposits' not in st.session_state:
    st.session_state.total_deposits = 50000.00
if 'total_withdrawals' not in st.session_state:
    st.session_state.total_withdrawals = 6000.00
if 'edit_funds_mode' not in st.session_state:
    st.session_state.edit_funds_mode = False
if 'add_stock_mode' not in st.session_state:
    st.session_state.add_stock_mode = False
if 'active_popup' not in st.session_state:
    st.session_state.active_popup = {}
if 'selected_analysis_symbol' not in st.session_state:
    st.session_state.selected_analysis_symbol = None

# قاعدة البيانات الشاملة الموسعة لأسهم البورصة المصرية
if 'egx_market_database' not in st.session_state:
    st.session_state.egx_market_database = {
        "COMI": {"name_ar": "البنك التجاري الدولي - مصر", "name_en": "Commercial International Bank", "ticker": "COMI.CA", "default_price": 78.50, "support": "76.50 ج.م", "resist": "81.00 ج.م", "entry": "77.00 - 78.00 ج.م", "exit": "80.50 ج.م", "stop_loss": "74.80 ج.م", "technical_view": "إيجابي قوي على المدى المتوسط، يدعمه أحجام تداول مؤسسية عالية.", "financial_view": "نتائج أعمال قوية مع نمو قياسي في صافي الأرباح وعوائد توزيعات نقدية ممتازة وخالية من الديون الهيكلية العالية."},
        "EAST": {"name_ar": "الشرقية - إيسترن كومباني", "name_en": "Eastern Company", "ticker": "EAST.CA", "default_price": 24.10, "support": "23.50 ج.م", "resist": "25.20 ج.م", "entry": "23.80 ج.م", "exit": "25.00 ج.م", "stop_loss": "23.20 ج.م", "technical_view": "حركة عرضية تميل للهدوء واستقرار التدفقات النقدية.", "financial_view": "تدفقات نقدية مستقرة للغاية، مركز مالى قوي وربحية تشغيلية ثابتة."},
        "FWRY": {"name_ar": "فوري لتكنولوجيا البنوك والمدفوعات", "name_en": "Fawry Banking & Payment Technology", "ticker": "FWRY.CA", "default_price": 7.25, "support": "7.00 ج.م", "resist": "7.50 ج.م", "entry": "7.10 ج.م", "exit": "7.45 ج.م", "stop_loss": "6.85 ج.م", "technical_view": "اتجاه صاعد ملحوظ مع نمو قوي في قطاع التكنولوجيا المالية.", "financial_view": "نمو متسارع في حجم المعاملات الإلكترونية والإيرادات التشغيلية مع توسع جغرافي."},
        "PHDC": {"name_ar": "بالم هيلز للإعمار", "name_en": "Palm Hills Developments", "ticker": "PHDC.CA", "default_price": 6.40, "support": "6.20 ج.م", "resist": "6.80 ج.م", "entry": "6.30 ج.م", "exit": "6.75 ج.م", "stop_loss": "6.10 ج.م", "technical_view": "سيولة عالية وعزم إيجابي ممتاز مدعوم بمبيعات العقارات.", "financial_view": "مبيعات تعاقدية قياسية، انخفاض في صافي الدين وموقف سيولة قوي للمشروعات القائمة."},
        "HELI": {"name_ar": "مصر للأسكان والتعمير", "name_en": "Heliopolis Housing & Development", "ticker": "HELI.CA", "default_price": 8.15, "support": "7.90 ج.م", "resist": "8.60 ج.م", "entry": "8.00 ج.م", "exit": "8.50 ج.م", "stop_loss": "7.80 ج.م", "technical_view": "اختراق ناجح لمستويات المقاومة الرئيسية مع تداولات نشطة.", "financial_view": "عوائد مرتفعة من بيع الأراضي وشراكات استثمارية عقارية كبرى ناجحة."},
        "OCDI": {"name_ar": "أوراسكوم للتنمية مصر (سوديك)", "name_en": "Orascom Development Egypt", "ticker": "OCDI.CA", "default_price": 52.00, "support": "50.50 ج.م", "resist": "55.00 ج.م", "entry": "51.50 ج.م", "exit": "54.50 ج.م", "stop_loss": "49.80 ج.م", "technical_view": "أداء مستقر وعمليات شراء مؤسسي قوية على السهم.", "financial_view": "محفظة مشروعات متكاملة في الغرب والشرق والساحل الشمالي، إيرادات دولارية جيدة."},
        "ADIB": {"name_ar": "مصرف أبوظبي الإسلامي - مصر", "name_en": "Abu Dhabi Islamic Bank Egypt", "ticker": "ADIB.CA", "default_price": 40.50, "support": "39.00 ج.م", "resist": "42.50 ج.م", "entry": "40.00 ج.م", "exit": "42.00 ج.م", "stop_loss": "38.50 ج.م", "technical_view": "أداء قوي واتجاه صاعد مدعوم بنتائج أعمال قياسية.", "financial_view": "نمو كبير في محفظة التجزئة والشركات، ومعدلات كفاية رأس مال قوية جداً."},
        "TMGH": {"name_ar": "مجموعة طلعت مصطفى القابضة", "name_en": "Talaat Moustafa Group Holding", "ticker": "TMGH.CA", "default_price": 60.00, "support": "58.00 ج.م", "resist": "64.00 ج.م", "entry": "59.00 ج.م", "exit": "63.00 ج.م", "stop_loss": "56.50 ج.م", "technical_view": "اتجاه صاعد طويل الأجل بفضل المشروعات الكبرى.", "financial_view": "عوائد متكررة ضخمة من الأصول الفندقية والمشروعات العمرانية المتكاملة (مثل مدينتي وبنانا)."},
        "SWDY": {"name_ar": "السويدى اليكتريك", "name_en": "Elsewedy Electric", "ticker": "SWDY.CA", "default_price": 45.00, "support": "43.50 ج.م", "resist": "48.00 ج.م", "entry": "44.20 ج.م", "exit": "47.50 ج.م", "stop_loss": "42.00 ج.م", "technical_view": "زخم إيجابي قوي مستفيداً من توسعات قطاع الصادرات.", "financial_view": "نمو قوي في قطاع الكابلات والصناعات الكهربائية مع إيرادات تصديرية بالعملة الصعبة."},
        "ETEL": {"name_ar": "المصرية للاتصالات (وي)", "name_en": "Telecom Egypt", "ticker": "ETEL.CA", "default_price": 38.00, "support": "36.50 ج.م", "resist": "40.50 ج.م", "entry": "37.20 ج.م", "exit": "39.80 ج.م", "stop_loss": "35.80 ج.م", "technical_view": "أداء دفاعي مستقر وعوائد توزيعات أرباح جيدة.", "financial_view": "حصص توزيعات أرباح قوية من الاستثمارات العابرة للبحار وقطاع المحمول والبيانات."},
        "ABUK": {"name_ar": "أبو قير للأسمدة والصناعات الكيماوية", "name_en": "Abu Qir Fertilizers", "ticker": "ABUK.CA", "default_price": 72.00, "support": "69.00 ج.م", "resist": "76.00 ج.م", "entry": "70.50 ج.م", "exit": "75.00 ج.م", "stop_loss": "67.50 ج.م", "technical_view": "حركة صاعدة مرتبطة بأسعار التصدير العالمية للأسمدة.", "financial_view": "توزيعات أرباح نقدية تاريخية ممتازة وعوائد دولارية قوية من التصدير."},
        "SKPC": {"name_ar": "سيدي كرير للبتروكيماويات (سيدبك)", "name_en": "Sidi Kerir Petrochemicals", "ticker": "SKPC.CA", "default_price": 30.50, "support": "29.20 ج.م", "resist": "32.80 ج.م", "entry": "29.80 ج.م", "exit": "32.20 ج.م", "stop_loss": "28.50 ج.م", "technical_view": "تداولات عرضية تميل للصعود مع اختبار مقاومات هامة.", "financial_view": "سيولة نقدية قوية وموقف مالي متين بلا ديون جوهرية مؤثرة."}
    }

@st.cache_data(ttl=60, show_spinner=False)
def fetch_live_stock_details(ticker_symbol, default_price):
    try:
        ticker = yf.Ticker(ticker_symbol)
        todays_data = ticker.history(period="1d")
        if not todays_data.empty:
            curr = float(todays_data['Close'].iloc[-1])
            opn = float(todays_data['Open'].iloc[-1])
            high = float(todays_data['High'].iloc[-1])
            low = float(todays_data['Low'].iloc[-1])
            return curr, opn, high, low
    except Exception:
        pass
    return default_price, default_price, default_price, default_price

def fetch_live_price(symbol):
    stock_data = st.session_state.egx_market_database.get(symbol)
    if not stock_data:
        return 10.0
    c, _, _, _ = fetch_live_stock_details(stock_data["ticker"], stock_data["default_price"])
    return c

# قائمة الأسهم الافتراضية المملوكة في المحفظة
if 'my_portfolio' not in st.session_state:
    st.session_state.my_portfolio = [
        {
            "symbol": "COMI", 
            "name": "البنك التجاري الدولي - مصر", 
            "shares": 150, 
            "avg_price": 75.00,
            "recommendation": "شراء (Buy)",
            "technical_view": "إيجابي قوي على المدى المتوسط، يدعمه أحجام تداول عالية وربحية ممتازة.",
            "support": "76.50 ج.م",
            "resist": "81.00 ج.م",
            "entry": "77.00 - 78.00 ج.م",
            "exit": "80.50 ج.م",
            "stop_loss": "74.80 ج.م"
        },
        {
            "symbol": "EAST", 
            "name": "الشرقية - إيسترن كومباني", 
            "shares": 300, 
            "avg_price": 24.80,
            "recommendation": "احتفاظ (Hold)",
            "technical_view": "حركة عرضية تميل للهدوء، ينصح بالاحتفاظ لحين اختراق المقاومة.",
            "support": "23.50 ج.م",
            "resist": "25.20 ج.م",
            "entry": "23.80 ج.م",
            "exit": "25.00 ج.م",
            "stop_loss": "23.20 ج.م"
        }
    ]

# تحديث الأسعار اللحظية
for stock in st.session_state.my_portfolio:
    sym = stock.get('symbol', '')
    if not sym:
        continue
    if sym not in st.session_state.egx_market_database:
        st.session_state.egx_market_database[sym] = {
            "name_ar": stock.get('name', sym),
            "name_en": f"{sym} Stock",
            "ticker": f"{sym}.CA",
            "default_price": stock.get('avg_price', 10.0),
            "support": "غير متوفر", "resist": "غير متوفر", "entry": "غير متوفر", "exit": "غير متوفر", "stop_loss": "غير متوفر",
            "technical_view": "متابعة مستمرة.", "financial_view": "موقف مالي مستقر."
        }
    stock['price'] = fetch_live_price(sym)

# تطبيق تصميم وألوان تطبيق ثاندر الداكن
st.markdown("""
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
    <style>
        html, body, [class*="css"] {
            font-family: 'Cairo', sans-serif !important;
            background-color: #121212 !important;
            color: #FFFFFF !important;
        }
        .header-container {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
        }
        .app-branding h4 {
            font-size: 12px;
            color: #00E676;
            font-weight: 700;
            margin: 0;
            text-transform: uppercase;
        }
        .app-branding h2 {
            font-size: 20px;
            font-weight: 800;
            margin: 0;
            letter-spacing: -0.5px;
        }
        .profile-icon {
            width: 38px;
            height: 38px;
            background-color: #1E1E1E;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #00E676;
            font-weight: bold;
            font-size: 14px;
            border: 1px solid #2C2C2C;
            text-align: center;
            line-height: 38px;
        }
        .portfolio-card {
            background: linear-gradient(135deg, #1A1D24 0%, #14161B 100%);
            border: 1px solid #272B33;
            border-radius: 20px;
            padding: 20px;
            margin-bottom: 20px;
        }
        .portfolio-label {
            font-size: 13px;
            color: #9DA3AE;
            margin-bottom: 4px;
        }
        .portfolio-balance {
            font-size: 28px;
            font-weight: 800;
            margin-bottom: 8px;
            letter-spacing: -0.5px;
        }
        .portfolio-profit {
            display: inline-flex;
            align-items: center;
            background-color: rgba(0, 230, 118, 0.12);
            color: #00E676;
            padding: 4px 10px;
            border-radius: 8px;
            font-size: 12px;
            font-weight: 700;
        }
        .stats-row {
            background-color: #181A20;
            border: 1px solid #22252A;
            border-radius: 14px;
            padding: 14px 18px;
            margin-bottom: 16px;
        }
        .stat-box h5 {
            font-size: 11px;
            color: #9DA3AE;
            margin: 0 0 4px 0;
            font-weight: 600;
        }
        .stat-box h4 {
            font-size: 15px;
            font-weight: 700;
            margin: 0;
            color: #FFFFFF;
        }
        .stock-box-container {
            background-color: #181A20;
            border: 1px solid #272B33;
            border-radius: 16px;
            padding: 14px;
            margin-bottom: 12px;
        }
        .stButton button {
            background-color: #1F242D !important;
            color: #FFFFFF !important;
            border: 1px solid #2F3643 !important;
            border-radius: 10px !important;
            font-weight: 700 !important;
            font-family: 'Cairo', sans-serif !important;
            transition: all 0.2s ease;
        }
        .stButton button:hover {
            border-color: #00E676 !important;
            color: #00E676 !important;
        }
        .row-widget.stRadio > div {
            flex-direction: row;
            justify-content: space-around;
            background-color: #16181D;
            border-top: 1px solid #22252A;
            position: fixed;
            bottom: 0;
            right: 0;
            left: 0;
            padding: 10px 0;
            z-index: 999;
            margin: 0 auto;
            max-width: 480px;
        }
        .row-widget.stRadio label {
            font-size: 22px !important;
            cursor: pointer;
            text-align: center;
            display: block;
        }
        .row-widget.stRadio label div[data-testid="stMarkdownContainer"] p {
            font-size: 22px;
            line-height: 1;
        }
    </style>
""", unsafe_allow_html=True)

# الهيدر العلوي الثابت
st.markdown("""
    <div class="header-container">
        <div class="app-branding">
            <h4>منصة التحليل والاستثمار</h4>
            <h2>EGX Analyzer</h2>
        </div>
        <div class="profile-icon">MA</div>
    </div>
""", unsafe_allow_html=True)

# شريط التنقل السفلي بالرموز فقط
selected_tab = st.radio(
    "التنقل", 
    ["💼", "📊", "⚡"], 
    label_visibility="collapsed",
    horizontal=True
)

st.markdown("<div style='margin-bottom: 10px;'></div>", unsafe_allow_html=True)

# ==========================================
# 1. قائمة المحفظة (💼)
# ==========================================
if selected_tab == "💼":
    
    st.markdown("""
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
            <span style="font-size: 12px; color: #9DA3AE; font-weight: 600;">بيانات السيولة والإيداعات (تحديث تلقائي مباشر)</span>
        </div>
    """, unsafe_allow_html=True)
    
    col_stat_main, col_edit_btn = st.columns([5, 1])
    with col_stat_main:
        st.markdown(f"""
            <div class="stats-row" style="margin-bottom: 0;">
                <div style="display: flex; justify-content: space-between;">
                    <div class="stat-box">
                        <h5>إجمالي الإيداعات</h5>
                        <h4>{format_price(st.session_state.total_deposits)} ج.م</h4>
                    </div>
                    <div class="stat-box" style="text-align: left;">
                        <h5>إجمالي السحب</h5>
                        <h4>{format_price(st.session_state.total_withdrawals)} ج.م</h4>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    with col_edit_btn:
        st.markdown("<div style='margin-top: 6px;'></div>", unsafe_allow_html=True)
        if st.button("✏️", key="edit_funds_icon_btn", help="تعديل قيم الإيداعات والسحب", use_container_width=True):
            st.session_state.edit_funds_mode = not st.session_state.edit_funds_mode

    st.markdown("<div style='margin-bottom: 10px;'></div>", unsafe_allow_html=True)

    if st.session_state.edit_funds_mode:
        with st.form("edit_funds_form"):
            st.markdown("<h4 style='font-size: 14px; color: #00E676; margin-bottom: 10px;'>✏️ تعديل الإيداعات والسحب</h4>", unsafe_allow_html=True)
            new_deposits = st.number_input("إجمالي الإيداعات (ج.م)", value=float(st.session_state.total_deposits), step=1000.0)
            new_withdrawals = st.number_input("إجمالي السحب (ج.م)", value=float(st.session_state.total_withdrawals), step=1000.0)
            
            c1, c2 = st.columns(2)
            with c1:
                if st.form_submit_button("💾 حفظ", use_container_width=True):
                    st.session_state.total_deposits = new_deposits
                    st.session_state.total_withdrawals = new_withdrawals
                    st.session_state.edit_funds_mode = False
                    st.rerun()
            with c2:
                if st.form_submit_button("❌ إلغاء", use_container_width=True):
                    st.session_state.edit_funds_mode = False
                    st.rerun()

    original_net_capital = st.session_state.total_deposits - st.session_state.total_withdrawals
    current_stocks_value = sum(item["shares"] * item["price"] for item in st.session_state.my_portfolio)
    available_cash = original_net_capital - current_stocks_value
    cash_color = "#00E676" if available_cash >= 0 else "#FF5252"

    st.markdown(f"""
        <div class="portfolio-card">
            <div class="portfolio-label">القيمة الفعلية للأسهم (بالسعر اللحظي)</div>
            <div class="portfolio-balance">{format_price(current_stocks_value)} ج.م</div>
            <div style="font-size: 13px; color: #9DA3AE; margin-bottom: 10px;">
                القيمة الأصلية لرأس المال: <b style="color: #FFFFFF;">{format_price(original_net_capital)} ج.م</b>
            </div>
            <div class="portfolio-profit" style="color: {cash_color}; background-color: rgba({ '0, 230, 118' if available_cash >= 0 else '255, 82, 82' }, 0.12);">
                💰 الكاش المتاح (القيمة الأصلية - القيمة الفعلية): {format_price(available_cash)} ج.م
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<h3 style='font-size: 16px; font-weight: 700; margin-top: 15px; margin-bottom: 8px;'>الأسهم المملوكة في المحفظة</h3>", unsafe_allow_html=True)
    
    if not st.session_state.my_portfolio:
        st.info("لا توجد أسهم حالياً في المحفظة.")
    
    for idx, stock in enumerate(list(st.session_state.my_portfolio)):
        symbol = stock['symbol']
        shares = stock['shares']
        avg_price = stock['avg_price']
        current_price = fetch_live_price(symbol)
        stock['price'] = current_price
        
        total_buy_value = shares * avg_price
        current_market_value = shares * current_price
        pnl_amount = current_market_value - total_buy_value
        pnl_percentage = (pnl_amount / total_buy_value * 100) if total_buy_value > 0 else 0.0
        
        pnl_color = "#00E676" if pnl_amount >= 0 else "#FF5252"
        pnl_sign = "+" if pnl_amount >= 0 else ""
        
        if symbol not in st.session_state.active_popup:
            st.session_state.active_popup[symbol] = "normal"

        with st.container():
            st.markdown("<div class='stock-box-container'>", unsafe_allow_html=True)
            
            c_title, c_edit, c_del = st.columns([10, 1, 1])
            with c_title:
                if st.button(f"📈 {symbol}  —  {stock['name']}", key=f"stock_box_btn_{symbol}_{idx}", use_container_width=True):
                    if st.session_state.active_popup[symbol] == "analysis":
                        st.session_state.active_popup[symbol] = "normal"
                    else:
                        st.session_state.active_popup[symbol] = "analysis"
                    st.rerun()
            with c_edit:
                if st.button("✏️", key=f"box_edit_{symbol}_{idx}", use_container_width=True):
                    st.session_state.active_popup[symbol] = "edit"
                    st.rerun()
            with c_del:
                if st.button("🗑️", key=f"box_del_{symbol}_{idx}", use_container_width=True):
                    st.session_state.active_popup[symbol] = "delete"
                    st.rerun()

            st.markdown(f"""
                <div style="display: flex; justify-content: space-between; font-size: 13px; margin-top: 10px; margin-bottom: 4px;">
                    <span style="color: #9DA3AE;">السعر الحالي: <b style="color: #00E676;">{format_price(current_price)} ج.م</b></span>
                    <span style="color: #9DA3AE;">العدد: <b style="color: #FFFFFF;">{format_price(shares)}</b></span>
                </div>
                <div style="display: flex; justify-content: space-between; font-size: 13px; border-top: 1px solid #272B33; padding-top: 6px; margin-top: 6px;">
                    <span style="color: #9DA3AE;">الربح / الخسارة اللحظي:</span>
                    <span style="color: {pnl_color}; font-weight: 700;">{pnl_sign}{format_price(pnl_amount)} ج.م ({pnl_sign}{format_price(pnl_percentage)}٪)</span>
                </div>
            """, unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

        if st.session_state.active_popup[symbol] == "analysis":
            st.markdown(f"""
                <div style="background-color: #1A1D24; border: 1px solid #00E676; padding: 16px; border-radius: 14px; margin-bottom: 12px;">
                    <h4 style="color: #00E676; margin: 0 0 8px 0; font-size: 15px;">📊 التحليل الفني: {symbol}</h4>
                    <p style="font-size: 12px; color: #9DA3AE; margin-bottom: 8px;"><b>النظرة:</b> {stock['technical_view']}</p>
                    <div style="display: flex; justify-content: space-between; font-size: 12px; margin-bottom: 4px;">
                        <span style="color: #00E676;"><b>الدعم:</b> {stock['support']}</span>
                        <span style="color: #FF5252;"><b>المقاومة:</b> {stock['resist']}</span>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            if st.button("❌ إغلاق", key=f"close_ana_{symbol}", use_container_width=True):
                st.session_state.active_popup[symbol] = "normal"
                st.rerun()

        elif st.session_state.active_popup[symbol] == "delete":
            if st.button(f"✅ تأكيد حذف {symbol}", key=f"confirm_del_{symbol}", use_container_width=True):
                st.session_state.my_portfolio = [s for s in st.session_state.my_portfolio if s['symbol'] != symbol]
                del st.session_state.active_popup[symbol]
                st.rerun()

        elif st.session_state.active_popup[symbol] == "edit":
            with st.form(key=f"form_popup_edit_{symbol}"):
                ns = st.number_input("عدد الأسهم", value=int(stock['shares']), step=1)
                nap = st.number_input("متوسط السعر", value=float(stock['avg_price']), step=0.05)
                if st.form_submit_button("حفظ التعديل", use_container_width=True):
                    stock['shares'] = int(ns)
                    stock['avg_price'] = float(nap)
                    st.session_state.active_popup[symbol] = "normal"
                    st.rerun()

    if st.button("➕ إضافة سهم جديد إلى المحفظة", use_container_width=True):
        st.session_state.add_stock_mode = not st.session_state.add_stock_mode

    if st.session_state.add_stock_mode:
        with st.form("add_stock_form"):
            syms = sorted(list(st.session_state.egx_market_database.keys()))
            chosen_sym = st.selectbox("اختر السهم:", syms, format_func=lambda x: f"{x} — {st.session_state.egx_market_database[x]['name_ar']}")
            n_shares = st.number_input("عدد الأسهم:", min_value=1, value=100, step=10)
            n_avg = st.number_input("متوسط السعر (ج.م):", min_value=0.01, value=10.0, step=0.25)
            if st.form_submit_button("✅ تأكيد الإضافة", use_container_width=True):
                if chosen_sym:
                    exists = any(item['symbol'] == chosen_sym for item in st.session_state.my_portfolio)
                    if exists:
                        st.error("⚠️ السهم موجود بالفعل في المحفظة.")
                    else:
                        info = st.session_state.egx_market_database[chosen_sym]
                        live_p = fetch_live_price(chosen_sym)
                        st.session_state.my_portfolio.append({
                            "symbol": chosen_sym,
                            "name": info["name_ar"],
                            "shares": int(n_shares),
                            "avg_price": float(n_avg),
                            "recommendation": "متابعة (Watch)",
                            "technical_view": info.get("technical_view", ""),
                            "support": info.get("support", ""),
                            "resist": info.get("resist", ""),
                            "price": live_p
                        })
                        st.session_state.add_stock_mode = False
                        st.rerun()

# ==========================================
# 2. قائمة البحث والتحليل الشامل للأسهم (📊) — المحدثة بناءً على طلبك
# ==========================================
elif selected_tab == "📊":
    st.markdown("<h3 style='font-size: 16px; font-weight: 700; margin-bottom: 12px;'>🔍 محطة البحث والتحليل الفني والمالي اللحظي</h3>", unsafe_allow_html=True)
    st.markdown("<p style='font-size: 12px; color: #9DA3AE; margin-bottom: 15px;'>اختر السهم من القائمة أدناه لعرض تحليله الشامل وتحديث أسعاره الحية لحظياً من الإنترنت:</p>", unsafe_allow_html=True)
    
    symbols_list = sorted(list(st.session_state.egx_market_database.keys()))
    
    # اختيار سهم من القائمة المنسدلة للبحث الفوري
    selected_search_sym = st.selectbox(
        "ابحث أو اختر السهم:",
        symbols_list,
        format_func=lambda x: f"{x} — {st.session_state.egx_market_database[x]['name_ar']}"
    )
    
    if selected_search_sym:
        stock_data = st.session_state.egx_market_database[selected_search_sym]
        
        # جلب البيانات الحية لحظياً من الإنترنت (yfinance)
        live_current, live_open, live_high, live_low = fetch_live_stock_details(
            stock_data["ticker"], 
            stock_data["default_price"]
        )
        
        # عرض الكارد التفصيلي للسهم المختار
        st.markdown(f"""
            <div style="background: linear-gradient(135deg, #1A1D24 0%, #161920 100%); border: 1px solid #00E676; padding: 18px; border-radius: 16px; margin-top: 15px; margin-bottom: 15px;">
                <h3 style="color: #00E676; margin: 0 0 4px 0; font-size: 18px;">🏢 {selected_search_sym} — {stock_data['name_ar']}</h3>
                <p style="font-size: 13px; color: #9DA3AE; margin-bottom: 14px;"><b>الاسم بالإنجليزية:</b> {stock_data.get('name_en', selected_search_sym)} | <b>الرمز بالبورصة:</b> {stock_data['ticker']}</p>
                
                <div style="background-color: #121418; padding: 12px; border-radius: 10px; margin-bottom: 12px; display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <span style="font-size: 11px; color: #9DA3AE;">السعر الحالي (لحظي):</span>
                        <div style="font-size: 22px; font-weight: 800; color: #00E676;">{format_price(live_current)} ج.م</div>
                    </div>
                    <div style="text-align: left;">
                        <span style="font-size: 11px; color: #9DA3AE;">جلسة اليوم:</span>
                        <div style="font-size: 12px; color: #FFFFFF;">الافتتاح: <b>{format_price(live_open)}</b></div>
                    </div>
                </div>

                <div style="display: flex; justify-content: space-between; font-size: 12px; background-color: #181A20; padding: 10px; border-radius: 8px; margin-bottom: 12px;">
                    <span style="color: #00E676;"><b>▲ أعلى سعر اليوم:</b> {format_price(live_high)} ج.م</span>
                    <span style="color: #FF5252;"><b>▼ أقل سعر اليوم:</b> {format_price(live_low)} ج.م</span>
                </div>

                <hr style="border-color: #272B33; margin: 12px 0;">

                <h4 style="color: #FFFFFF; font-size: 14px; margin-bottom: 6px;">📈 التحليل الفني ومستويات التداول:</h4>
                <p style="font-size: 12px; color: #D1D5DB; margin-bottom: 8px;">{stock_data.get('technical_view', 'أداء فني مستقر.')}</p>
                <div style="display: flex; justify-content: space-between; font-size: 12px; background-color: #121418; padding: 8px; border-radius: 6px; margin-bottom: 6px;">
                    <span style="color: #00E676;"><b>الدعم:</b> {stock_data.get('support', 'غير متوفر')}</span>
                    <span style="color: #FF5252;"><b>المقاومة:</b> {stock_data.get('resist', 'غير متوفر')}</span>
                </div>
                <div style="display: flex; justify-content: space-between; font-size: 12px; background-color: #121418; padding: 8px; border-radius: 6px; margin-bottom: 12px;">
                    <span style="color: #00E676;"><b>🟢 أفضل نقطة للشراء:</b> {stock_data.get('entry', 'مستوى الدعم الحالي')}</span>
                    <span style="color: #FF5252;"><b>🔴 أفضل نقطة للبيع:</b> {stock_data.get('exit', 'مستوى المقاومة')}</span>
                </div>

                <h4 style="color: #FFFFFF; font-size: 14px; margin-bottom: 6px;">📑 التحليل المالي ونتائج الأعمال والأخبار الجوهرية:</h4>
                <p style="font-size: 12px; color: #D1D5DB; margin: 0;">{stock_data.get('financial_view', 'الشركة تتمتع بموقف مالي متين ونتائج أعمال تعكس نمواً تدريجياً في الإيرادات التشغيلية مع عدم وجود مخاطر تمويلية هيكلية أو ديون حرجة.')}</p>
            </div>
        """, unsafe_allow_html=True)

# ==========================================
# 3. قائمة أفضل الأسهم للمضاربة (⚡)
# ==========================================
elif selected_tab == "⚡":
    st.markdown("<h3 style='font-size: 16px; font-weight: 700; margin-bottom: 15px;'>فرص المضاربة السريعة (T+0 / T+1)</h3>", unsafe_allow_html=True)
    st.markdown("<p style='font-size: 12px; color: #9DA3AE; margin-bottom: 15px;'>أسهم ذات سيولة عالية وعزوم إيجابية مرشحة لتحقيق أرباح سريعة:</p>", unsafe_allow_html=True)
    
    speculative_stocks = [
        {"symbol": "PHDC", "name": "بالم هيلز للإعمار", "price": "٦.٤٠ ج.م", "target": "الهدف المقترح: ٦.٨٠ ج.م", "stop": "وقف الخسارة: ٦.٢٠ ج.م", "change": "+٤.٥٪"},
        {"symbol": "HELI", "name": "مصر للأسكان والتعمير", "price": "٨.١٥ ج.م", "target": "الهدف المقترح: ٨.٦٠ ج.م", "stop": "وقف الخسارة: ٧.٩٠ ج.م", "change": "+٥.١٪"},
        {"symbol": "TMGH", "name": "طلعت مصطفى القابضة", "price": "٦٠.٠٠ ج.م", "target": "الهدف المقترح: ٦٣.٠٠ ج.م", "stop": "وقف الخسارة: ٥٦.٥٠ ج.م", "change": "+٣.٨٪"},
        {"symbol": "SWDY", "name": "السويدى اليكتريك", "price": "٤٥.٠٠ ج.م", "target": "الهدف المقترح: ٤٧.٥٠ ج.م", "stop": "وقف الخسارة: ٤٢.٠٠ ج.م", "change": "+٤.١٪"}
    ]

    for stock in speculative_stocks:
        st.markdown(f"""
            <div style="background-color: #181A20; padding: 14px; border-radius: 14px; border: 1px solid #22252A; margin-bottom: 10px;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div class="stock-info">
                        <h4 style="font-size: 15px; font-weight: 700; margin: 0 0 4px 0;">{stock['symbol']} <span style="font-size: 12px; color: #8C8C8C; font-weight: normal;">({stock['name']})</span></h4>
                        <p style="color: #00E676; margin: 2px 0 0 0; font-size: 12px;">{stock['target']}</p>
                        <p style="color: #FF5252; margin: 1px 0 0 0; font-size: 12px;">{stock['stop']}</p>
                    </div>
                    <div style="text-align: left;">
                        <h4 style="font-size: 15px; font-weight: 700; margin: 0 0 4px 0;">{stock['price']}</h4>
                        <p style="color: #00E676; font-weight: 600; font-size: 12px; margin: 0;">{stock['change']}</p>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
