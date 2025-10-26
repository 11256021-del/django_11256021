# Django 專案 - 11256021

這是一個使用 Django 開發的 Web 應用程式。

## 專案資訊
- **學號**: 11256021
- **姓名**: 詹沂芸
- **學校**: 台北商業大學
- **科系**: 五專資管科

## 功能
- 訪問 `http://127.0.0.1:8000/whoami/` 可以看到個人資訊頁面

## 如何執行

1. 安裝 Django：
```bash
pip install django
```

2. 啟動開發伺服器：
```bash
cd django_11256021
python manage.py runserver
```

3. 在瀏覽器中訪問：
```
http://127.0.0.1:8000/whoami/
```

## 專案結構
```
django_11256021/
├── django_11256021/    # 專案設定檔案夾
│   ├── settings.py     # Django 設定
│   ├── urls.py         # 主要 URL 路由
│   └── ...
├── info/               # 應用程式資料夾
│   ├── views.py        # 視圖函數
│   ├── urls.py         # 應用程式 URL 路由
│   └── ...
└── manage.py           # Django 管理腳本
```
