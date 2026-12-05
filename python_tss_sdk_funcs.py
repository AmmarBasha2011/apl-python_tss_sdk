"""مولّد تلقائياً — مكتبة python_tss_sdk لـ APL.

مكتبة delinea للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية delinea، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_TSS_SDK_FUNCS = {
    "ديليني_سيكريتس_سيرفير_اكسيس_توكين_اوثوريزير": "delinea.secrets.server.AccessTokenAuthorizer",
    "ديليني_سيكريتس_سيرفير_اكسيس_توكين_اوثوريزير_جلب_اكسيس_توكين": "delinea.secrets.server.AccessTokenAuthorizer.get_access_token",
    "ديليني_سيكريتس_سيرفير_اوثوريزير": "delinea.secrets.server.Authorizer",
    "ديليني_سيكريتس_سيرفير_اوثوريزير_أضف_بيرير_توكين_اوثوريزاتيون_هيدير": "delinea.secrets.server.Authorizer.add_bearer_token_authorization_header",
    "ديليني_سيكريتس_سيرفير_اوثوريزير_جلب_اكسيس_توكين": "delinea.secrets.server.Authorizer.get_access_token",
    "ديليني_سيكريتس_سيرفير_اوثوريزير_هيديرس": "delinea.secrets.server.Authorizer.headers",
    "ديليني_سيكريتس_سيرفير_باسورد_جرانت_اوثوريزير": "delinea.secrets.server.PasswordGrantAuthorizer",
    "ديليني_سيكريتس_سيرفير_باسورد_جرانت_اوثوريزير_جلب_اكسيس_توكين": "delinea.secrets.server.PasswordGrantAuthorizer.get_access_token",
    "ديليني_سيكريتس_سيرفير_باسورد_جرانت_اوثوريزير_جلب_اكسيس_جرانت": "delinea.secrets.server.PasswordGrantAuthorizer.get_access_grant",
    "ديليني_سيكريتس_سيرفير_دومين_باسورد_جرانت_اوثوريزير": "delinea.secrets.server.DomainPasswordGrantAuthorizer",
    "ديليني_سيكريتس_سيرفير_سيرفير_سيكريت": "delinea.secrets.server.ServerSecret",
    "ديليني_سيكريتس_سيرفير_سيرفير_سيكريت_سناك_كاس": "delinea.secrets.server.ServerSecret.snake_case",
    "ديليني_سيكريتس_سيرفير_سيرفير_فولدير": "delinea.secrets.server.ServerFolder",
    "ديليني_سيكريتس_سيرفير_سيرفير_فولدير_سناك_كاس": "delinea.secrets.server.ServerFolder.snake_case",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير": "delinea.secrets.server.SecretServer",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_V_0": "delinea.secrets.server.SecretServerV0",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_بروسيس": "delinea.secrets.server.SecretServer.process",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_تشيلد_فولدير_يدس_حسب_فولديريد": "delinea.secrets.server.SecretServer.get_child_folder_ids_by_folderid",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_سيكريت": "delinea.secrets.server.SecretServer.get_secret",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_سيكريت_جسون": "delinea.secrets.server.SecretServer.get_secret_json",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_سيكريت_حسب_مسار": "delinea.secrets.server.SecretServer.get_secret_by_path",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_سيكريت_يدس_حسب_فولديريد": "delinea.secrets.server.SecretServer.get_secret_ids_by_folderid",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_فولدير": "delinea.secrets.server.SecretServer.get_folder",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_فولدير_جسون": "delinea.secrets.server.SecretServer.get_folder_json",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_جلب_فولدير_حسب_مسار": "delinea.secrets.server.SecretServer.get_folder_by_path",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_خطأ": "delinea.secrets.server.SecretServerError",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_سيرتش_سيكريتس": "delinea.secrets.server.SecretServer.search_secrets",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_سيرفيك_خطأ": "delinea.secrets.server.SecretServerServiceError",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_كلاود": "delinea.secrets.server.SecretServerCloud",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_كلينت_خطأ": "delinea.secrets.server.SecretServerClientError",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_لوكوب_فولديرس": "delinea.secrets.server.SecretServer.lookup_folders",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_هيديرس": "delinea.secrets.server.SecretServer.headers",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_ينسور_فاولت_ورل": "delinea.secrets.server.SecretServer.ensure_vault_url",
}

PYTHON_TSS_SDK_CONSTS = {
    "ديليني_سيكريتس_سيرفير_باسورد_جرانت_اوثوريزير_TOKEN_PATH_URI": "delinea.secrets.server.PasswordGrantAuthorizer.TOKEN_PATH_URI",
    "ديليني_سيكريتس_سيرفير_باسورد_جرانت_اوثوريزير_بلاتفورم_TOKEN_PATH_URI": "delinea.secrets.server.PasswordGrantAuthorizer.PLATFORM_TOKEN_PATH_URI",
    "ديليني_سيكريتس_سيرفير_سيرفير_سيكريت_افتراضي_تاريخ_ووقت_فورمات": "delinea.secrets.server.ServerSecret.DEFAULT_DATETIME_FORMAT",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_API_PATH_URI": "delinea.secrets.server.SecretServer.API_PATH_URI",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_كلاود_URL_تيمبلات": "delinea.secrets.server.SecretServerCloud.URL_TEMPLATE",
    "ديليني_سيكريتس_سيرفير_سيكريت_سيرفير_كلاود_افتراضي_TLD": "delinea.secrets.server.SecretServerCloud.DEFAULT_TLD",
}

IMPORT_MODULES = ['delinea', 'delinea.secrets.server']
IMPORT_CHECK = r"(?<![\w.])(?:delinea)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_TSS_SDK_HELP = [
    "# python_tss_sdk - مكتبة delinea للغة APL",
]

_PYTHON_TSS_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_tss_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_TSS_SDK_CONSTS:
        return PYTHON_TSS_SDK_CONSTS[word]
    if word in PYTHON_TSS_SDK_FUNCS:
        return PYTHON_TSS_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_TSS_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_TSS_SDK_TOKEN.sub(_python_tss_sdk_replace, text)
