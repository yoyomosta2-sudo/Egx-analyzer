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

# تهيئة بيانات المحفظة في الجلسة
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

# قاعدة البيانات الشاملة للأسهم المصرية
if 'egx_market_database' not in st.session_state:
    st.session_state.egx_market_database = {
        "COMI": {"name_ar": "البنك التجاري الدولي - مصر", "name_en": "Commercial International Bank", "ticker": "COMI.CA", "default_price": 78.50, "technical_view": "إيجابي قوي على المدى المتوسط، يدعمه أحجام تداول مؤسسية عالية.", "support": "76.50 ج.م", "resist": "81.00 ج.م", "entry": "77.00 - 78.00 ج.م", "exit": "80.50 ج.م", "stop_loss": "74.80 ج.م"},
        "EAST": {"name_ar": "الشرقية - إيسترن كومباني", "name_en": "Eastern Company", "ticker": "EAST.CA", "default_price": 24.10, "technical_view": "حركة عرضية تميل للهدوء واستقرار التدفقات النقدية.", "support": "23.50 ج.م", "resist": "25.20 ج.م", "entry": "23.80 ج.م", "exit": "25.00 ج.م", "stop_loss": "23.20 ج.م"},
        "FWRY": {"name_ar": "فوري لتكنولوجيا البنوك والمدفوعات", "name_en": "Fawry Banking & Payment Technology", "ticker": "FWRY.CA", "default_price": 7.25, "technical_view": "اتجاه صاعد ملحوظ مع نمو قوي في قطاع التكنولوجيا المالية.", "support": "7.00 ج.م", "resist": "7.50 ج.م", "entry": "7.10 ج.م", "exit": "7.45 ج.م", "stop_loss": "6.85 ج.م"},
        "PHDC": {"name_ar": "بالم هيلز للإعمار", "name_en": "Palm Hills Developments", "ticker": "PHDC.CA", "default_price": 6.40, "technical_view": "سيولة عالية وعزم إيجابي ممتاز مدعوم بمبيعات العقارات.", "support": "6.20 ج.م", "resist": "6.80 ج.م", "entry": "6.30 ج.م", "exit": "6.75 ج.م", "stop_loss": "6.10 ج.م"},
        "HELI": {"name_ar": "مصر للأسكان والتعمير", "name_en": "Heliopolis Housing & Development", "ticker": "HELI.CA", "default_price": 8.15, "technical_view": "اختراق ناجح لمستويات المقاومة الرئيسية مع تداولات نشطة.", "support": "7.90 ج.م", "resist": "8.60 ج.م", "entry": "8.00 ج.م", "exit": "8.50 ج.م", "stop_loss": "7.80 ج.م"},
        "OCDI": {"name_ar": "أوراسكوم للتنمية مصر (سوديك)", "name_en": "Orascom Development Egypt", "ticker": "OCDI.CA", "default_price": 52.00, "technical_view": "أداء مستقر وعمليات شراء مؤسسي قوية على السهم.", "support": "50.50 ج.م", "resist": "55.00 ج.م", "entry": "51.50 ج.م", "exit": "54.50 ج.م", "stop_loss": "49.80 ج.م"},
        "ADIB": {"name_ar": "مصرف أبوظبي الإسلامي - مصر", "name_en": "Abu Dhabi Islamic Bank Egypt", "ticker": "ADIB.CA", "default_price": 40.50, "technical_view": "أداء قوي واتجاه صاعد مدعوم بنتائج أعمال قياسية.", "support": "39.00 ج.م", "resist": "42.50 ج.م", "entry": "40.00 ج.م", "exit": "42.00 ج.م", "stop_loss": "38.50 ج.م"},
        "ETRS": {"name_ar": "المصريين للإسكان والتنمية (ايجيترانس)", "name_en": "Egyptians for Housing & Development", "ticker": "ETRS.CA", "default_price": 0.55, "technical_view": "نشاط مضاربي ملحوظ في جلسات التداول الأخيرة.", "support": "0.53 ج.م", "resist": "0.60 ج.م", "entry": "0.54 ج.م", "exit": "0.59 ج.م", "stop_loss": "0.52 ج.م"},
        "TMGH": {"name_ar": "مجموعة طلعت مصطفى القابضة", "name_en": "Talaat Moustafa Group Holding", "ticker": "TMGH.CA", "default_price": 60.00, "technical_view": "اتجاه صاعد طويل الأجل بفضل المشروعات الكبرى.", "support": "58.00 ج.م", "resist": "64.00 ج.م", "entry": "59.00 ج.م", "exit": "63.00 ج.م", "stop_loss": "56.50 ج.م"},
        "SWDY": {"name_ar": "السويدى اليكتريك", "name_en": "Elsewedy Electric", "ticker": "SWDY.CA", "default_price": 45.00, "technical_view": "زخم إيجابي قوي مستفيداً من توسعات قطاع الصادرات.", "support": "43.50 ج.م", "resist": "48.00 ج.م", "entry": "44.20 ج.م", "exit": "47.50 ج.م", "stop_loss": "42.00 ج.م"},
        "ETEL": {"name_ar": "المصرية للاتصالات (وي)", "name_en": "Telecom Egypt", "ticker": "ETEL.CA", "default_price": 38.00, "technical_view": "أداء دفاعي مستقر وعوائد توزيعات أرباح جيدة.", "support": "36.50 ج.م", "resist": "40.50 ج.م", "entry": "37.20 ج.م", "exit": "39.80 ج.م", "stop_loss": "35.80 ج.م"},
        "HRHO": {"name_ar": "اي اف جي هيرميس القابضة", "name_en": "EFG Holding", "ticker": "HRHO.CA", "default_price": 26.50, "technical_view": "استقرار فوق متوسطات الحركة بدعم من نشاط الوساطة.", "support": "25.20 ج.م", "resist": "28.50 ج.م", "entry": "25.80 ج.م", "exit": "28.00 ج.م", "stop_loss": "24.50 ج.م"},
        "ABUK": {"name_ar": "أبو قير للأسمدة والصناعات الكيماوية", "name_en": "Abu Qir Fertilizers", "ticker": "ABUK.CA", "default_price": 72.00, "technical_view": "حركة صاعدة مرتبطة بأسعار التصدير العالمية للأسمدة.", "support": "69.00 ج.م", "resist": "76.00 ج.م", "entry": "70.50 ج.م", "exit": "75.00 ج.م", "stop_loss": "67.50 ج.م"},
        "SKPC": {"name_ar": "سيدي كرير للبتروكيماويات (سيدبك)", "name_en": "Sidi Kerir Petrochemicals", "ticker": "SKPC.CA", "default_price": 30.50, "technical_view": "تداولات عرضية تميل للصعود مع اختبار مقاومات هامة.", "support": "29.20 ج.م", "resist": "32.80 ج.م", "entry": "29.80 ج.م", "exit": "32.20 ج.م", "stop_loss": "28.50 ج.م"},
        "AMOC": {"name_ar": "الإسكندرية للزيوت المعدنية (أموك)", "name_en": "Alexandria Mineral Oils Co.", "ticker": "AMOC.CA", "default_price": 11.85, "technical_view": "سيولة جيدة وعائد توزيعات قوي يدعم التداولات القصيرة.", "support": "11.40 ج.م", "resist": "12.60 ج.م", "entry": "11.60 ج.م", "exit": "12.40 ج.م", "stop_loss": "11.10 ج.م"},
        "BTFH": {"name_ar": "بلتون القابضة", "name_en": "Beltone Holding", "ticker": "BTFH.CA", "default_price": 2.15, "technical_view": "اهتمام مضاربي مرتفع وحجم تداولات ضخم يومياً.", "support": "2.05 ج.م", "resist": "2.35 ج.م", "entry": "2.10 ج.م", "exit": "2.30 ج.م", "stop_loss": "1.98 ج.م"},
        "CCAP": {"name_ar": "القلعة للاستثمارات المالية", "name_en": "Citadel Capital", "ticker": "CCAP.CA", "default_price": 5.65, "technical_view": "نشاط متصاعد على مستوى أحجام التداول والسيولة.", "support": "5.40 ج.م", "resist": "6.00 ج.م", "entry": "5.55 ج.م", "exit": "5.90 ج.م", "stop_loss": "5.30 ج.م"},
        "EFIH": {"name_ar": "إي فاينانس للاستثمارات المالية والرقمية", "name_en": "E-Finance", "ticker": "EFIH.CA", "default_price": 23.80, "technical_view": "اتجاه مستقر مدعوم بالعقود الحكومية والتحول الرقمي.", "support": "22.50 ج.م", "resist": "25.50 ج.م", "entry": "23.10 ج.م", "exit": "25.00 ج.م", "stop_loss": "21.90 ج.م"},
        "EFID": {"name_ar": "إيديتا للصناعات الغذائية", "name_en": "Edita Food Industries", "ticker": "EFID.CA", "default_price": 20.70, "technical_view": "أداء مستقر في قطاع الأغذية مع دعم عند المستويات الحالية.", "support": "19.80 ج.م", "resist": "22.00 ج.م", "entry": "20.20 ج.م", "exit": "21.50 ج.م", "stop_loss": "19.20 ج.م"},
        "JUFO": {"name_ar": "جهينة للصناعات الغذائية", "name_en": "Juhayna Food Industries", "ticker": "JUFO.CA", "default_price": 22.20, "technical_view": "مؤشرات إيجابية وحفاظ على الاتجاه الصاعد تدريجياً.", "support": "21.30 ج.م", "resist": "23.60 ج.م", "entry": "21.70 ج.م", "exit": "23.20 ج.م", "stop_loss": "20.80 ج.م"},
        "ORAS": {"name_ar": "أوراسكوم كونستراكشون بي ال سي", "name_en": "Orascom Construction", "ticker": "ORAS.CA", "default_price": 720.00, "technical_view": "قوة سعرية واضحة مدعومة بالعقود الدولارية.", "support": "690.00 ج.م", "resist": "750.00 ج.م", "entry": "705.00 ج.م", "exit": "740.00 ج.م", "stop_loss": "675.00 ج.م"},
        "MFPC": {"name_ar": "مصرى توجيه البتروكيماويات (موبكو)", "name_en": "Misr Fertilizers Production Co.", "ticker": "MFPC.CA", "default_price": 38.90, "technical_view": "أداء مستقر وعمليات دعم مؤسسي متكررة.", "support": "37.50 ج.م", "resist": "41.00 ج.م", "entry": "38.10 ج.م", "exit": "40.50 ج.م", "stop_loss": "36.80 ج.م"},
        "ISPH": {"name_ar": "ابن سينا فارما", "name_en": "Ibn Sina Pharma", "ticker": "ISPH.CA", "default_price": 10.15, "technical_view": "نمو مستمر في قطاع توزيع الأدوية ينعكس إيجابياً.", "support": "9.70 ج.م", "resist": "10.80 ج.م", "entry": "9.90 ج.م", "exit": "10.60 ج.م", "stop_loss": "9.50 ج.م"},
        "RMDA": {"name_ar": "العاشر من رمضان للصناعات الدوائية (راميدا)", "name_en": "Rameda", "ticker": "RMDA.CA", "default_price": 5.10, "technical_view": "استقرار عند الدعم وقناة سعرية هادئة.", "support": "4.90 ج.م", "resist": "5.50 ج.م", "entry": "5.00 ج.م", "exit": "5.40 ج.م", "stop_loss": "4.80 ج.م"},
        "CLHO": {"name_ar": "مستشفى كليوباترا", "name_en": "Cleopatra Hospital", "ticker": "CLHO.CA", "default_price": 14.00, "technical_view": "اتجاه عرضي مائل للصعود بقطاع الرعاية الصحية.", "support": "13.40 ج.م", "resist": "14.90 ج.م", "entry": "13.70 ج.م", "exit": "14.70 ج.م", "stop_loss": "13.10 ج.م"},
        "EMFD": {"name_ar": "إعمار مصر للتنمية", "name_en": "Emaar Misr", "ticker": "EMFD.CA", "default_price": 12.70, "technical_view": "سيولة قوية ومحافظة على مستويات سعرية مرتفعة.", "support": "12.10 ج.م", "resist": "13.50 ج.م", "entry": "12.40 ج.م", "exit": "13.30 ج.م", "stop_loss": "11.80 ج.م"},
        "GBCO": {"name_ar": "جى بى كوربوريشن", "name_en": "GB Corp", "ticker": "GBCO.CA", "default_price": 22.00, "technical_view": "ارتداد إيجابي مع نشاط قطاع السيارات والخدمات المالية.", "support": "21.00 ج.م", "resist": "23.50 ج.م", "entry": "21.50 ج.م", "exit": "23.00 ج.م", "stop_loss": "20.40 ج.م"},
        "RAYA": {"name_ar": "راية القابضة للاستثمارات المالية", "name_en": "Raya Holding", "ticker": "RAYA.CA", "default_price": 6.60, "technical_view": "تداولات نشطة وعزم إيجابي في التداولات القصيرة.", "support": "6.30 ج.م", "resist": "7.10 ج.م", "entry": "6.45 ج.م", "exit": "6.95 ج.م", "stop_loss": "6.15 ج.م"},
        "AMER": {"name_ar": "مجموعة عامر القابضة (عامر جروب)", "name_en": "Amer Group Holding", "ticker": "AMER.CA", "default_price": 4.05, "technical_view": "نشاط مضاربي على الأسهم الصغيرة والمتوسطة.", "support": "3.85 ج.م", "resist": "4.40 ج.م", "entry": "3.95 ج.م", "exit": "4.30 ج.م", "stop_loss": "3.75 ج.م"},
        "ARAB": {"name_ar": "المطورون العرب القابضة", "name_en": "Arab Developers Holding", "ticker": "ARAB.CA", "default_price": 0.27, "technical_view": "أحجام تداول ضخمة وحركة عرضية قرب الدعم.", "support": "0.25 ج.م", "resist": "0.30 ج.م", "entry": "0.26 ج.م", "exit": "0.29 ج.م", "stop_loss": "0.24 ج.م"}
    }

