"""مولّد تلقائياً — مكتبة pocketbase لـ APL.

مكتبة pocketbase للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pocketbase، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POCKETBASE_FUNCS = {
    "بوكيتباس_بوكيت_أساس": "pocketbase.PocketBase",
    "بوكيتباس_ستوريس_أساس_اوث_ستور_أساس_اوث_ستور": "pocketbase.stores.base_auth_store.BaseAuthStore",
    "بوكيتباس_ستوريس_أساس_اوث_ستور_أساس_اوث_ستور_امسح": "pocketbase.stores.base_auth_store.BaseAuthStore.clear",
    "بوكيتباس_ستوريس_أساس_اوث_ستور_أساس_اوث_ستور_ساف": "pocketbase.stores.base_auth_store.BaseAuthStore.save",
    "بوكيتباس_ستوريس_أساس_اوث_ستور_أساس_اوث_ستور_عند_تشانج": "pocketbase.stores.base_auth_store.BaseAuthStore.on_change",
    "بوكيتباس_ستوريس_أساس_اوث_ستور_اوث_ستور_بروتوكول": "pocketbase.stores.base_auth_store.AuthStoreProtocol",
    "بوكيتباس_ستوريس_أساس_اوث_ستور_اوث_ستور_بروتوكول_امسح": "pocketbase.stores.base_auth_store.AuthStoreProtocol.clear",
    "بوكيتباس_ستوريس_أساس_اوث_ستور_اوث_ستور_بروتوكول_ساف": "pocketbase.stores.base_auth_store.AuthStoreProtocol.save",
    "بوكيتباس_ستوريس_لوكال_اوث_ستور_لوكال_اوث_ستور": "pocketbase.stores.local_auth_store.LocalAuthStore",
    "بوكيتباس_ستوريس_لوكال_اوث_ستور_لوكال_اوث_ستور_امسح": "pocketbase.stores.local_auth_store.LocalAuthStore.clear",
    "بوكيتباس_ستوريس_لوكال_اوث_ستور_لوكال_اوث_ستور_ساف": "pocketbase.stores.local_auth_store.LocalAuthStore.save",
    "بوكيتباس_سيرفيسيس_أساس_سيرفيك_أساس_سيرفيك": "pocketbase.services.base_service.BaseService",
    "بوكيتباس_سيرفيسيس_باتش_سيرفيك_باتش_ريكويست": "pocketbase.services.batch_service.BatchRequest",
    "بوكيتباس_سيرفيسيس_باتش_سيرفيك_باتش_ريكويست_نتيجة": "pocketbase.services.batch_service.BatchRequestResult",
    "بوكيتباس_سيرفيسيس_باتش_سيرفيك_باتش_سيرفيك": "pocketbase.services.batch_service.BatchService",
    "بوكيتباس_سيرفيسيس_باتش_سيرفيك_باتش_سيرفيك_سيند": "pocketbase.services.batch_service.BatchService.send",
    "بوكيتباس_سيرفيسيس_باتش_سيرفيك_باتش_سيرفيك_كوليكتيون": "pocketbase.services.batch_service.BatchService.collection",
    "بوكيتباس_سيرفيسيس_باتش_سيرفيك_سوب_باتش_سيرفيك": "pocketbase.services.batch_service.SubBatchService",
    "بوكيتباس_سيرفيسيس_باتش_سيرفيك_سوب_باتش_سيرفيك_إنشاء": "pocketbase.services.batch_service.SubBatchService.create",
    "بوكيتباس_سيرفيسيس_باتش_سيرفيك_سوب_باتش_سيرفيك_احذف": "pocketbase.services.batch_service.SubBatchService.delete",
    "بوكيتباس_سيرفيسيس_باتش_سيرفيك_سوب_باتش_سيرفيك_حدّث": "pocketbase.services.batch_service.SubBatchService.update",
    "بوكيتباس_سيرفيسيس_باتش_سيرفيك_سوب_باتش_سيرفيك_وبسيرت": "pocketbase.services.batch_service.SubBatchService.upsert",
    "بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك": "pocketbase.services.backup_service.BackupService",
    "بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_إنشاء": "pocketbase.services.backup_service.BackupService.create",
    "بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_احذف": "pocketbase.services.backup_service.BackupService.delete",
    "بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_جلب_دونلود_ورل": "pocketbase.services.backup_service.BackupService.get_download_url",
    "بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_جلب_فول_قائمة": "pocketbase.services.backup_service.BackupService.get_full_list",
    "بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_دونلود": "pocketbase.services.backup_service.BackupService.download",
    "بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_ديكود": "pocketbase.services.backup_service.BackupService.decode",
    "بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_ريستور": "pocketbase.services.backup_service.BackupService.restore",
    "بوكيتباس_سيرفيسيس_باكوب_سيرفيك_باكوب_سيرفيك_وبلود": "pocketbase.services.backup_service.BackupService.upload",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_اوث_بروفيدير_معلومات": "pocketbase.services.record_service.AuthProviderInfo",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_اوث_ميثودس_قائمة": "pocketbase.services.record_service.AuthMethodsList",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_اوث_ريسبونس": "pocketbase.services.record_service.RecordAuthResponse",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك": "pocketbase.services.record_service.RecordService",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_أساس_كرود_مسار": "pocketbase.services.record_service.RecordService.base_crud_path",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_أساس_كوليكتيون_مسار": "pocketbase.services.record_service.RecordService.base_collection_path",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_احذف": "pocketbase.services.record_service.RecordService.delete",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_اوث_ريسبونس": "pocketbase.services.record_service.RecordService.auth_response",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_اوث_ريفريش": "pocketbase.services.record_service.RecordService.auth_refresh",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_اوث_ويث_باسورد": "pocketbase.services.record_service.RecordService.auth_with_password",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_اوث_ويث_وث_2": "pocketbase.services.record_service.RecordService.auth_with_oauth2",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_حدّث": "pocketbase.services.record_service.RecordService.update",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_ديكود": "pocketbase.services.record_service.RecordService.decode",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_ريكويست_باسورد_ريسيت": "pocketbase.services.record_service.RecordService.request_password_reset",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_ريكويست_فيريفيكاتيون": "pocketbase.services.record_service.RecordService.request_verification",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_ريكويست_يميل_تشانج": "pocketbase.services.record_service.RecordService.request_email_change",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_سوبسكريب": "pocketbase.services.record_service.RecordService.subscribe",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_سوبسكريب_واحد": "pocketbase.services.record_service.RecordService.subscribe_one",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_قائمة_اوث_ميثودس": "pocketbase.services.record_service.RecordService.list_auth_methods",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_كونفيرم_باسورد_ريسيت": "pocketbase.services.record_service.RecordService.confirm_password_reset",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_كونفيرم_فيريفيكاتيون": "pocketbase.services.record_service.RecordService.confirm_verification",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_كونفيرم_يميل_تشانج": "pocketbase.services.record_service.RecordService.confirm_email_change",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_ريكورد_سيرفيك_ونسوبسكريب": "pocketbase.services.record_service.RecordService.unsubscribe",
    "بوكيتباس_سيرفيسيس_ريلتيم_سيرفيك_ريلتيم_سيرفيك": "pocketbase.services.realtime_service.RealtimeService",
    "بوكيتباس_سيرفيسيس_ريلتيم_سيرفيك_ريلتيم_سيرفيك_سوبسكريب": "pocketbase.services.realtime_service.RealtimeService.subscribe",
    "بوكيتباس_سيرفيسيس_ريلتيم_سيرفيك_ريلتيم_سيرفيك_ونسوبسكريب": "pocketbase.services.realtime_service.RealtimeService.unsubscribe",
    "بوكيتباس_سيرفيسيس_ريلتيم_سيرفيك_ريلتيم_سيرفيك_ونسوبسكريب_حسب_بريفيكس": "pocketbase.services.realtime_service.RealtimeService.unsubscribe_by_prefix",
    "بوكيتباس_سيرفيسيس_ريلتيم_سيرفيك_ميساج_بيانات": "pocketbase.services.realtime_service.MessageData",
    "بوكيتباس_سيرفيسيس_س_SSE_كلينت": "pocketbase.services.sse.SSEClient",
    "بوكيتباس_سيرفيسيس_س_SSE_كلينت_أضف_يفينت_ليستينير": "pocketbase.services.sse.SSEClient.add_event_listener",
    "بوكيتباس_سيرفيسيس_س_SSE_كلينت_أغلق": "pocketbase.services.sse.SSEClient.close",
    "بوكيتباس_سيرفيسيس_س_SSE_كلينت_احذف_يفينت_ليستينير": "pocketbase.services.sse.SSEClient.remove_event_listener",
    "بوكيتباس_سيرفيسيس_س_يفينت": "pocketbase.services.sse.Event",
    "بوكيتباس_سيرفيسيس_س_يفينت_لوب": "pocketbase.services.sse.EventLoop",
    "بوكيتباس_سيرفيسيس_س_يفينت_لوب_شغّل": "pocketbase.services.sse.EventLoop.run",
    "بوكيتباس_سيرفيسيس_سجل_سيرفيك_سجل_سيرفيك": "pocketbase.services.log_service.LogService",
    "بوكيتباس_سيرفيسيس_سجل_سيرفيك_سجل_سيرفيك_جلب_إحصاءات": "pocketbase.services.log_service.LogService.get_stats",
    "بوكيتباس_سيرفيسيس_سجل_سيرفيك_سجل_سيرفيك_جلب_قائمة": "pocketbase.services.log_service.LogService.get_list",
    "بوكيتباس_سيرفيسيس_سجل_سيرفيك_سجل_سيرفيك_جلب_واحد": "pocketbase.services.log_service.LogService.get_one",
    "بوكيتباس_سيرفيسيس_سجل_سيرفيك_هاورلي_إحصاءات": "pocketbase.services.log_service.HourlyStats",
    "بوكيتباس_سيرفيسيس_سيتينجس_سيرفيك_سيتينجس_سيرفيك": "pocketbase.services.settings_service.SettingsService",
    "بوكيتباس_سيرفيسيس_سيتينجس_سيرفيك_سيتينجس_سيرفيك_تيست_س_3": "pocketbase.services.settings_service.SettingsService.test_s3",
    "بوكيتباس_سيرفيسيس_سيتينجس_سيرفيك_سيتينجس_سيرفيك_تيست_يميل": "pocketbase.services.settings_service.SettingsService.test_email",
    "بوكيتباس_سيرفيسيس_سيتينجس_سيرفيك_سيتينجس_سيرفيك_جلب_كل": "pocketbase.services.settings_service.SettingsService.get_all",
    "بوكيتباس_سيرفيسيس_سيتينجس_سيرفيك_سيتينجس_سيرفيك_جينيرات_ابل_كلينت_سيكريت": "pocketbase.services.settings_service.SettingsService.generate_apple_client_secret",
    "بوكيتباس_سيرفيسيس_سيتينجس_سيرفيك_سيتينجس_سيرفيك_حدّث": "pocketbase.services.settings_service.SettingsService.update",
    "بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك": "pocketbase.services.crud_service.CrudService",
    "بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_أساس_كرود_مسار": "pocketbase.services.crud_service.CrudService.base_crud_path",
    "بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_إنشاء": "pocketbase.services.crud_service.CrudService.create",
    "بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_احذف": "pocketbase.services.crud_service.CrudService.delete",
    "بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_جلب_أول_قائمة_عنصر": "pocketbase.services.crud_service.CrudService.get_first_list_item",
    "بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_جلب_فول_قائمة": "pocketbase.services.crud_service.CrudService.get_full_list",
    "بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_جلب_قائمة": "pocketbase.services.crud_service.CrudService.get_list",
    "بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_جلب_واحد": "pocketbase.services.crud_service.CrudService.get_one",
    "بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_حدّث": "pocketbase.services.crud_service.CrudService.update",
    "بوكيتباس_سيرفيسيس_كرود_سيرفيك_كرود_سيرفيك_ديكود": "pocketbase.services.crud_service.CrudService.decode",
    "بوكيتباس_سيرفيسيس_كرون_سيرفيك_كرون_جوب": "pocketbase.services.cron_service.CronJob",
    "بوكيتباس_سيرفيسيس_كرون_سيرفيك_كرون_سيرفيك": "pocketbase.services.cron_service.CronService",
    "بوكيتباس_سيرفيسيس_كرون_سيرفيك_كرون_سيرفيك_جلب_فول_قائمة": "pocketbase.services.cron_service.CronService.get_full_list",
    "بوكيتباس_سيرفيسيس_كرون_سيرفيك_كرون_سيرفيك_شغّل": "pocketbase.services.cron_service.CronService.run",
    "بوكيتباس_سيرفيسيس_كوليكتيون_سيرفيك_كوليكتيون_سيرفيك": "pocketbase.services.collection_service.CollectionService",
    "بوكيتباس_سيرفيسيس_كوليكتيون_سيرفيك_كوليكتيون_سيرفيك_أساس_كرود_مسار": "pocketbase.services.collection_service.CollectionService.base_crud_path",
    "بوكيتباس_سيرفيسيس_كوليكتيون_سيرفيك_كوليكتيون_سيرفيك_ديكود": "pocketbase.services.collection_service.CollectionService.decode",
    "بوكيتباس_سيرفيسيس_كوليكتيون_سيرفيك_كوليكتيون_سيرفيك_يمبورت_كوليكتيونس": "pocketbase.services.collection_service.CollectionService.import_collections",
    "بوكيتباس_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك": "pocketbase.services.file_service.FileService",
    "بوكيتباس_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_جلب_توكين": "pocketbase.services.file_service.FileService.get_token",
    "بوكيتباس_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_جلب_ورل": "pocketbase.services.file_service.FileService.get_url",
    "بوكيتباس_سيرفيسيس_هيلث_سيرفيك_هيلث_تشيك_ريسبونس": "pocketbase.services.health_service.HealthCheckResponse",
    "بوكيتباس_سيرفيسيس_هيلث_سيرفيك_هيلث_سيرفيك": "pocketbase.services.health_service.HealthService",
    "بوكيتباس_سيرفيسيس_هيلث_سيرفيك_هيلث_سيرفيك_تشيك": "pocketbase.services.health_service.HealthService.check",
    "بوكيتباس_كلينت_كلينت": "pocketbase.client.Client",
    "بوكيتباس_كلينت_كلينت_إنشاء_باتش": "pocketbase.client.Client.create_batch",
    "بوكيتباس_كلينت_كلينت_بويلد_ورل": "pocketbase.client.Client.build_url",
    "بوكيتباس_كلينت_كلينت_جلب_ملف_توكين": "pocketbase.client.Client.get_file_token",
    "بوكيتباس_كلينت_كلينت_جلب_ملف_ورل": "pocketbase.client.Client.get_file_url",
    "بوكيتباس_كلينت_كلينت_سيند": "pocketbase.client.Client.send",
    "بوكيتباس_كلينت_كلينت_سيند_راو": "pocketbase.client.Client.send_raw",
    "بوكيتباس_كلينت_كلينت_صفّي": "pocketbase.client.Client.filter",
    "بوكيتباس_كلينت_كلينت_كوليكتيون": "pocketbase.client.Client.collection",
    "بوكيتباس_موديلس_أساس_موديل_أساس_موديل": "pocketbase.models.base_model.BaseModel",
    "بوكيتباس_موديلس_أساس_موديل_أساس_موديل_حمّل": "pocketbase.models.base_model.BaseModel.load",
    "بوكيتباس_موديلس_أساس_موديل_موديل": "pocketbase.models.base_model.Model",
    "بوكيتباس_موديلس_أساس_موديل_موديل_حمّل": "pocketbase.models.base_model.Model.load",
    "بوكيتباس_موديلس_باكوبس_باكوب": "pocketbase.models.backups.Backup",
    "بوكيتباس_موديلس_باكوبس_باكوب_حمّل": "pocketbase.models.backups.Backup.load",
    "بوكيتباس_موديلس_ريكورد_ريكورد": "pocketbase.models.record.Record",
    "بوكيتباس_موديلس_ريكورد_ريكورد_بارس_يكسبانديد": "pocketbase.models.record.Record.parse_expanded",
    "بوكيتباس_موديلس_ريكورد_ريكورد_حمّل": "pocketbase.models.record.Record.load",
    "بوكيتباس_موديلس_ريكورد_ريكورد_حمّل_يكسبانديد": "pocketbase.models.record.Record.load_expanded",
    "بوكيتباس_موديلس_قائمة_نتيجة_قائمة_نتيجة": "pocketbase.models.list_result.ListResult",
    "بوكيتباس_موديلس_كوليكتيون_فيلد_كوليكتيون_فيلد": "pocketbase.models.collection_field.CollectionField",
    "بوكيتباس_موديلس_كوليكتيون_كوليكتيون": "pocketbase.models.collection.Collection",
    "بوكيتباس_موديلس_كوليكتيون_كوليكتيون_حمّل": "pocketbase.models.collection.Collection.load",
    "بوكيتباس_موديلس_كوليكتيون_كوليكتيون_هل_أساس": "pocketbase.models.collection.Collection.is_base",
    "بوكيتباس_موديلس_كوليكتيون_كوليكتيون_هل_اوث": "pocketbase.models.collection.Collection.is_auth",
    "بوكيتباس_موديلس_كوليكتيون_كوليكتيون_هل_سينجل": "pocketbase.models.collection.Collection.is_single",
    "بوكيتباس_موديلس_لوجس_سجل_ريكويست": "pocketbase.models.logs.LogRequest",
    "بوكيتباس_موديلس_لوجس_سجل_ريكويست_حمّل": "pocketbase.models.logs.LogRequest.load",
    "بوكيتباس_موديلس_لوجس_سجل_موديل": "pocketbase.models.logs.LogModel",
    "بوكيتباس_موديلس_لوجس_سجل_موديل_حمّل": "pocketbase.models.logs.LogModel.load",
    "بوكيتباس_موديلس_ملف_وبلود_ملف_وبلود": "pocketbase.models.file_upload.FileUpload",
    "بوكيتباس_موديلس_ملف_وبلود_ملف_وبلود_جلب": "pocketbase.models.file_upload.FileUpload.get",
    "بوكيتباس_موديلس_يكستيرنال_اوث_يكستيرنال_اوث": "pocketbase.models.external_auth.ExternalAuth",
    "بوكيتباس_موديلس_يكستيرنال_اوث_يكستيرنال_اوث_حمّل": "pocketbase.models.external_auth.ExternalAuth.load",
    "بوكيتباس_وتيلس_إلى_تاريخ_ووقت": "pocketbase.utils.to_datetime",
    "بوكيتباس_وتيلس_جلب_توكين_بيلود": "pocketbase.utils.get_token_payload",
    "بوكيتباس_وتيلس_ديبريكاتيد": "pocketbase.utils.deprecated",
    "بوكيتباس_وتيلس_فاليدات_توكين": "pocketbase.utils.validate_token",
    "بوكيتباس_وتيلس_كاميل_إلى_سناك": "pocketbase.utils.camel_to_snake",
    "بوكيتباس_وتيلس_نورماليز_أساس_64": "pocketbase.utils.normalize_base64",
    "بوكيتباس_وتيلس_هل_توكين_منتهي": "pocketbase.utils.is_token_expired",
    "بوكيتباس_يرورس_كلينت_ريسبونس_خطأ": "pocketbase.errors.ClientResponseError",
}

POCKETBASE_CONSTS = {
    "بوكيتباس_سيرفيسيس_أساس_سيرفيك_TYPE_تشيكينج": "pocketbase.services.base_service.TYPE_CHECKING",
    "بوكيتباس_سيرفيسيس_ريكورد_سيرفيك_TYPE_تشيكينج": "pocketbase.services.record_service.TYPE_CHECKING",
    "بوكيتباس_سيرفيسيس_ريلتيم_سيرفيك_TYPE_تشيكينج": "pocketbase.services.realtime_service.TYPE_CHECKING",
    "بوكيتباس_سيرفيسيس_س_يفينت_لوب_FIELD_سيباراتور": "pocketbase.services.sse.EventLoop.FIELD_SEPARATOR",
    "بوكيتباس_كلينت_TYPE_تشيكينج": "pocketbase.client.TYPE_CHECKING",
}

IMPORT_MODULES = ['pocketbase', 'pocketbase.client', 'pocketbase.errors', 'pocketbase.models.backups', 'pocketbase.models.base_model', 'pocketbase.models.collection', 'pocketbase.models.collection_field', 'pocketbase.models.external_auth', 'pocketbase.models.file_upload', 'pocketbase.models.list_result', 'pocketbase.models.logs', 'pocketbase.models.record', 'pocketbase.services.backup_service', 'pocketbase.services.base_service', 'pocketbase.services.batch_service', 'pocketbase.services.collection_service', 'pocketbase.services.cron_service', 'pocketbase.services.crud_service', 'pocketbase.services.file_service', 'pocketbase.services.health_service', 'pocketbase.services.log_service', 'pocketbase.services.realtime_service', 'pocketbase.services.record_service', 'pocketbase.services.settings_service', 'pocketbase.services.sse', 'pocketbase.stores.base_auth_store', 'pocketbase.stores.local_auth_store', 'pocketbase.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pocketbase)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POCKETBASE_HELP = [
    "# pocketbase - مكتبة pocketbase للغة APL",
]

_POCKETBASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pocketbase_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POCKETBASE_CONSTS:
        return POCKETBASE_CONSTS[word]
    if word in POCKETBASE_FUNCS:
        return POCKETBASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POCKETBASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POCKETBASE_TOKEN.sub(_pocketbase_replace, text)
