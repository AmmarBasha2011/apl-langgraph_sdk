"""مولّد تلقائياً — مكتبة langgraph_sdk لـ APL.

مكتبة langgraph_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langgraph_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGGRAPH_SDK_FUNCS = {
    "لانجراف_سدك_اوث_أنواع_أساس_اوث_كونتيكست": "langgraph_sdk.auth.types.BaseAuthContext",
    "لانجراف_سدك_اوث_أنواع_أساس_وسير": "langgraph_sdk.auth.types.BaseUser",
    "لانجراف_سدك_اوث_أنواع_اسيستانتس_إنشاء": "langgraph_sdk.auth.types.AssistantsCreate",
    "لانجراف_سدك_اوث_أنواع_اسيستانتس_احذف": "langgraph_sdk.auth.types.AssistantsDelete",
    "لانجراف_سدك_اوث_أنواع_اسيستانتس_اقرأ": "langgraph_sdk.auth.types.AssistantsRead",
    "لانجراف_سدك_اوث_أنواع_اسيستانتس_حدّث": "langgraph_sdk.auth.types.AssistantsUpdate",
    "لانجراف_سدك_اوث_أنواع_اسيستانتس_سيرتش": "langgraph_sdk.auth.types.AssistantsSearch",
    "لانجراف_سدك_اوث_أنواع_اوث_كونتيكست": "langgraph_sdk.auth.types.AuthContext",
    "لانجراف_سدك_اوث_أنواع_ثريد_TTL": "langgraph_sdk.auth.types.ThreadTTL",
    "لانجراف_سدك_اوث_أنواع_ثريدس_إنشاء": "langgraph_sdk.auth.types.ThreadsCreate",
    "لانجراف_سدك_اوث_أنواع_ثريدس_احذف": "langgraph_sdk.auth.types.ThreadsDelete",
    "لانجراف_سدك_اوث_أنواع_ثريدس_اقرأ": "langgraph_sdk.auth.types.ThreadsRead",
    "لانجراف_سدك_اوث_أنواع_ثريدس_حدّث": "langgraph_sdk.auth.types.ThreadsUpdate",
    "لانجراف_سدك_اوث_أنواع_ثريدس_سيرتش": "langgraph_sdk.auth.types.ThreadsSearch",
    "لانجراف_سدك_اوث_أنواع_رونس_إنشاء": "langgraph_sdk.auth.types.RunsCreate",
    "لانجراف_سدك_اوث_أنواع_ستوديو_وسير": "langgraph_sdk.auth.types.StudioUser",
    "لانجراف_سدك_اوث_أنواع_ستور_احذف": "langgraph_sdk.auth.types.StoreDelete",
    "لانجراف_سدك_اوث_أنواع_ستور_بوت": "langgraph_sdk.auth.types.StorePut",
    "لانجراف_سدك_اوث_أنواع_ستور_جلب": "langgraph_sdk.auth.types.StoreGet",
    "لانجراف_سدك_اوث_أنواع_ستور_سيرتش": "langgraph_sdk.auth.types.StoreSearch",
    "لانجراف_سدك_اوث_أنواع_ستور_قائمة_ناميسباسيس": "langgraph_sdk.auth.types.StoreListNamespaces",
    "لانجراف_سدك_اوث_أنواع_عند": "langgraph_sdk.auth.types.on",
    "لانجراف_سدك_اوث_أنواع_كرونس_إنشاء": "langgraph_sdk.auth.types.CronsCreate",
    "لانجراف_سدك_اوث_أنواع_كرونس_احذف": "langgraph_sdk.auth.types.CronsDelete",
    "لانجراف_سدك_اوث_أنواع_كرونس_اقرأ": "langgraph_sdk.auth.types.CronsRead",
    "لانجراف_سدك_اوث_أنواع_كرونس_حدّث": "langgraph_sdk.auth.types.CronsUpdate",
    "لانجراف_سدك_اوث_أنواع_كرونس_سيرتش": "langgraph_sdk.auth.types.CronsSearch",
    "لانجراف_سدك_اوث_أنواع_مينيمال_وسير": "langgraph_sdk.auth.types.MinimalUser",
    "لانجراف_سدك_اوث_أنواع_مينيمال_وسير_قاموس": "langgraph_sdk.auth.types.MinimalUserDict",
    "لانجراف_سدك_اوث_اوث": "langgraph_sdk.auth.Auth",
    "لانجراف_سدك_اوث_اوث_اوثينتيكات": "langgraph_sdk.auth.Auth.authenticate",
    "لانجراف_سدك_اوث_هل_ستوديو_وسير": "langgraph_sdk.auth.is_studio_user",
    "لانجراف_سدك_اوث_يكسيبتيونس_HTTP_استثناء": "langgraph_sdk.auth.exceptions.HTTPException",
    "لانجراف_سدك_بريوريتي_أنواع_بريوريتي_سيتينجس": "langgraph_sdk.priority.types.PrioritySettings",
    "لانجراف_سدك_بريوريتي_أنواع_بريوريتي_كونتيكست": "langgraph_sdk.priority.types.PriorityContext",
    "لانجراف_سدك_بريوريتي_بريوريتي": "langgraph_sdk.priority.Priority",
    "لانجراف_سدك_بريوريتي_بريوريتي_اسيجن": "langgraph_sdk.priority.Priority.assign",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_اسينك_بروتوكول_ترانسبورت": "langgraph_sdk.stream.transport.base.AsyncProtocolTransport",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_اسينك_بروتوكول_ترانسبورت_أغلق": "langgraph_sdk.stream.transport.base.AsyncProtocolTransport.close",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_اسينك_بروتوكول_ترانسبورت_افتح_يفينت_تدفق": "langgraph_sdk.stream.transport.base.AsyncProtocolTransport.open_event_stream",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_اسينك_بروتوكول_ترانسبورت_سيند_كوماند": "langgraph_sdk.stream.transport.base.AsyncProtocolTransport.send_command",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_بويلد_ويبسوكيت_ورل": "langgraph_sdk.stream.transport.base.build_websocket_url",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_بويلد_يفينت_تدفق_بودي": "langgraph_sdk.stream.transport.base.build_event_stream_body",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_تزامن_بروتوكول_ترانسبورت": "langgraph_sdk.stream.transport.base.SyncProtocolTransport",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_تزامن_بروتوكول_ترانسبورت_أغلق": "langgraph_sdk.stream.transport.base.SyncProtocolTransport.close",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_تزامن_بروتوكول_ترانسبورت_افتح_يفينت_تدفق": "langgraph_sdk.stream.transport.base.SyncProtocolTransport.open_event_stream",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_تزامن_بروتوكول_ترانسبورت_سيند_كوماند": "langgraph_sdk.stream.transport.base.SyncProtocolTransport.send_command",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_تزامن_يفينت_تدفق_هاندل": "langgraph_sdk.stream.transport.base.SyncEventStreamHandle",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_ويبسوكيت_هيديرس": "langgraph_sdk.stream.transport.base.websocket_headers",
    "لانجراف_سدك_تدفق_ترانسبورت_أساس_يفينت_تدفق_هاندل": "langgraph_sdk.stream.transport.base.EventStreamHandle",
    "لانجراف_سدك_تدفق_ترانسبورت_تزامن_هتب_تزامن_بروتوكول_س_ترانسبورت": "langgraph_sdk.stream.transport.sync_http.SyncProtocolSseTransport",
    "لانجراف_سدك_تدفق_ترانسبورت_تزامن_هتب_تزامن_بروتوكول_س_ترانسبورت_أغلق": "langgraph_sdk.stream.transport.sync_http.SyncProtocolSseTransport.close",
    "لانجراف_سدك_تدفق_ترانسبورت_تزامن_هتب_تزامن_بروتوكول_س_ترانسبورت_افتح_يفينت_تدفق": "langgraph_sdk.stream.transport.sync_http.SyncProtocolSseTransport.open_event_stream",
    "لانجراف_سدك_تدفق_ترانسبورت_تزامن_هتب_تزامن_بروتوكول_س_ترانسبورت_سيند_كوماند": "langgraph_sdk.stream.transport.sync_http.SyncProtocolSseTransport.send_command",
    "لانجراف_سدك_تدفق_ترانسبورت_تزامن_وس_تزامن_بروتوكول_ويب_سوكيت_ترانسبورت": "langgraph_sdk.stream.transport.sync_ws.SyncProtocolWebSocketTransport",
    "لانجراف_سدك_تدفق_ترانسبورت_تزامن_وس_تزامن_بروتوكول_ويب_سوكيت_ترانسبورت_أغلق": "langgraph_sdk.stream.transport.sync_ws.SyncProtocolWebSocketTransport.close",
    "لانجراف_سدك_تدفق_ترانسبورت_تزامن_وس_تزامن_بروتوكول_ويب_سوكيت_ترانسبورت_افتح_يفينت_تدفق": "langgraph_sdk.stream.transport.sync_ws.SyncProtocolWebSocketTransport.open_event_stream",
    "لانجراف_سدك_تدفق_ترانسبورت_تزامن_وس_تزامن_بروتوكول_ويب_سوكيت_ترانسبورت_سيند_كوماند": "langgraph_sdk.stream.transport.sync_ws.SyncProtocolWebSocketTransport.send_command",
    "لانجراف_سدك_تدفق_ترانسبورت_هتب_بروتوكول_س_ترانسبورت": "langgraph_sdk.stream.transport.http.ProtocolSseTransport",
    "لانجراف_سدك_تدفق_ترانسبورت_هتب_بروتوكول_س_ترانسبورت_أغلق": "langgraph_sdk.stream.transport.http.ProtocolSseTransport.close",
    "لانجراف_سدك_تدفق_ترانسبورت_هتب_بروتوكول_س_ترانسبورت_افتح_يفينت_تدفق": "langgraph_sdk.stream.transport.http.ProtocolSseTransport.open_event_stream",
    "لانجراف_سدك_تدفق_ترانسبورت_هتب_بروتوكول_س_ترانسبورت_سيند_كوماند": "langgraph_sdk.stream.transport.http.ProtocolSseTransport.send_command",
    "لانجراف_سدك_تدفق_ترانسبورت_وس_بروتوكول_ويب_سوكيت_ترانسبورت": "langgraph_sdk.stream.transport.ws.ProtocolWebSocketTransport",
    "لانجراف_سدك_تدفق_ترانسبورت_وس_بروتوكول_ويب_سوكيت_ترانسبورت_أغلق": "langgraph_sdk.stream.transport.ws.ProtocolWebSocketTransport.close",
    "لانجراف_سدك_تدفق_ترانسبورت_وس_بروتوكول_ويب_سوكيت_ترانسبورت_افتح_يفينت_تدفق": "langgraph_sdk.stream.transport.ws.ProtocolWebSocketTransport.open_event_stream",
    "لانجراف_سدك_تدفق_ترانسبورت_وس_بروتوكول_ويب_سوكيت_ترانسبورت_سيند_كوماند": "langgraph_sdk.stream.transport.ws.ProtocolWebSocketTransport.send_command",
    "لانجراف_سدك_تدفق_تزامن_كونترولير_تزامن_تدفق_كونترولير": "langgraph_sdk.stream.sync_controller.SyncStreamController",
    "لانجراف_سدك_تدفق_تزامن_كونترولير_تزامن_تدفق_كونترولير_أغلق": "langgraph_sdk.stream.sync_controller.SyncStreamController.close",
    "لانجراف_سدك_تدفق_تزامن_كونترولير_تزامن_تدفق_كونترولير_ريجيستير_سوبسكريبتيون": "langgraph_sdk.stream.sync_controller.SyncStreamController.register_subscription",
    "لانجراف_سدك_تدفق_تزامن_كونترولير_تزامن_تدفق_كونترولير_ريكونسيل_تدفق": "langgraph_sdk.stream.sync_controller.SyncStreamController.reconcile_stream",
    "لانجراف_سدك_تدفق_تزامن_كونترولير_تزامن_تدفق_كونترولير_سيجنال_باوسيد": "langgraph_sdk.stream.sync_controller.SyncStreamController.signal_paused",
    "لانجراف_سدك_تدفق_تزامن_كونترولير_تزامن_تدفق_كونترولير_وبسيرف_ابليد_ثراوغ_تسلسل": "langgraph_sdk.stream.sync_controller.SyncStreamController.observe_applied_through_seq",
    "لانجراف_سدك_تدفق_تزامن_كونترولير_تزامن_تدفق_كونترولير_ونريجيستير_سوبسكريبتيون": "langgraph_sdk.stream.sync_controller.SyncStreamController.unregister_subscription",
    "لانجراف_سدك_تدفق_تزامن_كونترولير_تزامن_تدفق_كونترولير_ينسور_فاناوت_رونينج": "langgraph_sdk.stream.sync_controller.SyncStreamController.ensure_fanout_running",
    "لانجراف_سدك_تدفق_ديكوديرس_بيانات_ديكودير": "langgraph_sdk.stream.decoders.DataDecoder",
    "لانجراف_سدك_تدفق_ديكوديرس_بيانات_ديكودير_فيد": "langgraph_sdk.stream.decoders.DataDecoder.feed",
    "لانجراف_سدك_تدفق_ديكوديرس_تول_كالس_ديكودير": "langgraph_sdk.stream.decoders.ToolCallsDecoder",
    "لانجراف_سدك_تدفق_ديكوديرس_تول_كالس_ديكودير_فيد": "langgraph_sdk.stream.decoders.ToolCallsDecoder.feed",
    "لانجراف_سدك_تدفق_ديكوديرس_ديكودير": "langgraph_sdk.stream.decoders.Decoder",
    "لانجراف_سدك_تدفق_ديكوديرس_ديكودير_فيد": "langgraph_sdk.stream.decoders.Decoder.feed",
    "لانجراف_سدك_تدفق_ديكوديرس_سوبجرافس_ديكودير": "langgraph_sdk.stream.decoders.SubgraphsDecoder",
    "لانجراف_سدك_تدفق_ديكوديرس_سوبجرافس_ديكودير_فيد": "langgraph_sdk.stream.decoders.SubgraphsDecoder.feed",
    "لانجراف_سدك_تدفق_ديكوديرس_فاليدات_تشابك_تشانيلس": "langgraph_sdk.stream.decoders.validate_interleave_channels",
    "لانجراف_سدك_تدفق_ديكوديرس_ميساجيس_ديكودير": "langgraph_sdk.stream.decoders.MessagesDecoder",
    "لانجراف_سدك_تدفق_ديكوديرس_ميساجيس_ديكودير_فيد": "langgraph_sdk.stream.decoders.MessagesDecoder.feed",
    "لانجراف_سدك_تدفق_ديكوديرس_يكستينسيونس_ديكودير": "langgraph_sdk.stream.decoders.ExtensionsDecoder",
    "لانجراف_سدك_تدفق_ديكوديرس_يكستينسيونس_ديكودير_فيد": "langgraph_sdk.stream.decoders.ExtensionsDecoder.feed",
    "لانجراف_سدك_تدفق_سوبسكريبتيون_صفّي_كوفيرس": "langgraph_sdk.stream.subscription.filter_covers",
    "لانجراف_سدك_تدفق_سوبسكريبتيون_كومبوت_اتحاد_صفّي": "langgraph_sdk.stream.subscription.compute_union_filter",
    "لانجراف_سدك_تدفق_سوبسكريبتيون_مطابقات_سوبسكريبتيون": "langgraph_sdk.stream.subscription.matches_subscription",
    "لانجراف_سدك_تدفق_سوبسكريبتيون_ناميسباك_مطابقات": "langgraph_sdk.stream.subscription.namespace_matches",
    "لانجراف_سدك_تدفق_سوبسكريبتيون_نورماليز_سيجمينت": "langgraph_sdk.stream.subscription.normalize_segment",
    "لانجراف_سدك_تدفق_سوبسكريبتيون_هل_بريفيكس_طابق": "langgraph_sdk.stream.subscription.is_prefix_match",
    "لانجراف_سدك_تدفق_سوبسكريبتيون_ينفير_تشانيل": "langgraph_sdk.stream.subscription.infer_channel",
    "لانجراف_سدك_تدفق_كونترولير_تدفق_كونترولير": "langgraph_sdk.stream.controller.StreamController",
    "لانجراف_سدك_تدفق_كونترولير_تدفق_كونترولير_أغلق": "langgraph_sdk.stream.controller.StreamController.close",
    "لانجراف_سدك_تدفق_كونترولير_تدفق_كونترولير_ريجيستير_سوبسكريبتيون": "langgraph_sdk.stream.controller.StreamController.register_subscription",
    "لانجراف_سدك_تدفق_كونترولير_تدفق_كونترولير_ريكونسيل_تدفق": "langgraph_sdk.stream.controller.StreamController.reconcile_stream",
    "لانجراف_سدك_تدفق_كونترولير_تدفق_كونترولير_سوبسكريب": "langgraph_sdk.stream.controller.StreamController.subscribe",
    "لانجراف_سدك_تدفق_كونترولير_تدفق_كونترولير_وبسيرف_ابليد_ثراوغ_تسلسل": "langgraph_sdk.stream.controller.StreamController.observe_applied_through_seq",
    "لانجراف_سدك_تدفق_كونترولير_تدفق_كونترولير_ونريجيستير_سوبسكريبتيون": "langgraph_sdk.stream.controller.StreamController.unregister_subscription",
    "لانجراف_سدك_تدفق_كونترولير_تدفق_كونترولير_ينسور_فاناوت_رونينج": "langgraph_sdk.stream.controller.StreamController.ensure_fanout_running",
    "لانجراف_سدك_تدفق_مولتي_كورسور_بوفير_مولتي_كورسور_بوفير": "langgraph_sdk.stream.multi_cursor_buffer.MultiCursorBuffer",
    "لانجراف_سدك_تدفق_مولتي_كورسور_بوفير_مولتي_كورسور_بوفير_أغلق": "langgraph_sdk.stream.multi_cursor_buffer.MultiCursorBuffer.close",
    "لانجراف_سدك_تدفق_مولتي_كورسور_بوفير_مولتي_كورسور_بوفير_بوش": "langgraph_sdk.stream.multi_cursor_buffer.MultiCursorBuffer.push",
    "لانجراف_سدك_تدفق_يرورس_بروتوكول_خطأ": "langgraph_sdk.stream.errors.protocol_error",
    "لانجراف_سدك_تدفق_يرورس_تدفق_خطأ_فرام": "langgraph_sdk.stream.errors.stream_error_frame",
    "لانجراف_سدك_تدفق_يرورس_هل_نون_ريتريابل_تدفق_خطأ": "langgraph_sdk.stream.errors.is_non_retryable_stream_error",
    "لانجراف_سدك_ذاكرة_مؤقتة_SWR_نتيجة": "langgraph_sdk.cache.SWRResult",
    "لانجراف_سدك_ذاكرة_مؤقتة_SWR_نتيجة_موتات": "langgraph_sdk.cache.SWRResult.mutate",
    "لانجراف_سدك_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب": "langgraph_sdk.cache.cache_get",
    "لانجراف_سدك_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط": "langgraph_sdk.cache.cache_set",
    "لانجراف_سدك_ذاكرة_مؤقتة_سور": "langgraph_sdk.cache.swr",
    "لانجراف_سدك_س_SSE_ديكودير": "langgraph_sdk.sse.SSEDecoder",
    "لانجراف_سدك_س_SSE_ديكودير_ديكود": "langgraph_sdk.sse.SSEDecoder.decode",
    "لانجراف_سدك_س_بايتات_سطر_ديكودير": "langgraph_sdk.sse.BytesLineDecoder",
    "لانجراف_سدك_س_بايتات_سطر_ديكودير_ديكود": "langgraph_sdk.sse.BytesLineDecoder.decode",
    "لانجراف_سدك_س_بايتات_سطر_ديكودير_فلوش": "langgraph_sdk.sse.BytesLineDecoder.flush",
    "لانجراف_سدك_س_تكرار_أسطر_راو": "langgraph_sdk.sse.iter_lines_raw",
    "لانجراف_سدك_س_يتير_أسطر_راو": "langgraph_sdk.sse.aiter_lines_raw",
    "لانجراف_سدك_ستشيما_إعداد": "langgraph_sdk.schema.Config",
    "لانجراف_سدك_ستشيما_اسيستانت": "langgraph_sdk.schema.Assistant",
    "لانجراف_سدك_ستشيما_اسيستانت_أساس": "langgraph_sdk.schema.AssistantBase",
    "لانجراف_سدك_ستشيما_اسيستانت_فيرسيون": "langgraph_sdk.schema.AssistantVersion",
    "لانجراف_سدك_ستشيما_اسيستانتس_سيرتش_ريسبونس": "langgraph_sdk.schema.AssistantsSearchResponse",
    "لانجراف_سدك_ستشيما_تاسك_بيلود": "langgraph_sdk.schema.TaskPayload",
    "لانجراف_سدك_ستشيما_تاسك_نتيجة_بيلود": "langgraph_sdk.schema.TaskResultPayload",
    "لانجراف_سدك_ستشيما_تاسكس_تدفق_جزء": "langgraph_sdk.schema.TasksStreamPart",
    "لانجراف_سدك_ستشيما_تدفق_جزء": "langgraph_sdk.schema.StreamPart",
    "لانجراف_سدك_ستشيما_تشيكبوينت": "langgraph_sdk.schema.Checkpoint",
    "لانجراف_سدك_ستشيما_تشيكبوينت_بيلود": "langgraph_sdk.schema.CheckpointPayload",
    "لانجراف_سدك_ستشيما_تشيكبوينت_تاسك_بيلود": "langgraph_sdk.schema.CheckpointTaskPayload",
    "لانجراف_سدك_ستشيما_تشيكبوينتس_تدفق_جزء": "langgraph_sdk.schema.CheckpointsStreamPart",
    "لانجراف_سدك_ستشيما_ثريد": "langgraph_sdk.schema.Thread",
    "لانجراف_سدك_ستشيما_ثريد_تاسك": "langgraph_sdk.schema.ThreadTask",
    "لانجراف_سدك_ستشيما_ثريد_حالة": "langgraph_sdk.schema.ThreadState",
    "لانجراف_سدك_ستشيما_ثريد_حدّث_حالة_ريسبونس": "langgraph_sdk.schema.ThreadUpdateStateResponse",
    "لانجراف_سدك_ستشيما_جاب_بيلود": "langgraph_sdk.schema.GapPayload",
    "لانجراف_سدك_ستشيما_جاب_تدفق_جزء": "langgraph_sdk.schema.GapStreamPart",
    "لانجراف_سدك_ستشيما_جراف_ستشيما": "langgraph_sdk.schema.GraphSchema",
    "لانجراف_سدك_ستشيما_ديبوج_تدفق_جزء": "langgraph_sdk.schema.DebugStreamPart",
    "لانجراف_سدك_ستشيما_سيرتش_عناصر_ريسبونس": "langgraph_sdk.schema.SearchItemsResponse",
    "لانجراف_سدك_ستشيما_سيرتش_عنصر": "langgraph_sdk.schema.SearchItem",
    "لانجراف_سدك_ستشيما_سيند": "langgraph_sdk.schema.Send",
    "لانجراف_سدك_ستشيما_شغّل": "langgraph_sdk.schema.Run",
    "لانجراف_سدك_ستشيما_شغّل_إنشاء": "langgraph_sdk.schema.RunCreate",
    "لانجراف_سدك_ستشيما_شغّل_إنشاء_ميتاداتا": "langgraph_sdk.schema.RunCreateMetadata",
    "لانجراف_سدك_ستشيما_شغّل_ميتاداتا_بيلود": "langgraph_sdk.schema.RunMetadataPayload",
    "لانجراف_سدك_ستشيما_عنصر": "langgraph_sdk.schema.Item",
    "لانجراف_سدك_ستشيما_قائمة_ناميسباك_ريسبونس": "langgraph_sdk.schema.ListNamespaceResponse",
    "لانجراف_سدك_ستشيما_قيم_تدفق_جزء": "langgraph_sdk.schema.ValuesStreamPart",
    "لانجراف_سدك_ستشيما_كرون": "langgraph_sdk.schema.Cron",
    "لانجراف_سدك_ستشيما_كرون_حدّث": "langgraph_sdk.schema.CronUpdate",
    "لانجراف_سدك_ستشيما_كوستوم_تدفق_جزء": "langgraph_sdk.schema.CustomStreamPart",
    "لانجراف_سدك_ستشيما_كوماند": "langgraph_sdk.schema.Command",
    "لانجراف_سدك_ستشيما_لانج_سميث_تراسينج": "langgraph_sdk.schema.LangSmithTracing",
    "لانجراف_سدك_ستشيما_ميتاداتا_تدفق_جزء": "langgraph_sdk.schema.MetadataStreamPart",
    "لانجراف_سدك_ستشيما_ميساجيس_بارتيال_تدفق_جزء": "langgraph_sdk.schema.MessagesPartialStreamPart",
    "لانجراف_سدك_ستشيما_ميساجيس_صف_تدفق_جزء": "langgraph_sdk.schema.MessagesTupleStreamPart",
    "لانجراف_سدك_ستشيما_ميساجيس_كومبليت_تدفق_جزء": "langgraph_sdk.schema.MessagesCompleteStreamPart",
    "لانجراف_سدك_ستشيما_ميساجيس_ميتاداتا_تدفق_جزء": "langgraph_sdk.schema.MessagesMetadataStreamPart",
    "لانجراف_سدك_ستشيما_وبداتيس_تدفق_جزء": "langgraph_sdk.schema.UpdatesStreamPart",
    "لانجراف_سدك_ستشيما_ينتيروبت": "langgraph_sdk.schema.Interrupt",
    "لانجراف_سدك_يرورس_API_خطأ": "langgraph_sdk.errors.APIError",
    "لانجراف_سدك_يرورس_API_ريسبونس_فاليداتيون_خطأ": "langgraph_sdk.errors.APIResponseValidationError",
    "لانجراف_سدك_يرورس_API_ستاتوس_خطأ": "langgraph_sdk.errors.APIStatusError",
    "لانجراف_سدك_يرورس_API_كونيكتيون_خطأ": "langgraph_sdk.errors.APIConnectionError",
    "لانجراف_سدك_يرورس_API_مهلة_خطأ": "langgraph_sdk.errors.APITimeoutError",
    "لانجراف_سدك_يرورس_اوثينتيكاتيون_خطأ": "langgraph_sdk.errors.AuthenticationError",
    "لانجراف_سدك_يرورس_باد_ريكويست_خطأ": "langgraph_sdk.errors.BadRequestError",
    "لانجراف_سدك_يرورس_بيرميسيون_دينيد_خطأ": "langgraph_sdk.errors.PermissionDeniedError",
    "لانجراف_سدك_يرورس_كونفليكت_خطأ": "langgraph_sdk.errors.ConflictError",
    "لانجراف_سدك_يرورس_لانج_جراف_خطأ": "langgraph_sdk.errors.LangGraphError",
    "لانجراف_سدك_يرورس_معدل_حد_خطأ": "langgraph_sdk.errors.RateLimitError",
    "لانجراف_سدك_يرورس_نوت_فاوند_خطأ": "langgraph_sdk.errors.NotFoundError",
    "لانجراف_سدك_يرورس_ونبروسيسابل_ينتيتي_خطأ": "langgraph_sdk.errors.UnprocessableEntityError",
    "لانجراف_سدك_يرورس_ينتيرنال_سيرفير_خطأ": "langgraph_sdk.errors.InternalServerError",
    "لانجراف_سدك_ينكريبتيون_أنواع_ديكريبت_نتيجة": "langgraph_sdk.encryption.types.DecryptResult",
    "لانجراف_سدك_ينكريبتيون_أنواع_ينكريبتيون_كونتيكست": "langgraph_sdk.encryption.types.EncryptionContext",
    "لانجراف_سدك_ينكريبتيون_دوبليكات_هاندلير_خطأ": "langgraph_sdk.encryption.DuplicateHandlerError",
    "لانجراف_سدك_ينكريبتيون_لانج_جراف_بيتا_وارنينج": "langgraph_sdk.encryption.LangGraphBetaWarning",
    "لانجراف_سدك_ينكريبتيون_ينكريبتيون": "langgraph_sdk.encryption.Encryption",
    "لانجراف_سدك_ينكريبتيون_ينكريبتيون_جلب_جسون_ديكريبتور": "langgraph_sdk.encryption.Encryption.get_json_decryptor",
    "لانجراف_سدك_ينكريبتيون_ينكريبتيون_جلب_جسون_ينكريبتور": "langgraph_sdk.encryption.Encryption.get_json_encryptor",
    "لانجراف_سدك_ينكريبتيون_ينكريبتيون_كونتيكست": "langgraph_sdk.encryption.Encryption.context",
}

LANGGRAPH_SDK_CONSTS = {
    "لانجراف_سدك_رونتيم_TYPE_تشيكينج": "langgraph_sdk.runtime.TYPE_CHECKING",
}

IMPORT_MODULES = ['langgraph_sdk', 'langgraph_sdk.auth', 'langgraph_sdk.auth.exceptions', 'langgraph_sdk.auth.types', 'langgraph_sdk.cache', 'langgraph_sdk.encryption', 'langgraph_sdk.encryption.types', 'langgraph_sdk.errors', 'langgraph_sdk.priority', 'langgraph_sdk.priority.types', 'langgraph_sdk.runtime', 'langgraph_sdk.schema', 'langgraph_sdk.sse', 'langgraph_sdk.stream.controller', 'langgraph_sdk.stream.decoders', 'langgraph_sdk.stream.errors', 'langgraph_sdk.stream.multi_cursor_buffer', 'langgraph_sdk.stream.subscription', 'langgraph_sdk.stream.sync_controller', 'langgraph_sdk.stream.transport.base', 'langgraph_sdk.stream.transport.http', 'langgraph_sdk.stream.transport.sync_http', 'langgraph_sdk.stream.transport.sync_ws', 'langgraph_sdk.stream.transport.ws']
IMPORT_CHECK = r"(?<![\w.])(?:langgraph_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGGRAPH_SDK_HELP = [
    "# langgraph_sdk - مكتبة langgraph_sdk للغة APL",
]

_LANGGRAPH_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langgraph_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGGRAPH_SDK_CONSTS:
        return LANGGRAPH_SDK_CONSTS[word]
    if word in LANGGRAPH_SDK_FUNCS:
        return LANGGRAPH_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGGRAPH_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGGRAPH_SDK_TOKEN.sub(_langgraph_sdk_replace, text)
