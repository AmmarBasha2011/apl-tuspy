Last updated: 2026-12-04

# مكتبة tuspy للغة APL

مكتبة tusclient للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tusclient`.

## التثبيت

```
عمار مكتبة تحميل tuspy
```

أو من داخل مشروعك:

```apl
استورد tusclient
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tusclient`، فلازم تكون متسطبة:

```
pip install tuspy
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 43، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `توسكلينت_ريكويست_أساس_توس_ريكويست` | `tusclient.request.BaseTusRequest` | دالة |
| `توسكلينت_ريكويست_أساس_توس_ريكويست_أضف_تشيكسوم` | `tusclient.request.BaseTusRequest.add_checksum` | دالة |
| `توسكلينت_ريكويست_اسينك_توس_ريكويست` | `tusclient.request.AsyncTusRequest` | دالة |
| `توسكلينت_ريكويست_اسينك_توس_ريكويست_بيرفورم` | `tusclient.request.AsyncTusRequest.perform` | دالة |
| `توسكلينت_ريكويست_توس_ريكويست` | `tusclient.request.TusRequest` | دالة |
| `توسكلينت_ريكويست_توس_ريكويست_بيرفورم` | `tusclient.request.TusRequest.perform` | دالة |
| `توسكلينت_ريكويست_كاتش_ريكويستس_خطأ` | `tusclient.request.catch_requests_error` | دالة |
| `توسكلينت_ستوراج_فيليستوراج_ملف_ستوراج` | `tusclient.storage.filestorage.FileStorage` | دالة |
| `توسكلينت_ستوراج_فيليستوراج_ملف_ستوراج_أغلق` | `tusclient.storage.filestorage.FileStorage.close` | دالة |
| `توسكلينت_ستوراج_فيليستوراج_ملف_ستوراج_احذف_عنصر` | `tusclient.storage.filestorage.FileStorage.remove_item` | دالة |
| `توسكلينت_ستوراج_فيليستوراج_ملف_ستوراج_جلب_عنصر` | `tusclient.storage.filestorage.FileStorage.get_item` | دالة |
| `توسكلينت_ستوراج_فيليستوراج_ملف_ستوراج_ضبط_عنصر` | `tusclient.storage.filestorage.FileStorage.set_item` | دالة |
| `توسكلينت_ستوراج_ينتيرفاك_ستوراج` | `tusclient.storage.interface.Storage` | دالة |
| `توسكلينت_ستوراج_ينتيرفاك_ستوراج_احذف_عنصر` | `tusclient.storage.interface.Storage.remove_item` | دالة |
| `توسكلينت_ستوراج_ينتيرفاك_ستوراج_جلب_عنصر` | `tusclient.storage.interface.Storage.get_item` | دالة |
| `توسكلينت_ستوراج_ينتيرفاك_ستوراج_ضبط_عنصر` | `tusclient.storage.interface.Storage.set_item` | دالة |
| `توسكلينت_فينجيربرينت_فينجيربرينت_فينجيربرينت` | `tusclient.fingerprint.fingerprint.Fingerprint` | دالة |
| `توسكلينت_فينجيربرينت_فينجيربرينت_فينجيربرينت_جلب_فينجيربرينت` | `tusclient.fingerprint.fingerprint.Fingerprint.get_fingerprint` | دالة |
| `توسكلينت_فينجيربرينت_ينتيرفاك_فينجيربرينت` | `tusclient.fingerprint.interface.Fingerprint` | دالة |
| `توسكلينت_فينجيربرينت_ينتيرفاك_فينجيربرينت_جلب_فينجيربرينت` | `tusclient.fingerprint.interface.Fingerprint.get_fingerprint` | دالة |
| `توسكلينت_كلينت_توس_كلينت` | `tusclient.client.TusClient` | دالة |
| `توسكلينت_كلينت_توس_كلينت_اسينك_وبلودير` | `tusclient.client.TusClient.async_uploader` | دالة |
| `توسكلينت_كلينت_توس_كلينت_ضبط_هيديرس` | `tusclient.client.TusClient.set_headers` | دالة |
| `توسكلينت_كلينت_توس_كلينت_وبلودير` | `tusclient.client.TusClient.uploader` | دالة |
| `توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير` | `tusclient.uploader.baseuploader.BaseUploader` | دالة |
| `توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_جلب_ريكويست_طول` | `tusclient.uploader.baseuploader.BaseUploader.get_request_length` | دالة |
| `توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_جلب_ملف_تدفق` | `tusclient.uploader.baseuploader.BaseUploader.get_file_stream` | دالة |
| `توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_جلب_ملف_حجم` | `tusclient.uploader.baseuploader.BaseUploader.get_file_size` | دالة |
| `توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_جلب_هيديرس` | `tusclient.uploader.baseuploader.BaseUploader.get_headers` | دالة |
| `توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_جلب_ورل_كريتيون_هيديرس` | `tusclient.uploader.baseuploader.BaseUploader.get_url_creation_headers` | دالة |
| `توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_جلب_وفسيت` | `tusclient.uploader.baseuploader.BaseUploader.get_offset` | دالة |
| `توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_ضبط_ورل` | `tusclient.uploader.baseuploader.BaseUploader.set_url` | دالة |
| `توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_ينكود_ميتاداتا` | `tusclient.uploader.baseuploader.BaseUploader.encode_metadata` | دالة |
| `توسكلينت_وبلودير_وبلودير_اسينك_وبلودير` | `tusclient.uploader.uploader.AsyncUploader` | دالة |
| `توسكلينت_وبلودير_وبلودير_اسينك_وبلودير_إنشاء_ورل` | `tusclient.uploader.uploader.AsyncUploader.create_url` | دالة |
| `توسكلينت_وبلودير_وبلودير_اسينك_وبلودير_وبلود` | `tusclient.uploader.uploader.AsyncUploader.upload` | دالة |
| `توسكلينت_وبلودير_وبلودير_اسينك_وبلودير_وبلود_مقطع` | `tusclient.uploader.uploader.AsyncUploader.upload_chunk` | دالة |
| `توسكلينت_وبلودير_وبلودير_وبلودير` | `tusclient.uploader.uploader.Uploader` | دالة |
| `توسكلينت_وبلودير_وبلودير_وبلودير_إنشاء_ورل` | `tusclient.uploader.uploader.Uploader.create_url` | دالة |
| `توسكلينت_وبلودير_وبلودير_وبلودير_وبلود` | `tusclient.uploader.uploader.Uploader.upload` | دالة |
| `توسكلينت_وبلودير_وبلودير_وبلودير_وبلود_مقطع` | `tusclient.uploader.uploader.Uploader.upload_chunk` | دالة |
| `توسكلينت_يكسيبتيونس_توس_كومونيكاتيون_خطأ` | `tusclient.exceptions.TusCommunicationError` | دالة |
| `توسكلينت_يكسيبتيونس_توس_وبلود_فيليد` | `tusclient.exceptions.TusUploadFailed` | دالة |
| `توسكلينت_فينجيربرينت_فينجيربرينت_فينجيربرينت_BLOCK_SIZE` | `tusclient.fingerprint.fingerprint.Fingerprint.BLOCK_SIZE` | ثابت |
| `توسكلينت_وبلودير_باسيوبلودير_TYPE_تشيكينج` | `tusclient.uploader.baseuploader.TYPE_CHECKING` | ثابت |
| `توسكلينت_وبلودير_باسيوبلودير_أساس_وبلودير_افتراضي_CHUNK_SIZE` | `tusclient.uploader.baseuploader.BaseUploader.DEFAULT_CHUNK_SIZE` | ثابت |
| `توسكلينت_وبلودير_باسيوبلودير_أقصى_حجم` | `tusclient.uploader.baseuploader.MAXSIZE` | ثابت |
