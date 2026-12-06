<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>EGX Analyzer - Thndr Style</title>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Cairo', sans-serif;
        }
        
        body {
            background-color: #121212;
            color: #FFFFFF;
            padding: 16px 16px 80px 16px; /* مساحة للشريط السفلي */
            max-width: 480px;
            margin: 0 auto;
        }

        /* الهيدر العلوي */
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
        }

        .app-branding h4 {
            font-size: 12px;
            color: #00E676;
            font-weight: 700;
            letter-spacing: 0.5px;
            text-transform: uppercase;
        }

        .app-branding h2 {
            font-size: 20px;
            font-weight: 800;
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
        }

        /* بطاقة إجمالي المحفظة */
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

        /* أزرار الإجراءات السريعة */
        .actions-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
            margin-bottom: 24px;
        }

        .btn-action {
            background-color: #00E676;
            color: #121212;
            border: none;
            padding: 12px;
            border-radius: 12px;
            font-weight: 700;
            font-size: 14px;
            cursor: pointer;
            text-align: center;
            transition: 0.2s;
        }

        .btn-action.secondary {
            background-color: #1A1D24;
            color: #FFFFFF;
            border: 1px solid #272B33;
        }

        .btn-action:active {
            transform: scale(0.98);
        }

        /* قسم الأسهم */
        .section-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 14px;
        }

        .section-title {
            font-size: 16px;
            font-weight: 700;
        }

        .section-link {
            font-size: 13px;
            color: #00E676;
            text-decoration: none;
            font-weight: 600;
        }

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
        }

        .stock-info p {
            font-size: 11px;
            color: #8C8C8C;
        }

        .stock-price {
            text-align: left;
        }

        .stock-price h4 {
            font-size: 14px;
            font-weight: 700;
        }

        .stock-price p {
            font-size: 12px;
            color: #00E676;
            font-weight: 600;
        }
        
        .stock-price p.negative {
            color: #FF5252;
        }

        /* شريط التنقل السفلي */
        .bottom-nav {
            position: fixed;
            bottom: 0;
            right: 0;
            left: 0;
            background-color: #16181D;
            border-top: 1px solid #22252A;
            display: flex;
            justify-content: space-around;
            padding: 10px 0;
            max-width: 480px;
            margin: 0 auto;
        }

        .nav-item {
            text-align: center;
            color: #8C8C8C;
            font-size: 11px;
            text-decoration: none;
            cursor: pointer;
        }

        .nav-item.active {
            color: #00E676;
            font-weight: 700;
        }
    </style>
</head>
<body>

    <!-- الهيدر وعنوان التطبيق -->
    <div class="header">
        <div class="app-branding">
            <h4>محفظة الاستثمار</h4>
            <h2>EGX Analyzer</h2>
        </div>
        <div class="profile-icon">MA</div>
    </div>

    <!-- بطاقة المحفظة -->
    <div class="portfolio-card">
        <div class="portfolio-label">إجمالي قيمة المحفظة</div>
        <div class="portfolio-balance">٤٥,٢٨0.50 ج.م</div>
        <div class="portfolio-profit">
            ▲ +١,٢٤0.00 (+٢.٨٢٪) اليوم
        </div>
    </div>

    <!-- الأزرار السريعة -->
    <div class="actions-grid">
        <button class="btn-action">إيداع أموال</button>
        <button class="btn-action secondary">استكشاف الأسهم</button>
    </div>

    <!-- قائمة الأسهم والمتابعة -->
    <div class="section-header">
        <div class="section-title">الأسهم النشطة</div>
        <a href="#" class="section-link">عرض الكل</a>
    </div>

    <div class="stock-item">
        <div class="stock-info">
            <h4>COMI</h4>
            <p>البنك التجاري الدولي</p>
        </div>
        <div class="stock-price">
            <h4>٧٨.٥٠ ج.م</h4>
            <p>+٣.٤٪</p>
        </div>
    </div>

    <div class="stock-item">
        <div class="stock-info">
            <h4>EAST</h4>
            <p>إيسترن كومباني</p>
        </div>
        <div class="stock-price">
            <h4>٢٤.١٠ ج.م</h4>
            <p class="negative">-٠.٨٪</p>
        </div>
    </div>

    <div class="stock-item">
        <div class="stock-info">
            <h4>FWRY</h4>
            <p>فوري لتكنولوجيا البنوك</p>
        </div>
        <div class="stock-price">
            <h4>٧.٢٥ ج.م</h4>
            <p>+١.٩٪</p>
        </div>
    </div>

    <!-- شريط التنقل السفلي -->
    <div class="bottom-nav">
        <a href="#" class="nav-item active">الرئيسية</a>
        <a href="#" class="nav-item">المحفظة</a>
        <a href="#" class="nav-item">الاستكشاف</a>
        <a href="#" class="nav-item">الحساب</a>
    </div>

</body>
</html>