def dynamic_search_stock(query):
    query_clean = query.strip()
    if not query_clean:
        return {}
    
    query_l = query_clean.lower()
    results = {}
    
    for sym, data in st.session_state.egx_market_database.items():
        if (query_l in sym.lower() or 
            query_l in data['name_ar'].lower() or 
            query_l in data['name_en'].lower()):
            results[sym] = data
            
    if not results and len(query_clean) <= 6:
        potential_symbol = query_clean.upper()
        try:
            ticker_obj = yf.Ticker(f"{potential_symbol}.CA")
            hist = ticker_obj.history(period="1d")
            if not hist.empty:
                live_p = float(hist['Close'].iloc[-1])
                results[potential_symbol] = {
                    "name_ar": f"سهم {potential_symbol} (بحث مباشر من الإنترنت)",
                    "name_en": f"{potential_symbol} Live Stock",
                    "ticker": f"{potential_symbol}.CA",
                    "default_price": live_p,
                    "technical_view": "تم جلب البيانات والسعر الفوري للسهم بنجاح من الإنترنت.",
                    "support": "قيد التحديد",
                    "resist": "قيد التحديد",
                    "entry": "حسب الحركة اللحظية",
                    "exit": "حسب المستهدفات",
                    "stop_loss": "حسب إدارة الخطر"
                }
        except Exception:
            pass
            
    return results

