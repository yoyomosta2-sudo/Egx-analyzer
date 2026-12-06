import streamlit as st

# إعداد الصفحة
st.set_page_config(
    page_title="EGX Analyzer",
    page_icon="📈",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# تطبيق تصميم وألوان تطبيق ثاندر مع شريط التنقل السفلي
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

        /* حركات وإحصائيات الإيداع والسحب */
        .stats-row {
            display: flex;
            justify-content: space-between;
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
            margin-bottom: 12px;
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

# شريط التنقل السفلي بالرموز فقط (المحفظة الافتراضية)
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
    
    # 1. إجمالي الإيداعات والسحب
    st.markdown("""
        <div class="stats-row">
            <div class="stat-box">
                <h5>إجمالي الإيداعات</h5>
                <h4>٥٠,٠٠0.00 ج.م</h4>
            </div>
            <div class="stat-box" style="text-align: left;">
                <h5>إجمالي السحب</h5>
                <h4>٦,٠٠0.00 ج.م</h4>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # 2. القيمة الحالية للمحفظة
    st.markdown("""
        <div class="portfolio-card">
            <div class="portfolio-label">القيمة الحالية للمحفظة</div>
            <div class="portfolio-balance">٤٥,٢٨0.50 ج.م</div>
            <div class="portfolio-profit">
                ▲ +١,٢٤0.00 (+٢.٨٢٪) اليوم
            </div>
        </div>
    """, unsafe_allow_html=True)

    # 3. قائمة الأسهم المملوكة في المحفظة
    st.markdown("<h3 style='font-size: 16px; font-weight: 700; margin-top: 15px; margin-bottom: 12px;'>الأسهم المملوكة في المحفظة</h3>", unsafe_allow_html=True)
    
    my_portfolio_stocks = [
        {"symbol": "COMI", "name": "البنك التجاري الدولي", "shares": "150 سهم", "price": "٧٨.٥٠ ج.م", "change": "+٣.٤٪", "is_neg": False},
        {"symbol": "EAST", "name": "إيسترن كومباني", "shares": "300 سهم", "price": "٢٤.١٠ ج.م", "change": "-٠.٨٪", "is_neg": True},
        {"symbol": "FWRY", "name": "فوري لتكنولوجيا البنوك", "shares": "500 سهم", "price": "٧.٢٥ ج.م", "change": "+١.٩٪", "is_neg": False}
    ]

    for stock in my_portfolio_stocks:
        neg_class = "negative" if stock["is_neg"] else ""
        st.markdown(f"""
            <div class="card-item">
                <div class="stock-row">
                    <div class="stock-info">
                        <h4>{stock['symbol']} <span style='font-size: 11px; color: #8C8C8C; font-weight: normal;'>({stock['shares']})</span></h4>
                        <p>{stock['name']}</p>
                    </div>
                    <div class="stock-price">
                        <h4>{stock['price']}</h4>
                        <p class="{neg_class}">{stock['change']}</p>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    # 4. زر إضافة سهم إلى المحفظة
    st.markdown("<div style='margin-top: 15px;'></div>", unsafe_allow_html=True)
    if st.button("➕ إضافة سهم إلى المحفظة", use_container_width=True):
        st.info("سيتم فتح نافذة إضافة سهم جديد للمحفظة قريبًا.")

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
