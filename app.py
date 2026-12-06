import streamlit as st

# إعداد الصفحة
st.set_page_config(
    page_title="EGX Analyzer",
    page_icon="📈",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# تطبيق نفس تصميم وألوان تطبيق ثاندر (CSS مخصص)
st.markdown("""
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
    <style>
        /* تطبيق خط القاهرة والألوان الأساسية */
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
            margin-bottom: 6px;
        }
        .portfolio-balance {
            font-size: 30px;
            font-weight: 800;
            margin-bottom: 10px;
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

        /* تصميم عناصر الأسهم */
        .stock-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background-color: #181A20;
            padding: 12px 16px;
            border-radius: 12px;
            margin-bottom: 10px;
            border: 1px solid #22252A;
        }
        .stock-info h4 {
            font-size: 14px;
            font-weight: 700;
            margin: 0;
        }
        .stock-info p {
            font-size: 11px;
            color: #8C8C8C;
            margin: 0;
        }
        .stock-price {
            text-align: left;
        }
        .stock-price h4 {
            font-size: 14px;
            font-weight: 700;
            margin: 0;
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
    </style>
""", unsafe_allow_html=True)

# محتوى الواجهة
st.markdown("""
    <div class="header-container">
        <div class="app-branding">
            <h4>محفظة الاستثمار</h4>
            <h2>EGX Analyzer</h2>
        </div>
        <div class="profile-icon">MA</div>
    </div>
""", unsafe_allow_html=True)

# بطاقة المحفظة
st.markdown("""
    <div class="portfolio-card">
        <div class="portfolio-label">إجمالي قيمة المحفظة</div>
        <div class="portfolio-balance">٤٥,٢٨0.50 ج.م</div>
        <div class="portfolio-profit">
            ▲ +١,٢٤0.00 (+٢.٨٢٪) اليوم
        </div>
    </div>
""", unsafe_allow_html=True)

# أزرار الإجراءات السريعة باستخدام Streamlit Columns
col1, col2 = st.columns(2)
with col1:
    if st.button("إيداع أموال", use_container_width=True):
        pass
with col2:
    if st.button("استكشاف الأسهم", use_container_width=True):
        pass

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("<h3 style='font-size: 16px; font-weight: 700;'>الأسهم النشطة</h3>", unsafe_allow_html=True)

# قائمة الأسهم
stocks = [
    {"symbol": "COMI", "name": "البنك التجاري الدولي", "price": "٧٨.٥٠ ج.م", "change": "+٣.٤٪", "is_neg": False},
    {"symbol": "EAST", "name": "إيسترن كومباني", "price": "٢٤.١٠ ج.م", "change": "-٠.٨٪", "is_neg": True},
    {"symbol": "FWRY", "name": "فوري لتكنولوجيا البنوك", "price": "٧.٢٥ ج.م", "change": "+١.٩٪", "is_neg": False}
]

for stock in stocks:
    neg_class = "negative" if stock["is_neg"] else ""
    st.markdown(f"""
        <div class="stock-item">
            <div class="stock-info">
                <h4>{stock['symbol']}</h4>
                <p>{stock['name']}</p>
            </div>
            <div class="stock-price">
                <h4>{stock['price']}</h4>
                <p class="{neg_class}">{stock['change']}</p>
            </div>
        </div>
    """, unsafe_allow_html=True)