@st.cache_data(ttl=300, show_spinner=False)
def fetch_live_price_cached(ticker_symbol, default_price):
    try:
        ticker = yf.Ticker(ticker_symbol)
        todays_data = ticker.history(period="1d")
        if not todays_data.empty:
            return float(todays_data['Close'].iloc[-1])
        return default_price
    except Exception:
        return default_price

def fetch_live_price(symbol):
    stock_data = st.session_state.egx_market_database.get(symbol)
    if not stock_data:
        try:
            t_check = yf.Ticker(f"{symbol}.CA")
            h = t_check.history(period="1d")
            if not h.empty:
                return float(h['Close'].iloc[-1])
        except:
            pass
        return 10.0
    return fetch_live_price_cached(stock_data["ticker"], stock_data["default_price"])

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

for stock in st.session_state.my_portfolio:
    sym = stock['symbol']
    if sym not in st.session_state.egx_market_database:
        st.session_state.egx_market_database[sym] = {
            "name_ar": stock['name'],
            "name_en": f"{sym} Stock",
            "ticker": f"{sym}.CA",
            "default_price": stock['avg_price'],
            "technical_view": "متابعة مستمرة لأداء السهم.",
            "support": "غير متوفر", "resist": "غير متوفر", "entry": "غير متوفر", "exit": "غير متوفر", "stop_loss": "غير متوفر"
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

    # حساب القيمة الأصلية للمحفظة (صافي رأس المال: الإيداعات - السحب)
    original_net_capital = st.session_state.total_deposits - st.session_state.total_withdrawals
    
    # حساب القيمة الفعلية الحالية للمحفظة بناءً على أسعار الأسهم اللحظية
    current_portfolio_value = sum(item["shares"] * item["price"] for item in st.session_state.my_portfolio)
    
    # احتساب الفارق (القيمة الفعلية الحالية - القيمة الأصلية)
    portfolio_difference = current_portfolio_value - original_net_capital
    portfolio_diff_percentage = (portfolio_difference / original_net_capital * 100) if original_net_capital > 0 else 0.0
    
    diff_color = "#00E676" if portfolio_difference >= 0 else "#FF5252"
    diff_sign = "+" if portfolio_difference >= 0 else ""

    st.markdown(f"""
        <div class="portfolio-card">
            <div class="portfolio-label">القيمة الفعلية الحالية للمحفظة (من الأسهم السوقية)</div>
            <div class="portfolio-balance">{format_price(current_portfolio_value)} ج.م</div>
            <div class="portfolio-profit" style="color: {diff_color}; background-color: rgba({ '0, 230, 118' if portfolio_difference >= 0 else '255, 82, 82' }, 0.12);">
                ▲ الفارق عن القيمة الأصلية (القيمة الفعلية - القيمة الأصلية): {diff_sign}{format_price(portfolio_difference)} ج.م ({diff_sign}{format_price(portfolio_diff_percentage)}٪)
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<h3 style='font-size: 16px; font-weight: 700; margin-top: 15px; margin-bottom: 8px;'>الأسهم المملوكة في المحفظة</h3>", unsafe_allow_html=True)
    st.markdown("<p style='font-size: 11px; color: #9DA3AE; margin-bottom: 12px;'>اضغط على بطاقة السهم لعرض التحليل الفني | الأسعار تحدث تلقائياً من السوق</p>", unsafe_allow_html=True)
    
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
                    <span style="color: #9DA3AE;">السعر الحالي (تلقائي): <b style="color: #00E676;">{format_price(current_price)} ج.م</b></span>
                    <span style="color: #9DA3AE;">عدد الأسهم: <b style="color: #FFFFFF;">{format_price(shares)} سهم</b></span>
                </div>
                <div style="display: flex; justify-content: space-between; font-size: 13px; margin-bottom: 4px;">
                    <span style="color: #9DA3AE;">إجمالي الشراء: <b style="color: #FFFFFF;">{format_price(total_buy_value)} ج.م</b></span>
                    <span style="color: #9DA3AE;">متوسط السعر: <b style="color: #FFFFFF;">{format_price(avg_price)} ج.م</b></span>
                </div>
                <div style="display: flex; justify-content: space-between; font-size: 13px; border-top: 1px solid #272B33; padding-top: 6px; margin-top: 6px;">
                    <span style="color: #9DA3AE;">الربح / الخسارة اللحظي:</span>
                    <span style="color: {pnl_color}; font-weight: 700;">{pnl_sign}{format_price(pnl_amount)} ج.م ({pnl_sign}{format_price(pnl_percentage)}٪)</span>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)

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

    if st.button("➕ إضافة سهم جديد إلى المحفظة", use_container_width=True):
        st.session_state.add_stock_mode = not st.session_state.add_stock_mode

    if st.session_state.add_stock_mode:
        with st.form("add_stock_form"):
            st.markdown("<h4 style='font-size: 14px; color: #00E676; margin-bottom: 8px;'>➕ إضافة سهم للمحفظة</h4>", unsafe_allow_html=True)
            
            search_input = st.text_input("ابحث بالاسم أو الرمز (اضغط Enter أو بحث):", placeholder="مثال: COMI أو طلعت مصطفى...")
            search_submitted = st.form_submit_button("🔍 بحث", use_container_width=True)
            
            matched_stocks = dynamic_search_stock(search_input) if search_input.strip() else {}

            selected_symbol = None
            if search_input.strip():
                if matched_stocks:
                    options = [f"{sym} — {data['name_ar']} ({data['name_en']})" for sym, data in matched_stocks.items()]
                    chosen_option = st.selectbox(f"💡 نتائج البحث ({len(options)} متاح):", options)
                    selected_symbol = chosen_option.split(" — ")[0]
                else:
                    st.info("🔍 جارِ البحث الفوري عبر الإنترنت عن الرمز المدخل...")
                    potential_sym = search_input.strip().upper()
                    if len(potential_sym) <= 6:
                        selected_symbol = potential_sym

            new_shares = st.number_input("عدد الأسهم المملوكة:", min_value=1, value=100, step=10)
            new_avg_price = st.number_input("متوسط سعر الشراء (ج.م):", min_value=0.01, value=10.0, step=0.25)
            
            col_a1, col_a2 = st.columns(2)
            with col_a1:
                submitted = st.form_submit_button("✅ تأكيد الإضافة للمحفظة", use_container_width=True)
                if submitted:
                    if search_input.strip() and selected_symbol:
                        already_exists = any(item['symbol'] == selected_symbol for item in st.session_state.my_portfolio)
                        
                        if already_exists:
                            st.error(f"⚠️ **السهم مملوك بالفعل!** السهم ({selected_symbol}) موجود مسبقاً في محفظتك، يمكنك تعديله بدلاً من إضافته مرة أخرى.")
                        else:
                            stock_info = matched_stocks.get(selected_symbol, {
                                "name_ar": f"سهم {selected_symbol}",
                                "name_en": f"{selected_symbol} Stock",
                                "ticker": f"{selected_symbol}.CA",
                                "technical_view": "تحليل فني متجدد للسهم المضاف حديثاً.",
                                "support": "قيد التحديد", "resist": "قيد التحديد", "entry": "حسب السوق", "exit": "حسب السوق", "stop_loss": "قيد التحديد"
                            })
                            live_fetched_price = fetch_live_price(selected_symbol)
                            
                            if selected_symbol not in st.session_state.egx_market_database:
                                st.session_state.egx_market_database[selected_symbol] = stock_info

                            st.session_state.my_portfolio.append({
                                "symbol": selected_symbol,
                                "name": stock_info["name_ar"],
                                "shares": int(new_shares),
                                "avg_price": float(new_avg_price),
                                "recommendation": "متابعة (Watch)",
                                "technical_view": stock_info.get("technical_view", "تحليل فني متجدد للسهم."),
                                "support": stock_info.get("support", "غير متوفر"),
                                "resist": stock_info.get("resist", "غير متوفر"),
                                "entry": stock_info.get("entry", "غير متوفر"),
                                "exit": stock_info.get("exit", "غير متوفر"),
                                "stop_loss": stock_info.get("stop_loss", "غير متوفر"),
                                "price": live_fetched_price
                            })
                            st.session_state.add_stock_mode = False
                            st.success("تمت إضافة السهم وجلب سعره الحالي بنجاح!")
                            st.rerun()
                    else:
                        st.error("الرجاء إدخال واختيار سهم صالح.")
            with col_a2:
                if st.form_submit_button("❌ إلغاء", use_container_width=True):
                    st.session_state.add_stock_mode = False
                    st.rerun()

# ==========================================
# 2. قائمة تحليل الأسهم (📊)
# ==========================================
elif selected_tab == "📊":
    st.markdown("<h3 style='font-size: 16px; font-weight: 700; margin-bottom: 15px;'>تحليل المؤشرات والأسهم الفنية</h3>", unsafe_allow_html=True)
    
    with st.form("market_search_form"):
        search_query = st.text_input("🔍 البحث عن سهم (من القاموس أو الإنترنت):", placeholder="اكتب الرمز أو اسم الشركة واضغط Enter أو بحث...")
        search_btn = st.form_submit_button("🔍 بحث عن السهم", use_container_width=True)
    
    if search_query.strip():
        found_results = dynamic_search_stock(search_query)
        if found_results:
            st.markdown(f"<p style='color: #00E676; font-size: 12px;'>تم العثور على {len(found_results)} نتيجة مطابقة:</p>", unsafe_allow_html=True)
            for sym, data in found_results.items():
                live_p = fetch_live_price(sym)
                st.markdown(f"""
                    <div style="background-color: #181A20; padding: 16px; border-radius: 14px; border: 1px solid #00E676; margin-bottom: 12px;">
                        <h4 style="color: #00E676; margin: 0 0 6px 0; font-size: 16px;">📊 {sym} — {data['name_ar']}</h4>
                        <p style="font-size: 13px; color: #FFFFFF; margin-bottom: 4px;"><b>السعر الفوري من السوق:</b> <span style="color: #00E676; font-weight: bold;">{format_price(live_p)} ج.م</span></p>
                        <p style="font-size: 12px; color: #9DA3AE; margin-bottom: 6px;"><b>النظرة الفنية:</b> {data['technical_view']}</p>
                        <div style="display: flex; justify-content: space-between; font-size: 12px; margin-top: 6px; border-top: 1px solid #272B33; padding-top: 6px;">
                            <span style="color: #00E676;"><b>الدعم:</b> {data.get('support', 'غير متوفر')}</span>
                            <span style="color: #FF5252;"><b>المقاومة:</b> {data.get('resist', 'غير متوفر')}</span>
                            <span><b>وقف الخسارة:</b> {data.get('stop_loss', 'غير متوفر')}</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.warning("⚠️ عذراً، لم يتم العثور على نتائج مطابقة في القاموس أو عبر الإنترنت.")
    
    st.markdown("<h4 style='font-size: 14px; color: #9DA3AE; margin-top: 20px; margin-bottom: 10px;'>أبرز المؤشرات العامة للبورصة</h4>", unsafe_allow_html=True)
    
    analysis_list = [
        {"symbol": "EGX30", "desc": "مؤشر الثلاثيني الرئيسي", "support": "الدعم: 29,800", "resist": "المقاومة: 30,500", "val": "+١.٥٪", "is_neg": False},
        {"symbol": "EGX70", "desc": "مؤشر الأسهم الصغيرة والمتوسطة", "support": "الدعم: 7,950", "resist": "المقاومة: 8,200", "val": "+٠.٤٪", "is_neg": False},
        {"symbol": "EGX100", "desc": "المؤشر الأوسع نطاقاً", "support": "الدعم: 11,200", "resist": "المقاومة: 11,600", "val": "-٠.٢٪", "is_neg": True}
    ]

    for item in analysis_list:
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
