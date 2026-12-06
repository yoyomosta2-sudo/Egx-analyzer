import streamlit as st

# إعداد الصفحة
st.set_page_config(
    page_title="EGX Analyzer",
    page_icon="📈",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# تهيئة بيانات المحفظة والأسهم في الجلسة
if 'total_deposits' not in st.session_state:
    st.session_state.total_deposits = 50000.00
if 'total_withdrawals' not in st.session_state:
    st.session_state.total_withdrawals = 6000.00
if 'edit_funds_mode' not in st.session_state:
    st.session_state.edit_funds_mode = False
if 'add_stock_mode' not in st.session_state:
    st.session_state.add_stock_mode = False
if 'active_popup' not in st.session_state:
    st.session_state.active_popup = {}  # لتتبع أي نافذة منبثقة مفتوحة لكل سهم

# قائمة الأسهم المعتمدة في النظام (قاعدة البيانات المقترحة للبحث)
if 'egx_market_database' not in st.session_state:
    st.session_state.egx_market_database = {
        "COMI": {"name": "البنك التجاري الدولي", "price": 78.50, "technical_view": "إيجابي قوي على المدى المتوسط.", "support": "76.50 ج.م", "resist": "81.00 ج.م", "entry": "77.00 - 78.00 ج.م", "exit": "80.50 ج.م", "stop_loss": "74.80 ج.م"},
        "EAST": {"name": "إيسترن كومباني", "price": 24.10, "technical_view": "حركة عرضية تميل للهدوء.", "support": "23.50 ج.م", "resist": "25.20 ج.م", "entry": "23.80 ج.م", "exit": "25.00 ج.م", "stop_loss": "23.20 ج.م"},
        "FWRY": {"name": "فوري لتكنولوجيا البنوك", "price": 7.25, "technical_view": "اتجاه صاعد ملحوظ.", "support": "7.00 ج.م", "resist": "7.50 ج.م", "entry": "7.10 ج.م", "exit": "7.45 ج.م", "stop_loss": "6.85 ج.م"},
        "PHDC": {"name": "بالم هيلز للإعمار", "price": 6.40, "technical_view": "سيولة عالية وعزم إيجابي.", "support": "6.20 ج.م", "resist": "6.80 ج.م", "entry": "6.30 ج.م", "exit": "6.75 ج.م", "stop_loss": "6.10 ج.م"},
        "HELI": {"name": "مصر للأسكان والتعمير", "price": 8.15, "technical_view": "اختراق لمستويات المقاومة.", "support": "7.90 ج.م", "resist": "8.60 ج.م", "entry": "8.00 ج.م", "exit": "8.50 ج.م", "stop_loss": "7.80 ج.م"},
        "OCDI": {"name": "أوراسكوم للتنمية مصر", "price": 52.00, "technical_view": "أداء مستقر وعمليات شراء مؤسسي.", "support": "50.50 ج.م", "resist": "55.00 ج.م", "entry": "51.50 ج.م", "exit": "54.50 ج.م", "stop_loss": "49.80 ج.م"}
    }

# قائمة الأسهم الافتراضية المملوكة في المحفظة
if 'my_portfolio' not in st.session_state:
    st.session_state.my_portfolio = [
        {
            "symbol": "COMI", 
            "name": "البنك التجاري الدولي", 
            "shares": 150, 
            "avg_price": 75.00,
            "price": 78.50, 
            "change": "+٣.٤٪", 
            "is_neg": False,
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
            "name": "إيسترن كومباني", 
            "shares": 300, 
            "avg_price": 24.80,
            "price": 24.10, 
            "change": "-٠.٨٪", 
            "is_neg": True,
            "recommendation": "احتفاظ (Hold)",
            "technical_view": "حركة عرضية تميل للهدوء، ينصح بالاحتفاظ لحين اختراق المقاومة.",
            "support": "23.50 ج.م",
            "resist": "25.20 ج.م",
            "entry": "23.80 ج.م",
            "exit": "25.00 ج.م",
            "stop_loss": "23.20 ج.م"
        }
    ]

# تطبيق تصميم وألوان تطبيق ثاندر
st.markdown("""
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
    <style>
        html, body, [class*="css"] {
            font-family: 'Cairo', sans-serif !important;
            background-color: #121212 !important;
            color: #FFFFFF !important;
        }
        
        /* الهيدر العلوي */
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

        /* بطاقة المحفظة */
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

        /* إحصائيات الإيداع والسحب */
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

        /* تصميم بطاقة السهم المنفصلة */
        .stock-box-container {
            background-color: #181A20;
            border: 1px solid #272B33;
            border-radius: 16px;
            padding: 14px;
            margin-bottom: 12px;
        }

        /* تخصيص أزرار الـ Streamlit لتتطابق مع هوية الثيم الداكن */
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

        /* تنسيق الشريط السفلي */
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
    
    # خانة إجمالي الإيداعات والسحب مع زر القلم الصغير للتعديل
    st.markdown("""
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
            <span style="font-size: 12px; color: #9DA3AE; font-weight: 600;">بيانات السيولة والإيداعات</span>
        </div>
    """, unsafe_allow_html=True)
    
    col_stat_main, col_edit_btn = st.columns([5, 1])
    with col_stat_main:
        st.markdown(f"""
            <div class="stats-row" style="margin-bottom: 0;">
                <div style="display: flex; justify-content: space-between;">
                    <div class="stat-box">
                        <h5>إجمالي الإيداعات</h5>
                        <h4>{st.session_state.total_deposits:,.2f} ج.م</h4>
                    </div>
                    <div class="stat-box" style="text-align: left;">
                        <h5>إجمالي السحب</h5>
                        <h4>{st.session_state.total_withdrawals:,.2f} ج.م</h4>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    with col_edit_btn:
        st.markdown("<div style='margin-top: 6px;'></div>", unsafe_allow_html=True)
        if st.button("✏️", key="edit_funds_icon_btn", help="تعديل قيم الإيداعات والسحب", use_container_width=True):
            st.session_state.edit_funds_mode = not st.session_state.edit_funds_mode

    st.markdown("<div style='margin-bottom: 10px;'></div>", unsafe_allow_html=True)

    # نافذة منبثقة لتعديل الإيداعات والسحب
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

    # القيمة الحالية للمحفظة (تتحدث تلقائياً)
    current_portfolio_value = sum(item["shares"] * item["price"] for item in st.session_state.my_portfolio)
    net_deposits = st.session_state.total_deposits - st.session_state.total_withdrawals
    profit_loss = current_portfolio_value - net_deposits
    profit_percentage = (profit_loss / net_deposits * 100) if net_deposits > 0 else 0.0
    
    profit_color = "#00E676" if profit_loss >= 0 else "#FF5252"
    profit_sign = "+" if profit_loss >= 0 else ""

    st.markdown(f"""
        <div class="portfolio-card">
            <div class="portfolio-label">القيمة الحالية للمحفظة</div>
            <div class="portfolio-balance">{current_portfolio_value:,.2f} ج.م</div>
            <div class="portfolio-profit" style="color: {profit_color}; background-color: rgba({ '0, 230, 118' if profit_loss >= 0 else '255, 82, 82' }, 0.12);">
                ▲ {profit_sign}{profit_loss:,.2f} ({profit_sign}{profit_percentage:.2f}٪) الإجمالي
            </div>
        </div>
    """, unsafe_allow_html=True)

    # قائمة الأسهم المملوكة
    st.markdown("<h3 style='font-size: 16px; font-weight: 700; margin-top: 15px; margin-bottom: 8px;'>الأسهم المملوكة في المحفظة</h3>", unsafe_allow_html=True)
    st.markdown("<p style='font-size: 11px; color: #9DA3AE; margin-bottom: 12px;'>اضغط على بطاقة السهم لعرض التحليل الفني | استخدم ✏️ للتعديل أو 🗑️ للحذف المباشر</p>", unsafe_allow_html=True)
    
    if not st.session_state.my_portfolio:
        st.info("لا توجد أسهم حالياً في المحفظة.")
    
    for idx, stock in enumerate(list(st.session_state.my_portfolio)):
        symbol = stock['symbol']
        shares = stock['shares']
        avg_price = stock['avg_price']
        current_price = stock['price']
        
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
                if st.button(f"📈 {symbol}  —  {stock['name']}", key=f"stock_box_btn_{symbol}_{idx}", use_container_width=True, help="اضغط لعرض التحليل الفني المفصل"):
                    if st.session_state.active_popup[symbol] == "analysis":
                        st.session_state.active_popup[symbol] = "normal"
                    else:
                        st.session_state.active_popup[symbol] = "analysis"
                    st.rerun()
            with c_edit:
                if st.button("✏️", key=f"box_edit_{symbol}_{idx}", use_container_width=True, help="تعديل السهم"):
                    st.session_state.active_popup[symbol] = "edit"
                    st.rerun()
            with c_del:
                if st.button("🗑️", key=f"box_del_{symbol}_{idx}", use_container_width=True, help="حذف السهم"):
                    st.session_state.active_popup[symbol] = "delete"
                    st.rerun()

            st.markdown(f"""
                <div style="display: flex; justify-content: space-between; font-size: 13px; margin-top: 10px; margin-bottom: 4px;">
                    <span style="color: #9DA3AE;">السعر الحالي: <b style="color: #FFFFFF;">{current_price:,.2f} ج.م</b></span>
                    <span style="color: #9DA3AE;">عدد الأسهم: <b style="color: #FFFFFF;">{shares} سهم</b></span>
                </div>
                <div style="display: flex; justify-content: space-between; font-size: 13px; margin-bottom: 4px;">
                    <span style="color: #9DA3AE;">إجمالي الشراء: <b style="color: #FFFFFF;">{total_buy_value:,.2f} ج.م</b></span>
                    <span style="color: #9DA3AE;">متوسط السعر: <b style="color: #FFFFFF;">{avg_price:,.2f} ج.م</b></span>
                </div>
                <div style="display: flex; justify-content: space-between; font-size: 13px; border-top: 1px solid #22252A; padding-top: 6px; margin-top: 6px;">
                    <span style="color: #9DA3AE;">الربح / الخسارة:</span>
                    <span style="color: {pnl_color}; font-weight: 700;">{pnl_sign}{pnl_amount:,.2f} ج.م ({pnl_sign}{pnl_percentage:.2f}٪)</span>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)

        # 1. نافذة التحليل الفني المفصل
        if st.session_state.active_popup[symbol] == "analysis":
            rec_color = "#FF5252" if "بيع" in stock['recommendation'] else "#00E676"
            st.markdown(f"""
                <div style="background-color: #1A1D24; border: 1px solid #00E676; padding: 16px; border-radius: 14px; margin-bottom: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.6);">
                    <h4 style="color: #00E676; margin: 0 0 8px 0; font-size: 15px;">📊 التحليل الفني والمالي: {symbol} ({stock['name']})</h4>
                    <p style="font-size: 13px; color: #FFFFFF; margin-bottom: 8px;"><b>الرأي الفني والتوصية:</b> <span style="color: {rec_color}; font-weight: bold;">{stock['recommendation']}</span></p>
                    <p style="font-size: 12px; color: #9DA3AE; margin-bottom: 8px;"><b>النظرة الفنية:</b> {stock['technical_view']}</p>
                    <hr style="border-color: #272B33; margin: 8px 0;">
                    <div style="display: flex; justify-content: space-between; font-size: 12px; margin-bottom: 4px;">
                        <span style="color: #00E676;"><b>نقاط الدعم:</b> {stock['support']}</span>
                        <span style="color: #FF5252;"><b>نقاط المقاومة:</b> {stock['resist']}</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; font-size: 12px; margin-bottom: 4px;">
                        <span><b>نقاط الدخول المقترحة:</b> {stock['entry']}</span>
                        <span><b>الخروج المستهدفة:</b> {stock['exit']}</span>
                    </div>
                    <p style="font-size: 12px; color: #FF5252; margin-top: 6px; margin-bottom: 12px;"><b>وقف الخسارة:</b> {stock['stop_loss']}</p>
                </div>
            """, unsafe_allow_html=True)
            if st.button("❌ إغلاق التحليل الفني", key=f"close_ana_{symbol}", use_container_width=True):
                st.session_state.active_popup[symbol] = "normal"
                st.rerun()

        # 2. رسالة تأكيد الحذف
        elif st.session_state.active_popup[symbol] == "delete":
            st.markdown(f"""
                <div style="background-color: #1A1D24; border: 1px solid #FF5252; padding: 14px; border-radius: 12px; margin-bottom: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.5);">
                    <p style="color: #FF5252; font-weight: 700; margin: 0 0 10px 0; font-size: 13px;">
                        ⚠️ هل أنت متأكد من حذف السهم ({symbol}) من المحفظة؟
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            d_col1, d_col2 = st.columns(2)
            with d_col1:
                if st.button("✅ نعم", key=f"confirm_del_{symbol}", use_container_width=True):
                    st.session_state.my_portfolio = [s for s in st.session_state.my_portfolio if s['symbol'] != symbol]
                    del st.session_state.active_popup[symbol]
                    st.rerun()
            with d_col2:
                if st.button("❌ لا", key=f"cancel_del_{symbol}", use_container_width=True):
                    st.session_state.active_popup[symbol] = "normal"
                    st.rerun()

        # 3. قائمة التعديل
        elif st.session_state.active_popup[symbol] == "edit":
            with st.form(key=f"form_popup_edit_{symbol}"):
                st.markdown(f"<h4 style='color: #00E676; font-size: 14px; margin-bottom: 8px;'>✏️ تعديل بيانات سهم: {symbol}</h4>", unsafe_allow_html=True)
                
                new_shares_input = st.number_input("عدد الأسهم المملوكة", min_value=1, value=int(stock['shares']), step=1)
                new_avg_price_input = st.number_input("متوسط سعر الشراء (ج.م)", min_value=0.01, value=float(stock['avg_price']), step=0.05)
                
                col_sub1, col_sub2 = st.columns(2)
                with col_sub1:
                    if st.form_submit_button("💾 حفظ وتحديث", use_container_width=True):
                        stock['shares'] = int(new_shares_input)
                        stock['avg_price'] = float(new_avg_price_input)
                        st.session_state.active_popup[symbol] = "normal"
                        st.rerun()
                with col_sub2:
                    if st.form_submit_button("❌ إلغاء", use_container_width=True):
                        st.session_state.active_popup[symbol] = "normal"
                        st.rerun()

        st.markdown("<div style='margin-bottom: 6px;'></div>", unsafe_allow_html=True)

    # زر إضافة سهم جديد إلى المحفظة
    if st.button("➕ إضافة سهم جديد إلى المحفظة", use_container_width=True):
        st.session_state.add_stock_mode = not st.session_state.add_stock_mode

    # نموذج إضافة سهم جديد مع خاصية البحث التفاعلي المقترح (Drop List) والتحقق من الوجود
    if st.session_state.add_stock_mode:
        with st.form("add_stock_form"):
            st.markdown("<h4 style='font-size: 14px; color: #00E676; margin-bottom: 8px;'>➕ إضافة سهم جديد للمحفظة</h4>", unsafe_allow_html=True)
            
            search_input = st.text_input("ابحث عن اسم أو كود السهم (اكتب أي حرف للبحث):", placeholder="مثال: COMI, فوري, PHDC...")
            
            # تصفية واقتراح الأسهم بناءً على إدخال المستخدم
            matched_stocks = {}
            if search_input.strip():
                query = search_input.strip().upper()
                for sym, data in st.session_state.egx_market_database.items():
                    if query in sym or query in data['name']:
                        matched_stocks[sym] = data

            selected_symbol = None
            if search_input.strip():
                if matched_stocks:
                    # قائمة منسدلة (Drop List) بالنتائج المطابقة
                    options = [f"{sym} — {data['name']}" for sym, data in matched_stocks.items()]
                    chosen_option = st.selectbox("اختر السهم من القائمة المقترحة:", options)
                    selected_symbol = chosen_option.split(" — ")[0]
                else:
                    # حالة عدم مطابقة أي سهم معروف
                    st.error("⚠️ السهم غير موجود في قاعدة بيانات السوق المعتمدة.")

            new_shares = st.number_input("عدد الأسهم المملوكة:", min_value=1, value=100, step=10)
            new_avg_price = st.number_input("متوسط سعر السهم الواحد (ج.م):", min_value=0.01, value=10.0, step=0.25)
            
            col_a1, col_a2 = st.columns(2)
            with col_a1:
                submitted = st.form_submit_button("✅ تأكيد الإضافة", use_container_width=True)
                if submitted:
                    if search_input.strip() and matched_stocks and selected_symbol:
                        stock_info = st.session_state.egx_market_database[selected_symbol]
                        st.session_state.my_portfolio.append({
                            "symbol": selected_symbol,
                            "name": stock_info["name"],
                            "shares": int(new_shares),
                            "avg_price": float(new_avg_price),
                            "price": float(stock_info["price"]),
                            "change": "+٠.0٪",
                            "is_neg": False,
                            "recommendation": "احتفاظ (Hold)",
                            "technical_view": stock_info["technical_view"],
                            "support": stock_info["support"],
                            "resist": stock_info["resist"],
                            "entry": stock_info["entry"],
                            "exit": stock_info["exit"],
                            "stop_loss": stock_info["stop_loss"]
                        })
                        st.session_state.add_stock_mode = False
                        st.success("تمت إضافة السهم بنجاح!")
                        st.rerun()
                    else:
                        st.error("الرجاء اختيار سهم صحيح ومطابق من قائمة المقترحات لإتمام الإضافة.")
            with col_a2:
                if st.form_submit_button("❌ إلغاء", use_container_width=True):
                    st.session_state.add_stock_mode = False
                    st.rerun()

# ==========================================
# 2. قائمة تحليل الأسهم (📊)
# ==========================================
elif selected_tab == "📊":
    st.markdown("<h3 style='font-size: 16px; font-weight: 700; margin-bottom: 15px;'>تحليل المؤشرات والأسهم الفنية</h3>", unsafe_allow_html=True)
    
    search_query = st.text_input("🔍 ابحث عن سهم للتحليل (مثال: HDBK, ADIB, MBSC):", placeholder="اكتب كود السهم...")
    
    if search_query:
        st.success(f"نتائج التحليل الفني للسهم: **{search_query.upper()}**")
        st.markdown("""
            <div style="background-color: #181A20; padding: 14px; border-radius: 14px; border: 1px solid #22252A;">
                <div class="stock-info">
                    <h4 style="color: #00E676;">حالة الاتجاه: إيجابي قصير الأجل</h4>
                    <p>نقاط الدعم الحالية: مستويات قوية عند الدعم الرئيسي.</p>
                    <p>مستويات المقاومة: مستهدفة خلال جلسات التداول القادمة.</p>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<h4 style='font-size: 14px; color: #9DA3AE; margin-top: 20px; margin-bottom: 10px;'>أبرز المؤشرات العامة للبورصة</h4>", unsafe_allow_html=True)
    
    analysis_list = [
        {"symbol": "EGX30", "desc": "مؤشر الثلاثيني الرئيسي", "support": "الدعم: 29,800", "resist": "المقاومة: 30,500", "val": "+١.٥٪", "is_neg": False},
        {"symbol": "EGX70", "desc": "مؤشر السهم الصغيرة والمتوسطة", "support": "الدعم: 7,950", "resist": "المقاومة: 8,200", "val": "+٠.٤٪", "is_neg": False},
        {"symbol": "EGX100", "desc": "المؤشر الأوسع نطاقاً", "support": "الدعم: 11,200", "resist": "المقاومة: 11,600", "val": "-٠.٢٪", "is_neg": True}
    ]

    for item in analysis_list:
        neg_class = "negative" if item["is_neg"] else ""
        st.markdown(f"""
            <div style="background-color: #181A20; padding: 14px; border-radius: 14px; border: 1px solid #22252A; margin-bottom: 10px;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div class="stock-info">
                        <h4 style="font-size: 15px; font-weight: 700; margin: 0 0 4px 0;">{item['symbol']}</h4>
                        <p style="font-size: 12px; color: #8C8C8C; margin: 0;">{item['desc']} | {item['support']} | {item['resist']}</p>
                    </div>
                    <div style="text-align: left;">
                        <p style="font-size: 14px; font-weight: 700; color: {'#FF5252' if item['is_neg'] else '#00E676'}; margin: 0;">{item['val']}</p>
                    </div>
                </div>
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
        {"symbol": "OCDI", "name": "أوراسكوم للتنمية مصر", "price": "٥٢.٠٠ ج.م", "target": "الهدف المقترح: ٥٥.٠٠ ج.م", "stop": "وقف الخسارة: ٥٠.٥٠ ج.م", "change": "+٣.٢٪"},
        {"symbol": "ETRS", "name": "المصريين للإسكان والتنمية", "price": "٠.٥٥ ج.م", "target": "الهدف المقترح: ٠.٦٠ ج.م", "stop": "وقف الخسارة: ٠.٥٣ ج.م", "change": "+٦.٨٪"}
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
