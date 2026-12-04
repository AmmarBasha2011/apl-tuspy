"""مولّد تلقائياً — مكتبة tuspy لـ APL.

مكتبة tusclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tusclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TUSPY_FUNCS = {
    "توسكلينت_ريكويست_أساس_توس_ريكويست": "tusclient.request.BaseTusRequest",
    "توسكلينت_ريكويست_أساس_توس_ريكويست_أضف_تشيكسوم": "tusclient.request.BaseTusRequest.add_checksum",
    "توسكلينت_ريكويست_اسينك_توس_ريكويست": "tusclient.request.AsyncTusRequest",
    "توسكلينت_ريكويست_اسينك_توس_ريكويست_بيرفورم": "tusclient.request.AsyncTusRequest.perform",
    "توسكلينت_ريكويست_توس_ريكويست": "tusclient.request.TusRequest",
    "توسكلينت_ريكويست_توس_ريكويست_بيرفورم": "tusclient.request.TusRequest.perform",
    "توسكلينت_ريكويست_كاتش_ريكويستس_خطأ": "tusclient.request.catch_requests_error",
    "توسكلينت_ستوراج_فيليستوراج_ملف_ستوراج": "tusclient.storage.filestorage.FileStorage",
    "توسكلينت_ستوراج_فيليستوراج_ملف_ستوراج_أغلق": "tusclient.storage.filestorage.FileStorage.close",
    "توسكلينت_ستوراج_فيليستوراج_ملف_ستوراج_احذف_عنصر": "tusclient.storage.filestorage.FileStorage.remove_item",
    "توسكلينت_ستوراج_فيليستوراج_ملف_ستوراج_جلب_عنصر": "tusclient.storage.filestorage.FileStorage.get_item",
    "توسكلينت_ستوراج_فيليستوراج_ملف_ستوراج_ضبط_عنصر": "tusclient.storage.filestorage.FileStorage.set_item",
    "توسكلينت_ستوراج_ينتيرفاك_ستوراج": "tusclient.storage.interface.Storage",
    "توسكلينت_ستوراج_ينتيرفاك_ستوراج_احذف_عنصر": "tusclient.storage.interface.Storage.remove_item",
    "توسكلينت_ستوراج_ينتيرفاك_ستوراج_جلب_عنصر": "tusclient.storage.interface.Storage.get_item",
    "توسكلينت_ستوراج_ينتيرفاك_ستوراج_ضبط_عنصر": "tusclient.storage.interface.Storage.set_item",
    "توسكلينت_فينجيربرينت_فينجيربرينت_فينجيربرينت": "tusclient.fingerprint.fingerprint.Fingerprint",
    "توسكلينت_فينجيربرينت_فينجيربرينت_فينجيربرينت_جلب_فينجيربرينت": "tusclient.fingerprint.fingerprint.Fingerprint.get_fingerprint",
    "توسكلينت_فينجيربرينت_ينتيرفاك_فينجيربرينت": "tusclient.fingerprint.interface.Fingerprint",
    "توسكلينت_فينجيربرينت_ينتيرفاك_فينجيربرينت_جلب_فينجيربرينت": "tusclient.fingerprint.interface.Fingerprint.get_fingerprint",
    "توسكلينت_كلينت_توس_كلينت": "tusclient.client.TusClient",
    "توسكلينت_كلينت_توس_كلينت_اسينك_وبلودير": "tusclient.client.TusClient.async_uploader",
    "توسكلينت_كلينت_توس_كلينت_ضبط_هيديرس": "tusclient.client.TusClient.set_headers",
    "توسكلينت_كلينت_توس_كلينت_وبلودير": "tusclient.client.TusClient.uploader",
    "توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير": "tusclient.uploader.baseuploader.BaseUploader",
    "توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_جلب_ريكويست_طول": "tusclient.uploader.baseuploader.BaseUploader.get_request_length",
    "توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_جلب_ملف_تدفق": "tusclient.uploader.baseuploader.BaseUploader.get_file_stream",
    "توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_جلب_ملف_حجم": "tusclient.uploader.baseuploader.BaseUploader.get_file_size",
    "توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_جلب_هيديرس": "tusclient.uploader.baseuploader.BaseUploader.get_headers",
    "توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_جلب_ورل_كريتيون_هيديرس": "tusclient.uploader.baseuploader.BaseUploader.get_url_creation_headers",
    "توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_جلب_وفسيت": "tusclient.uploader.baseuploader.BaseUploader.get_offset",
    "توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_ضبط_ورل": "tusclient.uploader.baseuploader.BaseUploader.set_url",
    "توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_ينكود_ميتاداتا": "tusclient.uploader.baseuploader.BaseUploader.encode_metadata",
    "توسكلينت_وبلودير_وبلودير_اسينك_وبلودير": "tusclient.uploader.uploader.AsyncUploader",
    "توسكلينت_وبلودير_وبلودير_اسينك_وبلودير_إنشاء_ورل": "tusclient.uploader.uploader.AsyncUploader.create_url",
    "توسكلينت_وبلودير_وبلودير_اسينك_وبلودير_وبلود": "tusclient.uploader.uploader.AsyncUploader.upload",
    "توسكلينت_وبلودير_وبلودير_اسينك_وبلودير_وبلود_مقطع": "tusclient.uploader.uploader.AsyncUploader.upload_chunk",
    "توسكلينت_وبلودير_وبلودير_وبلودير": "tusclient.uploader.uploader.Uploader",
    "توسكلينت_وبلودير_وبلودير_وبلودير_إنشاء_ورل": "tusclient.uploader.uploader.Uploader.create_url",
    "توسكلينت_وبلودير_وبلودير_وبلودير_وبلود": "tusclient.uploader.uploader.Uploader.upload",
    "توسكلينت_وبلودير_وبلودير_وبلودير_وبلود_مقطع": "tusclient.uploader.uploader.Uploader.upload_chunk",
    "توسكلينت_يكسيبتيونس_توس_كومونيكاتيون_خطأ": "tusclient.exceptions.TusCommunicationError",
    "توسكلينت_يكسيبتيونس_توس_وبلود_فيليد": "tusclient.exceptions.TusUploadFailed",
}

TUSPY_CONSTS = {
    "توسكلينت_فينجيربرينت_فينجيربرينت_فينجيربرينت_BLOCK_SIZE": "tusclient.fingerprint.fingerprint.Fingerprint.BLOCK_SIZE",
    "توسكلينت_وبلودير_باسيوبلودير_TYPE_تشيكينج": "tusclient.uploader.baseuploader.TYPE_CHECKING",
    "توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_افتراضي_CHUNK_SIZE": "tusclient.uploader.baseuploader.BaseUploader.DEFAULT_CHUNK_SIZE",
    "توسكلينت_وبلودير_باسيوبلودير_أقصى_حجم": "tusclient.uploader.baseuploader.MAXSIZE",
}

IMPORT_MODULES = ['tusclient', 'tusclient.client', 'tusclient.exceptions', 'tusclient.fingerprint.fingerprint', 'tusclient.fingerprint.interface', 'tusclient.request', 'tusclient.storage.filestorage', 'tusclient.storage.interface', 'tusclient.uploader.baseuploader', 'tusclient.uploader.uploader']
IMPORT_CHECK = r"(?<![\w.])(?:tusclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TUSPY_HELP = [
    "# tuspy - مكتبة tusclient للغة APL",
]

_TUSPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tuspy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TUSPY_CONSTS:
        return TUSPY_CONSTS[word]
    if word in TUSPY_FUNCS:
        return TUSPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TUSPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TUSPY_TOKEN.sub(_tuspy_replace, text)
