# مكتبة pocketbase للغة APL

مكتبة pocketbase للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pocketbase`.

## التثبيت

```
عمار مكتبة تحميل pocketbase
```

أو من داخل مشروعك:

```apl
استورد pocketbase
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pocketbase`، فلازم تكون متسطبة:

```
pip install pocketbase
```

## الكلمات اللي بتضيفها

**148 عنصراً عربياً** (الدوال: 143، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوكيتباس_بوكيت_أساس` | `pocketbase.PocketBase` | دالة |
| `بوكيتباس_ستوريس_أساس_اوث_ستور_أساس_اوث_ستور` | `pocketbase.stores.base_auth_store.BaseAuthStore` | دالة |
| `بوكيتباس_ستوريس_أساس_اوث_ستور_أساس_اوث_ستور_امسح` | `pocketbase.stores.base_auth_store.BaseAuthStore.clear` | دالة |
| `بوكيتباس_ستوريس_أساس_اوث_ستور_أساس_اوث_ستور_ساف` | `pocketbase.stores.base_auth_store.BaseAuthStore.save` | دالة |
| `بوكيتباس_ستوريس_أساس_اوث_ستور_أساس_اوث_ستور_عند_تشانج` | `pocketbase.stores.base_auth_store.BaseAuthStore.on_change` | دالة |
| `بوكيتباس_ستوريس_أساس_اوث_ستور_اوث_ستور_بروتوكول` | `pocketbase.stores.base_auth_store.AuthStoreProtocol` | دالة |
| `بوكيتباس_ستوريس_أساس_اوث_ستور_اوث_ستور_بروتوكول_امسح` | `pocketbase.stores.base_auth_store.AuthStoreProtocol.clear` | دالة |
| `بوكيتباس_ستوريس_أساس_اوث_ستور_اوث_ستور_بروتوكول_ساف` | `pocketbase.stores.base_auth_store.AuthStoreProtocol.save` | دالة |
| `بوكيتباس_ستوريس_لوكال_اوث_ستور_لوكال_اوث_ستور` | `pocketbase.stores.local_auth_store.LocalAuthStore` | دالة |
| `بوكيتباس_ستوريس_لوكال_اوث_ستور_لوكال_اوث_ستور_امسح` | `pocketbase.stores.local_auth_store.LocalAuthStore.clear` | دالة |
| `بوكيتباس_ستوريس_لوكال_اوث_ستور_لوكال_اوث_ستور_ساف` | `pocketbase.stores.local_auth_store.LocalAuthStore.save` | دالة |
| `بوكيتباس_سيرفيسيس_أساس_سيرفيك_أساس_سيرفيك` | `pocketbase.services.base_service.BaseService` | دالة |
| `بوكيتباس_سيرفيسيس_باتش_سيرفيك_باتش_ريكويست` | `pocketbase.services.batch_service.BatchRequest` | دالة |
| `بوكيتباس_سيرفيسيس_باتش_سيرفيك_باتش_ريكويست_نتيجة` | `pocketbase.services.batch_service.BatchRequestResult` | دالة |
| `بوكيتباس_سيرفيسيس_باتش_سيرفيك_باتش_سيرفيك` | `pocketbase.services.batch_service.BatchService` | دالة |
| `بوكيتباس_سيرفيسيس_باتش_سيرفيك_باتش_سيرفيك_سيند` | `pocketbase.services.batch_service.BatchService.send` | دالة |
| `بوكيتباس_سيرفيسيس_باتش_سيرفيك_باتش_سيرفيك_كوليكتيون` | `pocketbase.services.batch_service.BatchService.collection` | دالة |
| `بوكيتباس_سيرفيسيس_باتش_سيرفيك_سوب_باتش_سيرفيك` | `pocketbase.services.batch_service.SubBatchService` | دالة |
| `بوكيتباس_سيرفيسيس_باتش_سيرفيك_سوب_باتش_سيرفيك_إنشاء` | `pocketbase.services.batch_service.SubBatchService.create` | دالة |
| `بوكيتباس_سيرفيسيس_باتش_سيرفيك_سوب_باتش_سيرفيك_احذف` | `pocketbase.services.batch_service.SubBatchService.delete` | دالة |
| `بوكيتباس_سيرفيسيس_باتش_سيرفيك_سوب_باتش_سيرفيك_حدّث` | `pocketbase.services.batch_service.SubBatchService.update` | دالة |
| `بوكيتباس_سيرفيسيس_باتش_سيرفيك_سوب_باتش_سيرفيك_وبسيرت` | `pocketbase.services.batch_service.SubBatchService.upsert` | دالة |
| `بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك` | `pocketbase.services.backup_service.BackupService` | دالة |
| `بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_إنشاء` | `pocketbase.services.backup_service.BackupService.create` | دالة |
| `بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_احذف` | `pocketbase.services.backup_service.BackupService.delete` | دالة |
| `بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_جلب_دونلود_ورل` | `pocketbase.services.backup_service.BackupService.get_download_url` | دالة |
| `بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_جلب_فول_قائمة` | `pocketbase.services.backup_service.BackupService.get_full_list` | دالة |
| `بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_دونلود` | `pocketbase.services.backup_service.BackupService.download` | دالة |
| `بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_ديكود` | `pocketbase.services.backup_service.BackupService.decode` | دالة |
| `بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_ريستور` | `pocketbase.services.backup_service.BackupService.restore` | دالة |
| `بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_وبلود` | `pocketbase.services.backup_service.BackupService.upload` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_اوث_بروفيدير_معلومات` | `pocketbase.services.record_service.AuthProviderInfo` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_اوث_ميثودس_قائمة` | `pocketbase.services.record_service.AuthMethodsList` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_اوث_ريسبونس` | `pocketbase.services.record_service.RecordAuthResponse` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك` | `pocketbase.services.record_service.RecordService` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_أساس_كرود_مسار` | `pocketbase.services.record_service.RecordService.base_crud_path` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_أساس_كوليكتيون_مسار` | `pocketbase.services.record_service.RecordService.base_collection_path` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_احذف` | `pocketbase.services.record_service.RecordService.delete` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_اوث_ريسبونس` | `pocketbase.services.record_service.RecordService.auth_response` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_اوث_ريفريش` | `pocketbase.services.record_service.RecordService.auth_refresh` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_اوث_ويث_باسورد` | `pocketbase.services.record_service.RecordService.auth_with_password` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_اوث_ويث_وث_2` | `pocketbase.services.record_service.RecordService.auth_with_oauth2` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_حدّث` | `pocketbase.services.record_service.RecordService.update` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_ديكود` | `pocketbase.services.record_service.RecordService.decode` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_ريكويست_باسورد_ريسيت` | `pocketbase.services.record_service.RecordService.request_password_reset` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_ريكويست_فيريفيكاتيون` | `pocketbase.services.record_service.RecordService.request_verification` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_ريكويست_يميل_تشانج` | `pocketbase.services.record_service.RecordService.request_email_change` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_سوبسكريب` | `pocketbase.services.record_service.RecordService.subscribe` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_سوبسكريب_واحد` | `pocketbase.services.record_service.RecordService.subscribe_one` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_قائمة_اوث_ميثودس` | `pocketbase.services.record_service.RecordService.list_auth_methods` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_كونفيرم_باسورد_ريسيت` | `pocketbase.services.record_service.RecordService.confirm_password_reset` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_كونفيرم_فيريفيكاتيون` | `pocketbase.services.record_service.RecordService.confirm_verification` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_كونفيرم_يميل_تشانج` | `pocketbase.services.record_service.RecordService.confirm_email_change` | دالة |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_ونسوبسكريب` | `pocketbase.services.record_service.RecordService.unsubscribe` | دالة |
| `بوكيتباس_سيرفيسيس_ريلتيم_سيرفيك_ريلتيم_سيرفيك` | `pocketbase.services.realtime_service.RealtimeService` | دالة |
| `بوكيتباس_سيرفيسيس_ريلتيم_سيرفيك_ريلتيم_سيرفيك_سوبسكريب` | `pocketbase.services.realtime_service.RealtimeService.subscribe` | دالة |
| `بوكيتباس_سيرفيسيس_ريلتيم_سيرفيك_ريلتيم_سيرفيك_ونسوبسكريب` | `pocketbase.services.realtime_service.RealtimeService.unsubscribe` | دالة |
| `بوكيتباس_سيرفيسيس_ريلتيم_سيرفيك_ريلتيم_سيرفيك_ونسوبسكريب_حسب_بريفيكس` | `pocketbase.services.realtime_service.RealtimeService.unsubscribe_by_prefix` | دالة |
| `بوكيتباس_سيرفيسيس_ريلتيم_سيرفيك_ميساج_بيانات` | `pocketbase.services.realtime_service.MessageData` | دالة |
| `بوكيتباس_سيرفيسيس_س_SSE_كلينت` | `pocketbase.services.sse.SSEClient` | دالة |
| `بوكيتباس_سيرفيسيس_س_SSE_كلينت_أضف_يفينت_ليستينير` | `pocketbase.services.sse.SSEClient.add_event_listener` | دالة |
| `بوكيتباس_سيرفيسيس_س_SSE_كلينت_أغلق` | `pocketbase.services.sse.SSEClient.close` | دالة |
| `بوكيتباس_سيرفيسيس_س_SSE_كلينت_احذف_يفينت_ليستينير` | `pocketbase.services.sse.SSEClient.remove_event_listener` | دالة |
| `بوكيتباس_سيرفيسيس_س_يفينت` | `pocketbase.services.sse.Event` | دالة |
| `بوكيتباس_سيرفيسيس_س_يفينت_لوب` | `pocketbase.services.sse.EventLoop` | دالة |
| `بوكيتباس_سيرفيسيس_س_يفينت_لوب_شغّل` | `pocketbase.services.sse.EventLoop.run` | دالة |
| `بوكيتباس_سيرفيسيس_سجل_سيرفيك_سجل_سيرفيك` | `pocketbase.services.log_service.LogService` | دالة |
| `بوكيتباس_سيرفيسيس_سجل_سيرفيك_سجل_سيرفيك_جلب_إحصاءات` | `pocketbase.services.log_service.LogService.get_stats` | دالة |
| `بوكيتباس_سيرفيسيس_سجل_سيرفيك_سجل_سيرفيك_جلب_قائمة` | `pocketbase.services.log_service.LogService.get_list` | دالة |
| `بوكيتباس_سيرفيسيس_سجل_سيرفيك_سجل_سيرفيك_جلب_واحد` | `pocketbase.services.log_service.LogService.get_one` | دالة |
| `بوكيتباس_سيرفيسيس_سجل_سيرفيك_هاورلي_إحصاءات` | `pocketbase.services.log_service.HourlyStats` | دالة |
| `بوكيتباس_سيرفيسيس_سيتينجس_سيرفيك_سيتينجس_سيرفيك` | `pocketbase.services.settings_service.SettingsService` | دالة |
| `بوكيتباس_سيرفيسيس_سيتينجس_سيرفيك_سيتينجس_سيرفيك_تيست_س_3` | `pocketbase.services.settings_service.SettingsService.test_s3` | دالة |
| `بوكيتباس_سيرفيسيس_سيتينجس_سيرفيك_سيتينجس_سيرفيك_تيست_يميل` | `pocketbase.services.settings_service.SettingsService.test_email` | دالة |
| `بوكيتباس_سيرفيسيس_سيتينجس_سيرفيك_سيتينجس_سيرفيك_جلب_كل` | `pocketbase.services.settings_service.SettingsService.get_all` | دالة |
| `بوكيتباس_سيرفيسيس_سيتينجس_سيرفيك_سيتينجس_سيرفيك_جينيرات_ابل_كلينت_سيكريت` | `pocketbase.services.settings_service.SettingsService.generate_apple_client_secret` | دالة |
| `بوكيتباس_سيرفيسيس_سيتينجس_سيرفيك_سيتينجس_سيرفيك_حدّث` | `pocketbase.services.settings_service.SettingsService.update` | دالة |
| `بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك` | `pocketbase.services.crud_service.CrudService` | دالة |
| `بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_أساس_كرود_مسار` | `pocketbase.services.crud_service.CrudService.base_crud_path` | دالة |
| `بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_إنشاء` | `pocketbase.services.crud_service.CrudService.create` | دالة |
| `بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_احذف` | `pocketbase.services.crud_service.CrudService.delete` | دالة |
| `بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_جلب_أول_قائمة_عنصر` | `pocketbase.services.crud_service.CrudService.get_first_list_item` | دالة |
| `بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_جلب_فول_قائمة` | `pocketbase.services.crud_service.CrudService.get_full_list` | دالة |
| `بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_جلب_قائمة` | `pocketbase.services.crud_service.CrudService.get_list` | دالة |
| `بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_جلب_واحد` | `pocketbase.services.crud_service.CrudService.get_one` | دالة |
| `بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_حدّث` | `pocketbase.services.crud_service.CrudService.update` | دالة |
| `بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_ديكود` | `pocketbase.services.crud_service.CrudService.decode` | دالة |
| `بوكيتباس_سيرفيسيس_كرون_سيرفيك_كرون_جوب` | `pocketbase.services.cron_service.CronJob` | دالة |
| `بوكيتباس_سيرفيسيس_كرون_سيرفيك_كرون_سيرفيك` | `pocketbase.services.cron_service.CronService` | دالة |
| `بوكيتباس_سيرفيسيس_كرون_سيرفيك_كرون_سيرفيك_جلب_فول_قائمة` | `pocketbase.services.cron_service.CronService.get_full_list` | دالة |
| `بوكيتباس_سيرفيسيس_كرون_سيرفيك_كرون_سيرفيك_شغّل` | `pocketbase.services.cron_service.CronService.run` | دالة |
| `بوكيتباس_سيرفيسيس_كوليكتيون_سيرفيك_كوليكتيون_سيرفيك` | `pocketbase.services.collection_service.CollectionService` | دالة |
| `بوكيتباس_سيرفيسيس_كوليكتيون_سيرفيك_كوليكتيون_سيرفيك_أساس_كرود_مسار` | `pocketbase.services.collection_service.CollectionService.base_crud_path` | دالة |
| `بوكيتباس_سيرفيسيس_كوليكتيون_سيرفيك_كوليكتيون_سيرفيك_ديكود` | `pocketbase.services.collection_service.CollectionService.decode` | دالة |
| `بوكيتباس_سيرفيسيس_كوليكتيون_سيرفيك_كوليكتيون_سيرفيك_يمبورت_كوليكتيونس` | `pocketbase.services.collection_service.CollectionService.import_collections` | دالة |
| `بوكيتباس_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك` | `pocketbase.services.file_service.FileService` | دالة |
| `بوكيتباس_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_جلب_توكين` | `pocketbase.services.file_service.FileService.get_token` | دالة |
| `بوكيتباس_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_جلب_ورل` | `pocketbase.services.file_service.FileService.get_url` | دالة |
| `بوكيتباس_سيرفيسيس_هيلث_سيرفيك_هيلث_تشيك_ريسبونس` | `pocketbase.services.health_service.HealthCheckResponse` | دالة |
| `بوكيتباس_سيرفيسيس_هيلث_سيرفيك_هيلث_سيرفيك` | `pocketbase.services.health_service.HealthService` | دالة |
| `بوكيتباس_سيرفيسيس_هيلث_سيرفيك_هيلث_سيرفيك_تشيك` | `pocketbase.services.health_service.HealthService.check` | دالة |
| `بوكيتباس_كلينت_كلينت` | `pocketbase.client.Client` | دالة |
| `بوكيتباس_كلينت_كلينت_إنشاء_باتش` | `pocketbase.client.Client.create_batch` | دالة |
| `بوكيتباس_كلينت_كلينت_بويلد_ورل` | `pocketbase.client.Client.build_url` | دالة |
| `بوكيتباس_كلينت_كلينت_جلب_ملف_توكين` | `pocketbase.client.Client.get_file_token` | دالة |
| `بوكيتباس_كلينت_كلينت_جلب_ملف_ورل` | `pocketbase.client.Client.get_file_url` | دالة |
| `بوكيتباس_كلينت_كلينت_سيند` | `pocketbase.client.Client.send` | دالة |
| `بوكيتباس_كلينت_كلينت_سيند_راو` | `pocketbase.client.Client.send_raw` | دالة |
| `بوكيتباس_كلينت_كلينت_صفّي` | `pocketbase.client.Client.filter` | دالة |
| `بوكيتباس_كلينت_كلينت_كوليكتيون` | `pocketbase.client.Client.collection` | دالة |
| `بوكيتباس_موديلس_أساس_موديل_أساس_موديل` | `pocketbase.models.base_model.BaseModel` | دالة |
| `بوكيتباس_موديلس_أساس_موديل_أساس_موديل_حمّل` | `pocketbase.models.base_model.BaseModel.load` | دالة |
| `بوكيتباس_موديلس_أساس_موديل_موديل` | `pocketbase.models.base_model.Model` | دالة |
| `بوكيتباس_موديلس_أساس_موديل_موديل_حمّل` | `pocketbase.models.base_model.Model.load` | دالة |
| `بوكيتباس_موديلس_باكوبس_باكوب` | `pocketbase.models.backups.Backup` | دالة |
| `بوكيتباس_موديلس_باكوبس_باكوب_حمّل` | `pocketbase.models.backups.Backup.load` | دالة |
| `بوكيتباس_موديلس_ريكورد_ريكورد` | `pocketbase.models.record.Record` | دالة |
| `بوكيتباس_موديلس_ريكورد_ريكورد_بارس_يكسبانديد` | `pocketbase.models.record.Record.parse_expanded` | دالة |
| `بوكيتباس_موديلس_ريكورد_ريكورد_حمّل` | `pocketbase.models.record.Record.load` | دالة |
| `بوكيتباس_موديلس_ريكورد_ريكورد_حمّل_يكسبانديد` | `pocketbase.models.record.Record.load_expanded` | دالة |
| `بوكيتباس_موديلس_قائمة_نتيجة_قائمة_نتيجة` | `pocketbase.models.list_result.ListResult` | دالة |
| `بوكيتباس_موديلس_كوليكتيون_فيلد_كوليكتيون_فيلد` | `pocketbase.models.collection_field.CollectionField` | دالة |
| `بوكيتباس_موديلس_كوليكتيون_كوليكتيون` | `pocketbase.models.collection.Collection` | دالة |
| `بوكيتباس_موديلس_كوليكتيون_كوليكتيون_حمّل` | `pocketbase.models.collection.Collection.load` | دالة |
| `بوكيتباس_موديلس_كوليكتيون_كوليكتيون_هل_أساس` | `pocketbase.models.collection.Collection.is_base` | دالة |
| `بوكيتباس_موديلس_كوليكتيون_كوليكتيون_هل_اوث` | `pocketbase.models.collection.Collection.is_auth` | دالة |
| `بوكيتباس_موديلس_كوليكتيون_كوليكتيون_هل_سينجل` | `pocketbase.models.collection.Collection.is_single` | دالة |
| `بوكيتباس_موديلس_لوجس_سجل_ريكويست` | `pocketbase.models.logs.LogRequest` | دالة |
| `بوكيتباس_موديلس_لوجس_سجل_ريكويست_حمّل` | `pocketbase.models.logs.LogRequest.load` | دالة |
| `بوكيتباس_موديلس_لوجس_سجل_موديل` | `pocketbase.models.logs.LogModel` | دالة |
| `بوكيتباس_موديلس_لوجس_سجل_موديل_حمّل` | `pocketbase.models.logs.LogModel.load` | دالة |
| `بوكيتباس_موديلس_ملف_وبلود_ملف_وبلود` | `pocketbase.models.file_upload.FileUpload` | دالة |
| `بوكيتباس_موديلس_ملف_وبلود_ملف_وبلود_جلب` | `pocketbase.models.file_upload.FileUpload.get` | دالة |
| `بوكيتباس_موديلس_يكستيرنال_اوث_يكستيرنال_اوث` | `pocketbase.models.external_auth.ExternalAuth` | دالة |
| `بوكيتباس_موديلس_يكستيرنال_اوث_يكستيرنال_اوث_حمّل` | `pocketbase.models.external_auth.ExternalAuth.load` | دالة |
| `بوكيتباس_وتيلس_إلى_تاريخ_ووقت` | `pocketbase.utils.to_datetime` | دالة |
| `بوكيتباس_وتيلس_جلب_توكين_بيلود` | `pocketbase.utils.get_token_payload` | دالة |
| `بوكيتباس_وتيلس_ديبريكاتيد` | `pocketbase.utils.deprecated` | دالة |
| `بوكيتباس_وتيلس_فاليدات_توكين` | `pocketbase.utils.validate_token` | دالة |
| `بوكيتباس_وتيلس_كاميل_إلى_سناك` | `pocketbase.utils.camel_to_snake` | دالة |
| `بوكيتباس_وتيلس_نورماليز_أساس_64` | `pocketbase.utils.normalize_base64` | دالة |
| `بوكيتباس_وتيلس_هل_توكين_منتهي` | `pocketbase.utils.is_token_expired` | دالة |
| `بوكيتباس_يرورس_كلينت_ريسبونس_خطأ` | `pocketbase.errors.ClientResponseError` | دالة |
| `بوكيتباس_سيرفيسيس_أساس_سيرفيك_TYPE_تشيكينج` | `pocketbase.services.base_service.TYPE_CHECKING` | ثابت |
| `بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_TYPE_تشيكينج` | `pocketbase.services.record_service.TYPE_CHECKING` | ثابت |
| `بوكيتباس_سيرفيسيس_ريلتيم_سيرفيك_TYPE_تشيكينج` | `pocketbase.services.realtime_service.TYPE_CHECKING` | ثابت |
| `بوكيتباس_سيرفيسيس_س_يفينت_لوب_FIELD_سيباراتور` | `pocketbase.services.sse.EventLoop.FIELD_SEPARATOR` | ثابت |
| `بوكيتباس_كلينت_TYPE_تشيكينج` | `pocketbase.client.TYPE_CHECKING` | ثابت |
