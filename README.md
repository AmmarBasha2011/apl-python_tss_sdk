Last updated: 2026-12-05

# مكتبة python_tss_sdk للغة APL

مكتبة delinea للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `delinea`.

## التثبيت

```
عمار مكتبة تحميل python_tss_sdk
```

أو من داخل مشروعك:

```apl
استورد delinea
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `delinea`، فلازم تكون متسطبة:

```
pip install python-tss-sdk
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 33، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديليني_سيكريتس_سيرفير_اكسيس_توكين_اوثوريزير` | `delinea.secrets.server.AccessTokenAuthorizer` | دالة |
| `ديليني_سيكريتس_سيرفير_اكسيس_توكين_اوثوريزير_جلب_اكسيس_توكين` | `delinea.secrets.server.AccessTokenAuthorizer.get_access_token` | دالة |
| `ديليني_سيكريتس_سيرفير_اوثوريزير` | `delinea.secrets.server.Authorizer` | دالة |
| `ديليني_سيكريتس_سيرفير_اوثوريزير_أضف_بيرير_توكين_اوثوريزاتيون_هيدير` | `delinea.secrets.server.Authorizer.add_bearer_token_authorization_header` | دالة |
| `ديليني_سيكريتس_سيرفير_اوثوريزير_جلب_اكسيس_توكين` | `delinea.secrets.server.Authorizer.get_access_token` | دالة |
| `ديليني_سيكريتس_سيرفير_اوثوريزير_هيديرس` | `delinea.secrets.server.Authorizer.headers` | دالة |
| `ديليني_سيكريتس_سيرفير_باسورد_جرانت_اوثوريزير` | `delinea.secrets.server.PasswordGrantAuthorizer` | دالة |
| `ديليني_سيكريتس_سيرفير_باسورد_جرانت_اوثوريزير_جلب_اكسيس_توكين` | `delinea.secrets.server.PasswordGrantAuthorizer.get_access_token` | دالة |
| `ديليني_سيكريتس_سيرفير_باسورد_جرانت_اوثوريزير_جلب_اكسيس_جرانت` | `delinea.secrets.server.PasswordGrantAuthorizer.get_access_grant` | دالة |
| `ديليني_سيكريتس_سيرفير_دومين_باسورد_جرانت_اوثوريزير` | `delinea.secrets.server.DomainPasswordGrantAuthorizer` | دالة |
| `ديليني_سيكريتس_سيرفير_سيرفير_سيكريت` | `delinea.secrets.server.ServerSecret` | دالة |
| `ديليني_سيكريتس_سيرفير_سيرفير_سيكريت_سناك_كاس` | `delinea.secrets.server.ServerSecret.snake_case` | دالة |
| `ديليني_سيكريتس_سيرفير_سيرفير_فولدير` | `delinea.secrets.server.ServerFolder` | دالة |
| `ديليني_سيكريتس_سيرفير_سيرفير_فولدير_سناك_كاس` | `delinea.secrets.server.ServerFolder.snake_case` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير` | `delinea.secrets.server.SecretServer` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_V_0` | `delinea.secrets.server.SecretServerV0` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_بروسيس` | `delinea.secrets.server.SecretServer.process` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_تشيلد_فولدير_يدس_حسب_فولديريد` | `delinea.secrets.server.SecretServer.get_child_folder_ids_by_folderid` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_سيكريت` | `delinea.secrets.server.SecretServer.get_secret` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_سيكريت_جسون` | `delinea.secrets.server.SecretServer.get_secret_json` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_سيكريت_حسب_مسار` | `delinea.secrets.server.SecretServer.get_secret_by_path` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_سيكريت_يدس_حسب_فولديريد` | `delinea.secrets.server.SecretServer.get_secret_ids_by_folderid` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_فولدير` | `delinea.secrets.server.SecretServer.get_folder` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_فولدير_جسون` | `delinea.secrets.server.SecretServer.get_folder_json` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_فولدير_حسب_مسار` | `delinea.secrets.server.SecretServer.get_folder_by_path` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_خطأ` | `delinea.secrets.server.SecretServerError` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_سيرتش_سيكريتس` | `delinea.secrets.server.SecretServer.search_secrets` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_سيرفيك_خطأ` | `delinea.secrets.server.SecretServerServiceError` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_كلاود` | `delinea.secrets.server.SecretServerCloud` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_كلينت_خطأ` | `delinea.secrets.server.SecretServerClientError` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_لوكوب_فولديرس` | `delinea.secrets.server.SecretServer.lookup_folders` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_هيديرس` | `delinea.secrets.server.SecretServer.headers` | دالة |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_ينسور_فاولت_ورل` | `delinea.secrets.server.SecretServer.ensure_vault_url` | دالة |
| `ديليني_سيكريتس_سيرفير_باسورد_جرانت_اوثوريزير_TOKEN_PATH_URI` | `delinea.secrets.server.PasswordGrantAuthorizer.TOKEN_PATH_URI` | ثابت |
| `ديليني_سيكريتس_سيرفير_باسورد_جرانت_اوثوريزير_بلاتفورم_TOKEN_PATH_URI` | `delinea.secrets.server.PasswordGrantAuthorizer.PLATFORM_TOKEN_PATH_URI` | ثابت |
| `ديليني_سيكريتس_سيرفير_سيرفير_سيكريت_افتراضي_تاريخ_ووقت_فورمات` | `delinea.secrets.server.ServerSecret.DEFAULT_DATETIME_FORMAT` | ثابت |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_API_PATH_URI` | `delinea.secrets.server.SecretServer.API_PATH_URI` | ثابت |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_كلاود_URL_تيمبلات` | `delinea.secrets.server.SecretServerCloud.URL_TEMPLATE` | ثابت |
| `ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_كلاود_افتراضي_TLD` | `delinea.secrets.server.SecretServerCloud.DEFAULT_TLD` | ثابت |
