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
if 'swipe_action' not in st.session_state:
    st.session_state.swipe_action = {}

# قائمة الأسهم الافتراضية مع البيانات المالية والفنية الكاملة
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
            "technical_view": "حركة عرضية تميل للهدوء، ينصح بالاحتفاظ لحين اختراق المقاومة.",
            "support": "23.50 ج.م",
            "resist": "25.20 ج.م",
            "entry": "23.80 ج.م",
            "exit": "25.00 ج.م",
            "stop_loss": "23.20 ج.م"
        },
        {
            "symbol": "FWRY", 
            "name": "فوري لتكنولوجيا البنوك", 
            "shares": 500, 
            "avg_price": 6.90,
            "price": 7.25, 
            "change": "+١.٩٪", 
            "is_neg": False,
            "technical_view": "اتجاه صاعد ملحوظ مع نمو قوي في قطاع المدفوعات الإلكترونية.",
            "support": "7.00 ج.م",
            "resist": "7.50 ج.م",
            "entry": "7.10 ج.م",
            "exit": "7.45 ج.م",
            "stop_loss": "6.85 ج.م"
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

        /* تصميم عناصر الأسهم */
        .card-item {
            background-color: #181A20;
            padding: 14px 16px;
            border-radius: 14px;
            margin-bottom: 8px;
            border: 1px solid #22252A;
        }
        .stock-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .stock-info h4 {
            font-size: 15px;
            font-weight: 700;
            margin: 0 0 4px 0;
        }
        .stock-info p {
            font-size: 12px;
            color: #8C8C8C;
            margin: 0;
        }
        .stock-price {
            text-align: left;
        }
        .stock-price h4 {
            font-size: 15px;
            font-weight: 700;
            margin: 0 0 4px 0;
        }
        .stock-price p {
            font-size: 12px;
            color: #00E676;
            font-weight: 600;
            margin: 0;
        }
        .stock-price p.negative {
            color: #FF5252;
        }
        
        /* أشرطة محاكاة السحب التفاعلي */
        .swipe-container {
            background-color: #16181D;
            border: 1px dashed #2A2F3B;
            border-radius: 12px;
            padding: 8px 12px;
            margin-bottom: 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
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
    
    # خانة إجمالي الإيداعات والسحب مع زر القلم الصغير في الأعلى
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

    # شاشة صغيرة منبثقة لتعديل الإيداعات والسحب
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
    st.markdown("<p style='font-size: 11px; color: #9DA3AE; margin-bottom: 12px;'>👉 اسحب الخانة يميناً (لأخر الشاشة) للتعديل | 👈 اسحب الخانة يساراً للحذف</p>", unsafe_allow_html=True)
    
    if not st.session_state.my_portfolio:
        st.info("لا توجد أسهم حالياً في المحفظة.")
    
    for idx, stock in enumerate(list(st.session_state.my_portfolio)):
        neg_class = "negative" if stock["is_neg"] else ""
        total_stock_value = stock["shares"] * stock["price"]
        symbol = stock['symbol']
        
        if symbol not in st.session_state.swipe_action:
            st.session_state.swipe_action[symbol] = "normal"

        # عرض بطاقة السهم الأساسية
        st.markdown(f"""
            <div class="card-item">
                <div class="stock-row">
                    <div class="stock-info">
                        <h4>{symbol} <span style='font-size: 11px; color: #8C8C8C; font-weight: normal;'>({stock['shares']} سهم | المتوسط: {stock['avg_price']} ج.م)</span></h4>
                        <p>{stock['name']} - القيمة: {total_stock_value:,.2f} ج.م</p>
                    </div>
                    <div class="stock-price">
                        <h4>{stock['price']:,.2f} ج.م</h4>
                        <p class="{neg_class}">{stock['change']}</p>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        # أزرار محاكاة السحب التفاعلي
        st.markdown(f"""
            <div class="swipe-container">
                <span style="font-size: 11px; color: #00E676;">⟵ سحب يميناً للتعديل</span>
                <span style="font-size: 11px; color: #FF5252;">سحب يساراً للحذف ⟶</span>
            </div>
        """, unsafe_allow_html=True)
        
        col_s1, col_s2, col_s3 = st.columns(3)
        with col_s1:
            if st.button("👉 سحب يمين (تعديل)", key=f"right_{symbol}_{idx}", use_container_width=True):
                st.session_state.swipe_action[symbol] = "edit"
                st.rerun()
        with col_s2:
            if st.button("👈 سحب يسار (حذف)", key=f"left_{symbol}_{idx}", use_container_width=True):
                st.session_state.swipe_action[symbol] = "delete"
                st.rerun()
        with col_s3:
            if st.button("🔄 إغلاق القائمة", key=f"reset_{symbol}_{idx}", use_container_width=True):
                st.session_state.swipe_action[symbol] = "normal"
                st.rerun()

        # 1. إظهار رسالة تأكيد حذف السهم عند السحب لليسار
        if st.session_state.swipe_action[symbol] == "delete":
            st.markdown(f"""
                <div style="background-color: rgba(255, 82, 82, 0.1); border: 1px solid #FF5252; padding: 12px; border-radius: 12px; margin-bottom: 12px;">
                    <p style="color: #FF5252; font-weight: 700; margin: 0 0 8px 0; font-size: 13px;">
                        ⚠️ هل أنت متأكد من حذف السهم ({symbol}) من المحفظة؟
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            d_col1, d_col2 = st.columns(2)
            with d_col1:
                if st.button("✅ نعم، احذف", key=f"confirm_del_{symbol}", use_container_width=True):
                    st.session_state.my_portfolio = [s for s in st.session_state.my_portfolio if s['symbol'] != symbol]
                    del st.session_state.swipe_action[symbol]
                    st.rerun()
            with d_col2:
                if st.button("❌ لا", key=f"cancel_del_{symbol}", use_container_width=True):
                    st.session_state.swipe_action[symbol] = "normal"
                    st.rerun()

        # 2. إظهار نافذة التعديل الفوري عند السحب لليمين لأخر الشاشة
        elif st.session_state.swipe_action[symbol] == "edit":
            with st.form(key=f"form_swipe_edit_{symbol}"):
                st.markdown(f"<h4 style='color: #00E676; font-size: 14px;'>تعديل بيانات سهم: {symbol}</h4>", unsafe_allow_html=True)
                
                new_shares_input = st.number_input("عدد الأسهم المملوكة", min_value=1, value=int(stock['shares']), step=1)
                new_avg_price_input = st.number_input("متوسط سعر الشراء (ج.م)", min_value=0.01, value=float(stock['avg_price']), step=0.05)
                
                st.markdown("---")
                st.markdown(f"<p style='font-size: 12px; color: #9DA3AE;'><b>الرأي الفني والمالي:</b> {stock['technical_view']}</p>", unsafe_allow_html=True)
                st.markdown(f"<p style='font-size: 12px; color: #00E676;'><b>الدعم:</b> {stock['support']} | <b>المقاومة:</b> {stock['resist']}</p>", unsafe_allow_html=True)
                st.markdown(f"<p style='font-size: 12px; color: #FFFFFF;'><b>نقاط الدخول:</b> {stock['entry']} | <b>الخروج المستهدفة:</b> {stock['exit']}</p>", unsafe_allow_html=True)
                st.markdown(f"<p style='font-size: 12px; color: #FF5252;'><b>وقف الخسارة:</b> {stock['stop_loss']}</p>", unsafe_allow_html=True)
                
                col_sub1, col_sub2 = st.columns(2)
                with col_sub1:
                    if st.form_submit_button("💾 حفظ وتحديث فوري للمحفظة", use_container_width=True):
                        stock['shares'] = int(new_shares_input)
                        stock['avg_price'] = float(new_avg_price_input)
                        st.session_state.swipe_action[symbol] = "normal"
                        st.rerun()
                with col_sub2:
                    if st.form_submit_button("❌ إغلاق", use_container_width=True):
                        st.session_state.swipe_action[symbol] = "normal"
                        st.rerun()

        st.markdown("<div style='margin-bottom: 15px;'></div>", unsafe_allow_html=True)

    # زر إضافة سهم جديد إلى المحفظة
    if st.button("➕ إضافة سهم جديد إلى المحفظة", use_container_width=True):
        st.session_state.add_stock_mode = not st.session_state.add_stock_mode

    # نموذج إضافة سهم جديد
    if st.session_state.add_stock_mode:
        with st.form("add_stock_form"):
            st.markdown("<h4 style='font-size: 14px; color: #00E676;'>إضافة سهم جديد للمحفظة</h4>", unsafe_allow_html=True)
            new_symbol = st.text_input("كود السهم (مثال: CIRA, PHDC):")
            new_name = st.text_input("اسم الشركة:")
            new_shares = st.number_input("عدد الأسهم:", min_value=1, value=100, step=10)
            new_avg = st.number_input("متوسط سعر الشراء (ج.م):", min_value=0.01, value=10.0, step=0.25)
            new_price = st.number_input("سعر السهم الحالي (ج.م):", min_value=0.01, value=10.0, step=0.25)
            
            col_a1, col_a2 = st.columns(2)
            with col_a1:
                if st.form_submit_button("✅ إضافة السهم وتحديث المحفظة", use_container_width=True):
                    if new_symbol and new_name:
                        st.session_state.my_portfolio.append({
                            "symbol": new_symbol.upper(),
                            "name": new_name,
                            "shares": int(new_shares),
                            "avg_price": float(new_avg),
                            "price": float(new_price),
                            "change": "+٠.0٪",
                            "is_neg": False,
                            "technical_view": "تحليل أولي: السهم تحت المتابعة الفنية والمالية.",
                            "support": "يحدد لاحقاً",
                            "resist": "يحدد لاحقاً",
                            "entry": "حسب السعر الحالي",
                            "exit": "مستهدفات إيجابية",
                            "stop_loss": "أسفل الدعم الرئيسي"
                        })
                        st.session_state.add_stock_mode = False
                        st.rerun()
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
            <div class="card-item">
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
            <div class="card-item">
                <div class="stock-row">
                    <div class="stock-info">
                        <h4>{item['symbol']}</h4>
                        <p>{item['desc']} | {item['support']} | {item['resist']}</p>
                    </div>
                    <div class="stock-price">
                        <p class="{neg_class}" style="font-size: 14px; font-weight: 700;">{item['val']}</p>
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
            <div class="card-item">
                <div class="stock-row">
                    <div class="stock-info">
                        <h4>{stock['symbol']} <span style="font-size: 12px; color: #8C8C8C; font-weight: normal;">({stock['name']})</span></h4>
                        <p style="color: #00E676; margin-top: 2px;">{stock['target']}</p>
                        <p style="color: #FF5252; margin-top: 1px;">{stock['stop']}</p>
                    </div>
                    <div class="stock-price">
                        <h4>{stock['price']}</h4>
                        <p>{stock['change']}</p>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
