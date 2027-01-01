"""자동 생성 파일 — 직접 고치지 마세요. scripts/generate_python.js 가 data/services.json 에서 만듭니다.

Generated file; do not edit. Built from data/services.json by scripts/generate_python.js.
"""

from typing import Any, Dict, Mapping, Optional, Union

from .results import ApickBinaryResult, ApickResult

# 호출 정의: 이름 → 경로·방식·출력 / call definitions: name -> endpoint, method, output
SERVICES: Dict[str, Dict[str, Any]] = {
    "business_details": {"endpoint": "/rest/biz_detail", "method": "POST", "json": False, "output": "json", "timeout": 50, "filename": None},
    "venture_business": {"endpoint": "/rest/venture_biz_info", "method": "POST", "json": False, "output": "json", "timeout": 50, "filename": None},
    "ecommerce_registration": {"endpoint": "/rest/ecommerce_registration", "method": "POST", "json": False, "output": "json", "timeout": 25, "filename": None},
    "track_parcel": {"endpoint": "/rest/parcel_tracking", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "track_parcel_auto": {"endpoint": "/rest/parcel_tracking_auto", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "validate_email": {"endpoint": "/rest/check_email_valid", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
    "validate_phone": {"endpoint": "/rest/check_phone_valid", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
    "holidays": {"endpoint": "/rest/holiday_info", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "search_address": {"endpoint": "/rest/search_juso", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
    "vehicle_model_info": {"endpoint": "/rest/vehicle_model_info", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
    "vehicle_catalog": {"endpoint": "/rest/vehicle_catalog", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
    "ocr": {"endpoint": "/rest/ocr", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "read_business_document": {"endpoint": "/rest/business_doc_ocr", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "face_similarity": {"endpoint": "/rest/face_similarity", "method": "POST", "json": False, "output": "json", "timeout": 65, "filename": None},
    "mask_resident_number": {"endpoint": "/rest/hide_rrn", "method": "POST", "json": False, "output": "binary", "timeout": 35, "filename": "masked.png"},
    "mask_residence_card": {"endpoint": "/rest/identity_document_residence_card", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "mask_passport": {"endpoint": "/rest/identity_document_passport", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "mask_id_card": {"endpoint": "/rest/identity_document_id_card", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "mask_driver_license": {"endpoint": "/rest/identity_document_driver_license", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "dns_lookup": {"endpoint": "/rest/nslookup", "method": "POST", "json": False, "output": "json", "timeout": 16, "filename": None},
    "geolocate": {"endpoint": "/rest/location", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "whois": {"endpoint": "/rest/whois", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "google_search": {"endpoint": "/rest/google_search", "method": "POST", "json": False, "output": "json", "timeout": 50, "filename": None},
    "google_image_search": {"endpoint": "/rest/google_image_search", "method": "POST", "json": False, "output": "json", "timeout": 50, "filename": None},
    "google_news_search": {"endpoint": "/rest/google_news_search", "method": "POST", "json": False, "output": "json", "timeout": 50, "filename": None},
    "google_shopping_search": {"endpoint": "/rest/google_shopping_search", "method": "POST", "json": False, "output": "json", "timeout": 50, "filename": None},
    "google_maps_search": {"endpoint": "/rest/google_maps_search", "method": "POST", "json": False, "output": "json", "timeout": 100, "filename": None},
    "google_rank_check": {"endpoint": "/rest/google_rank_check", "method": "POST", "json": False, "output": "json", "timeout": 50, "filename": None},
    "instagram_profile": {"endpoint": "/rest/instagram_profile", "method": "POST", "json": False, "output": "json", "timeout": 110, "filename": None},
    "instagram_post": {"endpoint": "/rest/instagram_post", "method": "POST", "json": False, "output": "json", "timeout": 110, "filename": None},
    "tiktok_profile": {"endpoint": "/rest/tiktok_profile", "method": "POST", "json": False, "output": "json", "timeout": 110, "filename": None},
    "amazon_product": {"endpoint": "/rest/amazon_product", "method": "POST", "json": False, "output": "json", "timeout": 110, "filename": None},
    "x_profile": {"endpoint": "/rest/x_profile", "method": "POST", "json": False, "output": "json", "timeout": 110, "filename": None},
    "x_post": {"endpoint": "/rest/x_post", "method": "POST", "json": False, "output": "json", "timeout": 110, "filename": None},
    "coupang_product": {"endpoint": "/rest/coupang_product", "method": "POST", "json": False, "output": "json", "timeout": 110, "filename": None},
    "naver_shopping_product": {"endpoint": "/rest/naver_shopping_product", "method": "POST", "json": False, "output": "json", "timeout": 110, "filename": None},
    "linkedin_profile": {"endpoint": "/rest/linkedin_profile", "method": "POST", "json": False, "output": "json", "timeout": 110, "filename": None},
    "linkedin_company": {"endpoint": "/rest/linkedin_company", "method": "POST", "json": False, "output": "json", "timeout": 110, "filename": None},
    "linkedin_job": {"endpoint": "/rest/linkedin_job", "method": "POST", "json": False, "output": "json", "timeout": 110, "filename": None},
    "court_auction": {"endpoint": "/rest/court_auction", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "court_auction_search": {"endpoint": "/rest/court_auction_search", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
    "court_auction_changes": {"endpoint": "/rest/court_auction_changes", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
    "court_auction_photos": {"endpoint": "/rest/court_auction_photos", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "court_auction_docs": {"endpoint": "/rest/court_auction_docs", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "court_auction_docs_status": {"endpoint": "/rest/court_auction_docs/status", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
    "court_auction_appraisal": {"endpoint": "/rest/court_auction_appraisal", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "court_auction_appraisal_status": {"endpoint": "/rest/court_auction_appraisal/status", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
    "court_auction_job": {"endpoint": "/rest/court_auction_jobs/{jobId}", "method": "GET", "json": False, "output": "json", "timeout": 20, "filename": None},
    "court_auction_job_file": {"endpoint": "/rest/court_auction_jobs/{jobId}/file", "method": "GET", "json": False, "output": "binary", "timeout": 120, "filename": "court_auction_file"},
    "bid_notice": {"endpoint": "/rest/bid_notice", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "bid_award": {"endpoint": "/rest/bid_award", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "dart_disclosure": {"endpoint": "/rest/dart_disclosure", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "dart_company": {"endpoint": "/rest/dart_company", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "dart_financials": {"endpoint": "/rest/dart_financials", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "rtms_trade": {"endpoint": "/rest/rtms_trade", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "rtms_rent": {"endpoint": "/rest/rtms_rent", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "registry_doc_verify": {"endpoint": "/rest/registry_doc_verify", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "registry_pdf_parse": {"endpoint": "/rest/registry_pdf_parse", "method": "POST", "json": False, "output": "json", "timeout": 65, "filename": None},
    "corp_finance": {"endpoint": "/rest/corp_finance", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "building_register": {"endpoint": "/rest/bldrgst", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "app_reviews": {"endpoint": "/rest/app_reviews", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "vehicle_emission": {"endpoint": "/rest/vehicle_emission", "method": "POST", "json": False, "output": "json", "timeout": 25, "filename": None},
    "exchange_rate": {"endpoint": "/rest/exchange_rate", "method": "POST", "json": False, "output": "json", "timeout": 25, "filename": None},
    "vehicle_recall": {"endpoint": "/rest/vehicle_recall", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "hipass_unpaid": {"endpoint": "/rest/hipass_unpaid", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "building_use_check": {"endpoint": "/rest/building_use_check", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "registry_owner_match": {"endpoint": "/rest/registry_owner_match", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "registry_secured_rights": {"endpoint": "/rest/registry_secured_rights", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "registry_restrictions": {"endpoint": "/rest/registry_restrictions", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "jeonse_registry_check": {"endpoint": "/rest/pkg_jeonse_registry_check", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "debarred_check": {"endpoint": "/rest/debarred_check", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "vehicle_flood_check": {"endpoint": "/rest/vehicle_flood_check", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "vehicle_recall_check": {"endpoint": "/rest/vehicle_recall_check", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "used_car_check": {"endpoint": "/rest/pkg_used_car_check", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "registry_trust_check": {"endpoint": "/rest/registry_trust_check", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "registry_shared_ownership": {"endpoint": "/rest/registry_shared_ownership", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "building_age_check": {"endpoint": "/rest/building_age_check", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "biz_active_check": {"endpoint": "/rest/biz_active_check", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "biz_ceo_match": {"endpoint": "/rest/biz_ceo_match", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "partner_onboarding_check": {"endpoint": "/rest/pkg_partner_onboarding", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "sale_registry_check": {"endpoint": "/rest/pkg_sale_registry_check", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "vehicle_tax_calc": {"endpoint": "/rest/vehicle_tax_calc", "method": "POST", "json": False, "output": "json", "timeout": 15, "filename": None},
    "geo_standardize": {"endpoint": "/rest/geo_standardize", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "geo_batch_geocode": {"endpoint": "/rest/geo_batch_geocode", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_reverse": {"endpoint": "/rest/geo_reverse", "method": "POST", "json": True, "output": "json", "timeout": 25, "filename": None},
    "geo_address_search": {"endpoint": "/rest/geo_address_search", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "geo_place_search": {"endpoint": "/rest/geo_place_search", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "geo_admin_code": {"endpoint": "/rest/geo_admin_code", "method": "POST", "json": True, "output": "json", "timeout": 25, "filename": None},
    "geo_compare_address": {"endpoint": "/rest/geo_compare_address", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_measure": {"endpoint": "/rest/geo_measure", "method": "POST", "json": True, "output": "json", "timeout": 25, "filename": None},
    "geo_geojson_analyze": {"endpoint": "/rest/geo_geojson_analyze", "method": "POST", "json": True, "output": "json", "timeout": 25, "filename": None},
    "geo_address_quality": {"endpoint": "/rest/geo_address_quality", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_address_autocomplete": {"endpoint": "/rest/geo_address_autocomplete", "method": "POST", "json": True, "output": "json", "timeout": 25, "filename": None},
    "geo_district_boundary": {"endpoint": "/rest/geo_district_boundary", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_neighborhood": {"endpoint": "/rest/geo_neighborhood", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "registry_realestate_search": {"endpoint": "/rest/registry_realestate_search", "method": "POST", "json": False, "output": "json", "timeout": 125, "filename": None},
    "registry_corporate_search": {"endpoint": "/rest/registry_corporate_search", "method": "POST", "json": False, "output": "json", "timeout": 125, "filename": None},
    "create_registry_realestate_job": {"endpoint": "/rest/registry_realestate_jobs", "method": "POST", "json": False, "output": "binary", "timeout": 200, "filename": "registry.pdf"},
    "create_registry_corporate_job": {"endpoint": "/rest/registry_corporate_jobs", "method": "POST", "json": False, "output": "binary", "timeout": 200, "filename": "registry.pdf"},
    "screenshot": {"endpoint": "/rest/url_screenshot", "method": "POST", "json": False, "output": "binary", "timeout": 75, "filename": "screenshot.jpeg"},
    "youtube_metadata": {"endpoint": "/rest/youtube_metadata", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "youtube_thumbnail": {"endpoint": "/rest/youtube_thumbnail", "method": "POST", "json": False, "output": "binary", "timeout": 60, "filename": "thumbnail.jpg"},
    "youtube_subtitle_list": {"endpoint": "/rest/youtube_subtitle_list", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "youtube_subtitle": {"endpoint": "/rest/youtube_subtitle", "method": "POST", "json": False, "output": "binary", "timeout": 60, "filename": "subtitle.vtt"},
    "youtube_search": {"endpoint": "/rest/youtube_search", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "youtube_channel": {"endpoint": "/rest/youtube_channel", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "youtube_playlist": {"endpoint": "/rest/youtube_playlist", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "youtube_hashtag": {"endpoint": "/rest/youtube_hashtag", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "youtube_comments": {"endpoint": "/rest/youtube_comments", "method": "POST", "json": False, "output": "json", "timeout": 120, "filename": None},
    "create_tts_job": {"endpoint": "/rest/tts/jobs", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "create_video_job": {"endpoint": "/rest/seedance/jobs", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "html_to_pdf": {"endpoint": "/rest/html_to_pdf", "method": "POST", "json": False, "output": "binary", "timeout": 25, "filename": "document.pdf"},
    "document_create": {"endpoint": "/rest/document_create", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "document_list": {"endpoint": "/rest/document_list", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "document_get": {"endpoint": "/rest/document_get", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "document_update": {"endpoint": "/rest/document_update", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "document_delete": {"endpoint": "/rest/document_delete", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "document_ai_write": {"endpoint": "/rest/document_ai_write", "method": "POST", "json": True, "output": "json", "timeout": 65, "filename": None},
    "document_quote": {"endpoint": "/rest/document_quote", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "document_download": {"endpoint": "/rest/document_download", "method": "POST", "json": True, "output": "binary", "timeout": 30, "filename": "document.docx"},
    "document_quota": {"endpoint": "/rest/document_quota", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_template": {"endpoint": "/rest/document_template", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_templates": {"endpoint": "/rest/document_templates", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_assist": {"endpoint": "/rest/document_assist", "method": "POST", "json": True, "output": "json", "timeout": 65, "filename": None},
    "document_review": {"endpoint": "/rest/document_review", "method": "POST", "json": True, "output": "json", "timeout": 65, "filename": None},
    "document_attachment_list": {"endpoint": "/rest/document_attachment_list", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_attachment_add": {"endpoint": "/rest/document_attachment_add", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_attachment_remove": {"endpoint": "/rest/document_attachment_remove", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_download_bundle": {"endpoint": "/rest/document_download_bundle", "method": "POST", "json": True, "output": "binary", "timeout": 60, "filename": "document.zip"},
    "document_download_pdf": {"endpoint": "/rest/document_download_pdf", "method": "POST", "json": True, "output": "binary", "timeout": 60, "filename": "document.pdf"},
    "document_workflow_quote": {"endpoint": "/rest/document_workflow_quote", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_workflow_start": {"endpoint": "/rest/document_workflow_start", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_workflow_get": {"endpoint": "/rest/document_workflow_get", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_workflow_answer": {"endpoint": "/rest/document_workflow_answer", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_workflow_apply": {"endpoint": "/rest/document_workflow_apply", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_workflow_cancel": {"endpoint": "/rest/document_workflow_cancel", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_verify": {"endpoint": "/rest/document_verify", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "document_finalize": {"endpoint": "/rest/document_finalize", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "form_document": {"endpoint": "/rest/form_document", "method": "POST", "json": True, "output": "binary", "timeout": 40, "filename": "document.pdf"},
    "form_bundle": {"endpoint": "/rest/form_document_batch", "method": "POST", "json": False, "output": "binary", "timeout": 120, "filename": "forms_bundle.zip"},
    "form_list": {"endpoint": "/rest/form_list", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
    "form_fields": {"endpoint": "/rest/form_fields", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
    "form_preview": {"endpoint": "/rest/form_preview", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
    "form_ai_fill": {"endpoint": "/rest/form_ai_fill", "method": "POST", "json": True, "output": "json", "timeout": 45, "filename": None},
    "json_to_excel": {"endpoint": "/rest/json_to_excel", "method": "POST", "json": False, "output": "binary", "timeout": 45, "filename": "data.xlsx"},
    "summarize": {"endpoint": "/rest/llm/text_summary", "method": "POST", "json": False, "output": "json", "timeout": 75, "filename": None},
    "polish": {"endpoint": "/rest/llm/text_polish", "method": "POST", "json": False, "output": "json", "timeout": 105, "filename": None},
    "generate_images": {"endpoint": "/rest/image-generation/generate", "method": "POST", "json": False, "output": "json", "timeout": 190, "filename": None},
    "request_employment": {"endpoint": "/rest/req_employment", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_personal_income": {"endpoint": "/rest/req_personal_income", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_join_history": {"endpoint": "/rest/req_nps_join_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_deduction_cert": {"endpoint": "/rest/req_nps_deduction_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_career_history": {"endpoint": "/rest/req_nps_career_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_join_cert": {"endpoint": "/rest/req_nps_join_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_career_cert": {"endpoint": "/rest/req_nps_career_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_lump_sum_cert": {"endpoint": "/rest/req_nps_lump_sum_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_rehabilitation_cert": {"endpoint": "/rest/req_nps_rehabilitation_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_pension_tax_cert": {"endpoint": "/rest/req_nps_pension_tax_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_pension_payment_cert": {"endpoint": "/rest/req_nps_pension_payment_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_member_cert": {"endpoint": "/rest/req_nps_member_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_paid_cert": {"endpoint": "/rest/req_nps_paid_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_contribution_unpaid_cert": {"endpoint": "/rest/req_nps_contribution_unpaid_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_driving_license": {"endpoint": "/rest/req_driving_license", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_driving_license_valid": {"endpoint": "/rest/req_driving_license_valid", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_health_checkup": {"endpoint": "/rest/req_health_checkup", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_cash_receipt_deduction": {"endpoint": "/rest/req_cash_receipt_deduction", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_tax_return_history": {"endpoint": "/rest/req_tax_return_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_income_amount_cert": {"endpoint": "/rest/req_income_amount_cert", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_pension_credit_cert": {"endpoint": "/rest/req_pension_credit_cert", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_fact_cert": {"endpoint": "/rest/req_fact_cert", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_tax_clearance_cert": {"endpoint": "/rest/req_tax_clearance_cert", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_income_cert_bundle": {"endpoint": "/rest/req_income_cert_bundle", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_business_cert_bundle": {"endpoint": "/rest/req_business_cert_bundle", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_business_registration_cert": {"endpoint": "/rest/req_business_registration_cert", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_vat_tax_base_cert": {"endpoint": "/rest/req_vat_tax_base_cert", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_financial_statement_cert": {"endpoint": "/rest/req_financial_statement_cert", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_closure_cert": {"endpoint": "/rest/req_closure_cert", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_resident_registration": {"endpoint": "/rest/req_resident_registration", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_resident_registration_cho": {"endpoint": "/rest/req_resident_registration_cho", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_gov24_bundle": {"endpoint": "/rest/req_gov24_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_vehicle_register_doc": {"endpoint": "/rest/req_vehicle_register_doc", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_bundle": {"endpoint": "/rest/req_nps_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hometax_bundle": {"endpoint": "/rest/req_hometax_bundle", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_hometax_biz_bundle": {"endpoint": "/rest/req_hometax_biz_bundle", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_efine_license_info": {"endpoint": "/rest/req_efine_license_info", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_efine_penalty_points": {"endpoint": "/rest/req_efine_penalty_points", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_efine_license_suspension": {"endpoint": "/rest/req_efine_license_suspension", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_efine_license_incapacity": {"endpoint": "/rest/req_efine_license_incapacity", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_efine_international_license": {"endpoint": "/rest/req_efine_international_license", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_efine_muin_list": {"endpoint": "/rest/req_efine_muin_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_efine_fine_unpaid": {"endpoint": "/rest/req_efine_fine_unpaid", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_efine_fine_paid": {"endpoint": "/rest/req_efine_fine_paid", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_efine_penalty_unpaid": {"endpoint": "/rest/req_efine_penalty_unpaid", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_efine_penalty_paid": {"endpoint": "/rest/req_efine_penalty_paid", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_efine_violation_check": {"endpoint": "/rest/req_efine_violation_check", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_efine_accident_confirm": {"endpoint": "/rest/req_efine_accident_confirm", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_efine_bundle": {"endpoint": "/rest/req_efine_bundle", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_employment_insurance_burden": {"endpoint": "/rest/req_employment_insurance_burden", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_gwangju_water_bill": {"endpoint": "/rest/req_gwangju_water_bill", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_tech_cert_verify": {"endpoint": "/rest/req_tech_cert_verify", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_social_insurance_workplace": {"endpoint": "/rest/req_social_insurance_workplace", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nhis_premium_status": {"endpoint": "/rest/req_nhis_premium_status", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_accident_free7y": {"endpoint": "/rest/req_accident_free_7y", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_franchise_sales_total": {"endpoint": "/rest/req_franchise_sales_total", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_biz_purchase_total": {"endpoint": "/rest/req_biz_purchase_total", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_consumer_usage_total": {"endpoint": "/rest/req_consumer_usage_total", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_standard_pay_history": {"endpoint": "/rest/req_standard_pay_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_passport_status": {"endpoint": "/rest/req_passport_status", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_passport_history": {"endpoint": "/rest/req_passport_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "web_scrape": {"endpoint": "/rest/web_scrape", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "web_reader": {"endpoint": "/rest/web_reader", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "web_map": {"endpoint": "/rest/web_map", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "web_links": {"endpoint": "/rest/web_links", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "web_metadata": {"endpoint": "/rest/web_metadata", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "web_sitemap": {"endpoint": "/rest/web_sitemap", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "web_parse_pdf": {"endpoint": "/rest/web_parse_pdf", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "web_diff": {"endpoint": "/rest/web_diff", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "web_extract": {"endpoint": "/rest/web_extract", "method": "POST", "json": True, "output": "json", "timeout": 120, "filename": None},
    "web_site_search": {"endpoint": "/rest/web_site_search", "method": "POST", "json": True, "output": "json", "timeout": 120, "filename": None},
    "web_search": {"endpoint": "/rest/web_search", "method": "POST", "json": True, "output": "json", "timeout": 180, "filename": None},
    "web_crawl": {"endpoint": "/rest/web_crawl", "method": "POST", "json": True, "output": "json", "timeout": 180, "filename": None},
    "web_batch_scrape": {"endpoint": "/rest/web_batch_scrape", "method": "POST", "json": True, "output": "json", "timeout": 180, "filename": None},
    "price_watch": {"endpoint": "/rest/price_watch", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "subsidy_program": {"endpoint": "/rest/subsidy_program", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "company_news": {"endpoint": "/rest/company_news", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "realestate_news": {"endpoint": "/rest/realestate_news", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "get_web_job": {"endpoint": "/rest/web_jobs/status", "method": "GET", "json": False, "output": "json", "timeout": 30, "filename": None},
    "web_llmstxt": {"endpoint": "/rest/web_llmstxt", "method": "POST", "json": True, "output": "json", "timeout": 150, "filename": None},
    "web_research": {"endpoint": "/rest/web_research", "method": "POST", "json": True, "output": "json", "timeout": 200, "filename": None},
    "firecrawl_scrape": {"endpoint": "/rest/v1/scrape", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "firecrawl_map": {"endpoint": "/rest/v1/map", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "firecrawl_crawl": {"endpoint": "/rest/v1/crawl", "method": "POST", "json": True, "output": "json", "timeout": 180, "filename": None},
    "firecrawl_search": {"endpoint": "/rest/v1/search", "method": "POST", "json": True, "output": "json", "timeout": 120, "filename": None},
    "firecrawl_batch_scrape": {"endpoint": "/rest/v1/batch/scrape", "method": "POST", "json": True, "output": "json", "timeout": 180, "filename": None},
    "firecrawl_extract": {"endpoint": "/rest/v1/extract", "method": "POST", "json": True, "output": "json", "timeout": 180, "filename": None},
    "jina_search": {"endpoint": "/rest/jina/search", "method": "GET", "json": False, "output": "json", "timeout": 120, "filename": None},
    "firecrawl_llmstxt": {"endpoint": "/rest/v2/llmstxt", "method": "POST", "json": True, "output": "json", "timeout": 150, "filename": None},
    "firecrawl_deep_research": {"endpoint": "/rest/v2/deep-research", "method": "POST", "json": True, "output": "json", "timeout": 200, "filename": None},
    "jina_reader_post": {"endpoint": "/rest/r", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "jina_deep_search": {"endpoint": "/rest/deepsearch/v1/chat/completions", "method": "POST", "json": True, "output": "json", "timeout": 200, "filename": None},
    "public_price": {"endpoint": "/rest/public_price", "method": "POST", "json": True, "output": "json", "timeout": 63, "filename": None},
    "court_auction_address": {"endpoint": "/rest/court_auction_address", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "court_auction_estimate": {"endpoint": "/rest/court_auction_estimate", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "court_auction_stats": {"endpoint": "/rest/court_auction_stats", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "court_auction_market": {"endpoint": "/rest/court_auction_market", "method": "POST", "json": True, "output": "json", "timeout": 40, "filename": None},
    "court_auction_rights": {"endpoint": "/rest/court_auction_rights", "method": "POST", "json": True, "output": "json", "timeout": 63, "filename": None},
    "court_auction_report": {"endpoint": "/rest/court_auction_report", "method": "POST", "json": True, "output": "json", "timeout": 70, "filename": None},
    "court_auction_ai": {"endpoint": "/rest/court_auction_ai", "method": "POST", "json": True, "output": "json", "timeout": 78, "filename": None},
    "court_auction_bid_calc": {"endpoint": "/rest/court_auction_bid_calc", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "court_auction_batch": {"endpoint": "/rest/court_auction_batch", "method": "POST", "json": True, "output": "json", "timeout": 130, "filename": None},
    "court_auction_brief": {"endpoint": "/rest/court_auction_brief", "method": "POST", "json": True, "output": "json", "timeout": 70, "filename": None},
    "court_auction_recommend": {"endpoint": "/rest/court_auction_recommend", "method": "POST", "json": True, "output": "json", "timeout": 78, "filename": None},
    "court_auction_compare": {"endpoint": "/rest/court_auction_compare", "method": "POST", "json": True, "output": "json", "timeout": 100, "filename": None},
    "court_auction_investment": {"endpoint": "/rest/court_auction_investment", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "court_auction_market_report": {"endpoint": "/rest/court_auction_market_report", "method": "POST", "json": True, "output": "json", "timeout": 85, "filename": None},
    "geocode": {"endpoint": "/rest/geocode", "method": "POST", "json": True, "output": "json", "timeout": 55, "filename": None},
    "biz_search_pro": {"endpoint": "/rest/biz_search_pro", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_marketing": {"endpoint": "/rest/biz_search_marketing", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_mobile": {"endpoint": "/rest/biz_search_mobile", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_email": {"endpoint": "/rest/biz_search_email", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_seller": {"endpoint": "/rest/biz_search_seller", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_fresh": {"endpoint": "/rest/biz_search_fresh", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_closed": {"endpoint": "/rest/biz_search_closed", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_food": {"endpoint": "/rest/biz_search_food", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_cafe": {"endpoint": "/rest/biz_search_cafe", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_medical": {"endpoint": "/rest/biz_search_medical", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_beauty": {"endpoint": "/rest/biz_search_beauty", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_academy": {"endpoint": "/rest/biz_search_academy", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_factory": {"endpoint": "/rest/biz_search_factory", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_it": {"endpoint": "/rest/biz_search_it", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_construction": {"endpoint": "/rest/biz_search_construction", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_realty": {"endpoint": "/rest/biz_search_realty", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_region": {"endpoint": "/rest/biz_search_region", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_nearby": {"endpoint": "/rest/biz_search_nearby", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_scale": {"endpoint": "/rest/biz_search_scale", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_finance": {"endpoint": "/rest/biz_search_finance", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_venture": {"endpoint": "/rest/biz_search_venture", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_procurement": {"endpoint": "/rest/biz_search_procurement", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_search_stats": {"endpoint": "/rest/biz_search_stats", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_package_lead": {"endpoint": "/rest/biz_package_lead", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_package_company": {"endpoint": "/rest/biz_package_company", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_package_region": {"endpoint": "/rest/biz_package_region", "method": "POST", "json": True, "output": "json", "timeout": 33, "filename": None},
    "biz_bulk_match": {"endpoint": "/rest/biz_bulk_match", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_address_history": {"endpoint": "/rest/biz_address_history", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_workforce": {"endpoint": "/rest/biz_workforce", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_bid_profile": {"endpoint": "/rest/biz_bid_profile", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_change_feed": {"endpoint": "/rest/biz_change_feed", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_data_file": {"endpoint": "/rest/biz_data_file", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "vehicle_vin": {"endpoint": "/rest/vehicle_vin", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "vehicle_maintenance_kit": {"endpoint": "/rest/vehicle_maintenance_kit", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "ip_intel": {"endpoint": "/rest/ip_intel", "method": "POST", "json": True, "output": "json", "timeout": 40, "filename": None},
    "request_family_cert_basic": {"endpoint": "/rest/req_family_cert_basic", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_family_cert_family": {"endpoint": "/rest/req_family_cert_family", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_family_cert_marriage": {"endpoint": "/rest/req_family_cert_marriage", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_family_cert_basic_detail": {"endpoint": "/rest/req_family_cert_basic_detail", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_family_cert_family_detail": {"endpoint": "/rest/req_family_cert_family_detail", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_family_cert_marriage_detail": {"endpoint": "/rest/req_family_cert_marriage_detail", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_family_cert_adoption": {"endpoint": "/rest/req_family_cert_adoption", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_family_cert_adoption_detail": {"endpoint": "/rest/req_family_cert_adoption_detail", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_family_cert_full_adoption": {"endpoint": "/rest/req_family_cert_full_adoption", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_family_cert_full_adoption_detail": {"endpoint": "/rest/req_family_cert_full_adoption_detail", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_nhis_payment_certificate": {"endpoint": "/rest/req_nhis_payment_certificate", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_withholding_submit_history": {"endpoint": "/rest/req_withholding_submit_history", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_wage_income_statement": {"endpoint": "/rest/req_wage_income_statement", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_vehicle_owner_verify": {"endpoint": "/rest/req_vehicle_owner_verify", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_immigration_fact_cert": {"endpoint": "/rest/req_immigration_fact_cert", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_nhis_bundle": {"endpoint": "/rest/req_nhis_bundle", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_family_cert_bundle": {"endpoint": "/rest/req_family_cert_bundle", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_nps_cert_bundle": {"endpoint": "/rest/req_nps_cert_bundle", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_nps_insolvency_bundle": {"endpoint": "/rest/req_nps_insolvency_bundle", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_driver_hiring_check": {"endpoint": "/rest/req_pkg_driver_hiring_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_career_verification": {"endpoint": "/rest/req_pkg_career_verification", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_year_end_tax_check": {"endpoint": "/rest/req_pkg_year_end_tax_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_personal_rehabilitation_check": {"endpoint": "/rest/req_pkg_personal_rehabilitation_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_business_loan_check": {"endpoint": "/rest/req_pkg_business_loan_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_business_closure_check": {"endpoint": "/rest/req_pkg_business_closure_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_rental_eligibility_check": {"endpoint": "/rest/req_pkg_rental_eligibility_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_traffic_accident_check": {"endpoint": "/rest/req_pkg_traffic_accident_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_healthcare_check": {"endpoint": "/rest/req_pkg_healthcare_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_vat_filing_check": {"endpoint": "/rest/req_pkg_vat_filing_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_franchise_sales_check": {"endpoint": "/rest/req_pkg_franchise_sales_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_counterparty_docs_check": {"endpoint": "/rest/req_pkg_counterparty_docs_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "vehicle_total_check": {"endpoint": "/rest/pkg_vehicle_total_check", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "realestate_total_check": {"endpoint": "/rest/pkg_realestate_total_check", "method": "POST", "json": True, "output": "json", "timeout": 90, "filename": None},
    "threat_ip_check": {"endpoint": "/rest/threat_ip_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "threat_wallet_check": {"endpoint": "/rest/threat_wallet_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "threat_phone_check": {"endpoint": "/rest/threat_phone_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "threat_ip_list": {"endpoint": "/rest/threat_ip_list", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_threat": {"endpoint": "/rest/ip_threat", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_threat_bulk": {"endpoint": "/rest/ip_threat/bulk", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_threat_feed": {"endpoint": "/rest/ip_threat/feed", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "registry_ai_analysis": {"endpoint": "/rest/registry_ai_analysis", "method": "POST", "json": True, "output": "auto", "timeout": 145, "filename": "registry_ai_report.pdf"},
    "registry_realestate_ai": {"endpoint": "/rest/registry_realestate_ai", "method": "POST", "json": True, "output": "auto", "timeout": 240, "filename": "registry_ai_report.pdf"},
    "court_auction_rights_ai_request": {"endpoint": "/rest/court_auction_rights_ai/request", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "court_auction_rights_ai_result": {"endpoint": "/rest/court_auction_rights_ai/result", "method": "POST", "json": True, "output": "auto", "timeout": 120, "filename": "court_auction_rights_ai.pdf"},
    "court_auction_rights_ai": {"endpoint": "/rest/court_auction_rights_ai", "method": "POST", "json": True, "output": "auto", "timeout": 600, "filename": "court_auction_rights_ai.pdf"},
    "court_auction_total_ai_request": {"endpoint": "/rest/court_auction_total_ai/request", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "court_auction_total_ai_result": {"endpoint": "/rest/court_auction_total_ai/result", "method": "POST", "json": True, "output": "auto", "timeout": 120, "filename": "court_auction_total_ai.pdf"},
    "court_auction_total_ai": {"endpoint": "/rest/court_auction_total_ai", "method": "POST", "json": True, "output": "auto", "timeout": 600, "filename": "court_auction_total_ai.pdf"},
    "dart_financial_trend": {"endpoint": "/rest/dart_financial_trend", "method": "POST", "json": True, "output": "json", "timeout": 45, "filename": None},
    "dart_ownership": {"endpoint": "/rest/dart_ownership", "method": "POST", "json": True, "output": "json", "timeout": 45, "filename": None},
    "dart_company_report": {"endpoint": "/rest/dart_company_report", "method": "POST", "json": True, "output": "json", "timeout": 45, "filename": None},
    "registry_risk": {"endpoint": "/rest/registry_risk", "method": "POST", "json": True, "output": "json", "timeout": 30, "filename": None},
    "lease_safety_check": {"endpoint": "/rest/lease_safety_check", "method": "POST", "json": True, "output": "json", "timeout": 190, "filename": None},
    "counterparty_compliance_report": {"endpoint": "/rest/counterparty_compliance_report", "method": "POST", "json": True, "output": "json", "timeout": 190, "filename": None},
    "naver_rank": {"endpoint": "/rest/naver_rank", "method": "POST", "json": True, "output": "json", "timeout": 100, "filename": None},
    "job_postings": {"endpoint": "/rest/job_postings", "method": "POST", "json": True, "output": "json", "timeout": 100, "filename": None},
    "hiring_signal": {"endpoint": "/rest/hiring_signal", "method": "POST", "json": True, "output": "json", "timeout": 115, "filename": None},
    "used_car_price": {"endpoint": "/rest/used_car_price", "method": "POST", "json": True, "output": "json", "timeout": 115, "filename": None},
    "car_market_trend": {"endpoint": "/rest/car_market_trend", "method": "POST", "json": True, "output": "json", "timeout": 115, "filename": None},
    "apt_school": {"endpoint": "/rest/apt_school", "method": "POST", "json": True, "output": "json", "timeout": 100, "filename": None},
    "commercial_zone": {"endpoint": "/rest/commercial_zone", "method": "POST", "json": True, "output": "json", "timeout": 130, "filename": None},
    "auction_insight": {"endpoint": "/rest/auction_insight", "method": "POST", "json": True, "output": "json", "timeout": 130, "filename": None},
    "call_api": {"endpoint": "/rest/", "method": "POST", "json": True, "output": "auto", "timeout": 120, "filename": "apick_result"},
    "request_nhis_premium_arrears_check": {"endpoint": "/rest/req_nhis_premium_arrears_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_vehicle_status_check": {"endpoint": "/rest/req_vehicle_status_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_vehicle_commercial_check": {"endpoint": "/rest/req_vehicle_commercial_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_vehicle_vin_match": {"endpoint": "/rest/req_vehicle_vin_match", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_vehicle_inspection_due": {"endpoint": "/rest/req_vehicle_inspection_due", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_vehicle_lien_check": {"endpoint": "/rest/req_vehicle_lien_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_vehicle_tax_check": {"endpoint": "/rest/req_vehicle_tax_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_vehicle_insurance_check": {"endpoint": "/rest/req_vehicle_insurance_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_vehicle_tuning_check": {"endpoint": "/rest/req_vehicle_tuning_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_vehicle_total_loss_check": {"endpoint": "/rest/req_vehicle_total_loss_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_local_tax_arrears_check": {"endpoint": "/rest/req_local_tax_arrears_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_landlord_tax_arrears_check": {"endpoint": "/rest/req_landlord_tax_arrears_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_building_owner_match": {"endpoint": "/rest/req_building_owner_match", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "registry_case_status": {"endpoint": "/rest/registry_case_status", "method": "POST", "json": True, "output": "json", "timeout": 125, "filename": None},
    "sanctions_screening": {"endpoint": "/rest/sanctions_screening", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_intel_population": {"endpoint": "/rest/geo_intel_population", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_intel_household": {"endpoint": "/rest/geo_intel_household", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_intel_company": {"endpoint": "/rest/geo_intel_company", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_intel_boundary": {"endpoint": "/rest/geo_intel_boundary", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_intel_transcoord": {"endpoint": "/rest/geo_intel_transcoord", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_intel_reverse": {"endpoint": "/rest/geo_intel_reverse", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_intel_living_pop": {"endpoint": "/rest/geo_intel_living_pop", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_intel_living_pop_district": {"endpoint": "/rest/geo_intel_living_pop_district", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_intel_est_sales": {"endpoint": "/rest/geo_intel_est_sales", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_intel_subway_flow": {"endpoint": "/rest/geo_intel_subway_flow", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_density": {"endpoint": "/rest/biz_density", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_industry_mix": {"endpoint": "/rest/biz_industry_mix", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_open_close": {"endpoint": "/rest/biz_open_close", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_competitors": {"endpoint": "/rest/biz_competitors", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_vacancy_scan": {"endpoint": "/rest/biz_vacancy_scan", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_status_lookup": {"endpoint": "/rest/biz_status_lookup", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_survival_stats": {"endpoint": "/rest/biz_survival_stats", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_compare": {"endpoint": "/rest/biz_compare", "method": "POST", "json": True, "output": "json", "timeout": 40, "filename": None},
    "biz_heat_grid": {"endpoint": "/rest/biz_heat_grid", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_new_stores": {"endpoint": "/rest/biz_new_stores", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "auction_location_brief": {"endpoint": "/rest/auction_location_brief", "method": "POST", "json": True, "output": "json", "timeout": 45, "filename": None},
    "building_area_check": {"endpoint": "/rest/building_area_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "land_zoning_check": {"endpoint": "/rest/land_zoning_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "building_seismic_check": {"endpoint": "/rest/building_seismic_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "building_parking_elevator_check": {"endpoint": "/rest/building_parking_elevator_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "account_holder_match": {"endpoint": "/rest/account_holder_match", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "building_profile_autofill": {"endpoint": "/rest/building_profile_autofill", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_invoice_ready": {"endpoint": "/rest/biz_invoice_ready", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_registry_summary": {"endpoint": "/rest/biz_registry_summary", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_monthly_sales_estimate": {"endpoint": "/rest/biz_monthly_sales_estimate", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "web_page_diff_check": {"endpoint": "/rest/web_page_diff_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "jeonse_ratio_check": {"endpoint": "/rest/jeonse_ratio_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_density_check": {"endpoint": "/rest/biz_density_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "vin_decode_check": {"endpoint": "/rest/vin_decode_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "tire_size_match": {"endpoint": "/rest/tire_size_match", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "webhook_signature_verify": {"endpoint": "/rest/webhook_signature_verify", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "business_doc_valid": {"endpoint": "/rest/business_doc_valid", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "doc_struct_ready": {"endpoint": "/rest/doc_struct_ready", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "doc_schema_extract": {"endpoint": "/rest/doc_schema_extract", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "contract_clause_extract": {"endpoint": "/rest/contract_clause_extract", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "text_translate": {"endpoint": "/rest/text_translate", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "text_embedding": {"endpoint": "/rest/text_embedding", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "apt_price_trend": {"endpoint": "/rest/apt_price_trend", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "seoul_poptime_report": {"endpoint": "/rest/seoul_poptime_report", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "seoul_pop_compare": {"endpoint": "/rest/seoul_pop_compare", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "seoul_pop_trend": {"endpoint": "/rest/seoul_pop_trend", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_age_structure": {"endpoint": "/rest/geo_age_structure", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "geo_extinction_index": {"endpoint": "/rest/geo_extinction_index", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "seoul_subway_crowd_check": {"endpoint": "/rest/seoul_subway_crowd_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "seoul_pop_evening_check": {"endpoint": "/rest/seoul_pop_evening_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_open_close_check": {"endpoint": "/rest/biz_open_close_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_survival_check": {"endpoint": "/rest/biz_survival_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_vacancy_check": {"endpoint": "/rest/biz_vacancy_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_status_check": {"endpoint": "/rest/biz_status_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_area_compare": {"endpoint": "/rest/biz_area_compare", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_new_stores_check": {"endpoint": "/rest/biz_new_stores_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "toll_fare": {"endpoint": "/rest/toll_fare", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "charging_station": {"endpoint": "/rest/charging_station", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "corp_outline_lookup": {"endpoint": "/rest/corp_outline_lookup", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "biz_license_lookup": {"endpoint": "/rest/biz_license_lookup", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "bid_contract_lookup": {"endpoint": "/rest/bid_contract_lookup", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_geo_basic": {"endpoint": "/rest/ip_geo_basic", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_geo_detail": {"endpoint": "/rest/ip_geo_detail", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_asn": {"endpoint": "/rest/ip_asn", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_isp": {"endpoint": "/rest/ip_isp", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_domain": {"endpoint": "/rest/ip_domain", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_connection_type": {"endpoint": "/rest/ip_connection_type", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_network": {"endpoint": "/rest/ip_network", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_geo_confidence": {"endpoint": "/rest/ip_geo_confidence", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_eu_check": {"endpoint": "/rest/ip_eu_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_company": {"endpoint": "/rest/ip_company", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_vpn_check": {"endpoint": "/rest/ip_vpn_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_proxy_check": {"endpoint": "/rest/ip_proxy_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_hosting_check": {"endpoint": "/rest/ip_hosting_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_tor_check": {"endpoint": "/rest/ip_tor_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_anonymous": {"endpoint": "/rest/ip_anonymous", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_risk_score": {"endpoint": "/rest/ip_risk_score", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_region_policy": {"endpoint": "/rest/ip_region_policy", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_bot_likelihood": {"endpoint": "/rest/ip_bot_likelihood", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "ip_geo_batch": {"endpoint": "/rest/ip_geo_batch", "method": "POST", "json": True, "output": "json", "timeout": 65, "filename": None},
    "image_quote": {"endpoint": "/rest/image-generation/quote", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "doc_struct": {"endpoint": "/rest/doc_struct", "method": "POST", "json": True, "output": "json", "timeout": 185, "filename": None},
    "transfer1won": {"endpoint": "/rest/transfer_1won", "method": "POST", "json": False, "output": "json", "timeout": 65, "filename": None},
    "account_realname": {"endpoint": "/rest/account_realname", "method": "POST", "json": False, "output": "json", "timeout": 65, "filename": None},
    "bank_code": {"endpoint": "/rest/bank_code", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "seomin_loan_products": {"endpoint": "/rest/seomin_loan_products", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "fund_products": {"endpoint": "/rest/fund_products", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "disclosure_info": {"endpoint": "/rest/disclosure_info", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "stock_issuance": {"endpoint": "/rest/stock_issuance", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "governance_disclosure": {"endpoint": "/rest/governance_disclosure", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "market_other_disclosure": {"endpoint": "/rest/market_other_disclosure", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "retirement_pension_products": {"endpoint": "/rest/retirement_pension_products", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "variable_insurance_products": {"endpoint": "/rest/variable_insurance_products", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "market_statistics": {"endpoint": "/rest/market_statistics", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "derivative_statistics": {"endpoint": "/rest/derivative_statistics", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "trade_fx_rate": {"endpoint": "/rest/trade_fx_rate", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "rent_loan_rate": {"endpoint": "/rest/rent_loan_rate", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "rent_loan_rate_by_segment": {"endpoint": "/rest/rent_loan_rate_by_segment", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "u_loan_rate": {"endpoint": "/rest/u_loan_rate", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "mortgage_sales_by_region": {"endpoint": "/rest/mortgage_sales_by_region", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "corp_financial_statements": {"endpoint": "/rest/corp_financial_statements", "method": "POST", "json": True, "output": "json", "timeout": 60, "filename": None},
    "loan_interest_rate": {"endpoint": "/rest/loan_interest_rate", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "intl_interest_rate": {"endpoint": "/rest/intl_interest_rate", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "identi_card1": {"endpoint": "/rest/identi_card/1", "method": "POST", "json": False, "output": "json", "timeout": 55, "filename": None},
    "identi_card2": {"endpoint": "/rest/identi_card/2", "method": "POST", "json": False, "output": "json", "timeout": 55, "filename": None},
    "identi_card3": {"endpoint": "/rest/identi_card/3", "method": "POST", "json": False, "output": "json", "timeout": 55, "filename": None},
    "identi_card4": {"endpoint": "/rest/identi_card/4", "method": "POST", "json": False, "output": "json", "timeout": 55, "filename": None},
    "identi_card5": {"endpoint": "/rest/identi_card/5", "method": "POST", "json": False, "output": "json", "timeout": 55, "filename": None},
    "identi_card_image1": {"endpoint": "/rest/identi_card_image/1", "method": "POST", "json": False, "output": "json", "timeout": 65, "filename": None},
    "identi_card_image2": {"endpoint": "/rest/identi_card_image/2", "method": "POST", "json": False, "output": "json", "timeout": 65, "filename": None},
    "identi_card_image3": {"endpoint": "/rest/identi_card_image/3", "method": "POST", "json": False, "output": "json", "timeout": 65, "filename": None},
    "identi_card_image4": {"endpoint": "/rest/identi_card_image/4", "method": "POST", "json": False, "output": "json", "timeout": 65, "filename": None},
    "identi_card_image5": {"endpoint": "/rest/identi_card_image/5", "method": "POST", "json": False, "output": "json", "timeout": 65, "filename": None},
    "name_rrn_auth": {"endpoint": "/rest/name_rrn_auth", "method": "POST", "json": False, "output": "json", "timeout": 50, "filename": None},
    "payment_card_ocr": {"endpoint": "/rest/payment_card_ocr", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "ocr_identi1": {"endpoint": "/rest/ocr_identi1", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "ocr_identi2": {"endpoint": "/rest/ocr_identi2", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "ocr_identi3": {"endpoint": "/rest/ocr_identi3", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "ocr_identi4": {"endpoint": "/rest/ocr_identi4", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "ocr_identi5": {"endpoint": "/rest/ocr_identi5", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "land_rt_price": {"endpoint": "/rest/land_rt_price", "method": "POST", "json": False, "output": "json", "timeout": 80, "filename": None},
    "request_pccc": {"endpoint": "/rest/req_pccc", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "get_car_flooding": {"endpoint": "/rest/get_car_flooding", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "get_car_scrap": {"endpoint": "/rest/get_car_scrap", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "vehicle_parts": {"endpoint": "/rest/vehicle_parts", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "vehicle_part": {"endpoint": "/rest/vehicle_part", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "vehicle_part_fit": {"endpoint": "/rest/vehicle_part_fit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "email_risk_batch": {"endpoint": "/rest/email_risk_batch", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "check_spam_number": {"endpoint": "/rest/check_spam_number", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "info": {"endpoint": "/rest/info", "method": "POST", "json": False, "output": "json", "timeout": 55, "filename": None},
    "debarred_company": {"endpoint": "/rest/debarred_company", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "land_info": {"endpoint": "/rest/land_info", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "tax_cert_verify": {"endpoint": "/rest/tax_cert_verify", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "tax_invoice_third_party_check": {"endpoint": "/rest/tax_invoice_third_party_check", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "std_price_commercial": {"endpoint": "/rest/std_price_commercial", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "building_std_value": {"endpoint": "/rest/building_std_value", "method": "POST", "json": False, "output": "json", "timeout": 65, "filename": None},
    "house_market_value": {"endpoint": "/rest/house_market_value", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "property_trade_cases": {"endpoint": "/rest/property_trade_cases", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "geo_site_score": {"endpoint": "/rest/geo_site_score", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "geo_address_cleanup": {"endpoint": "/rest/geo_address_cleanup", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_building_register": {"endpoint": "/rest/req_building_register", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_cash_receipt_issue": {"endpoint": "/rest/req_cash_receipt_issue", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_cash_receipt_cancel": {"endpoint": "/rest/req_cash_receipt_cancel", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_cash_receipt_amend": {"endpoint": "/rest/req_cash_receipt_amend", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_cash_receipt_list": {"endpoint": "/rest/req_cash_receipt_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_income_by_payer": {"endpoint": "/rest/req_income_by_payer", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_income_data_check": {"endpoint": "/rest/req_income_data_check", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_tax_payment_history": {"endpoint": "/rest/req_tax_payment_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kb_account_list": {"endpoint": "/rest/req_kb_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kb_transaction_history": {"endpoint": "/rest/req_kb_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kb_biz_account_list": {"endpoint": "/rest/req_kb_biz_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kb_biz_transaction_history": {"endpoint": "/rest/req_kb_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_account_list": {"endpoint": "/rest/req_ibk_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_transaction_history": {"endpoint": "/rest/req_ibk_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_account_list": {"endpoint": "/rest/req_ibk_biz_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_transaction_history": {"endpoint": "/rest/req_ibk_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_account_list": {"endpoint": "/rest/req_hana_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_transaction_history": {"endpoint": "/rest/req_hana_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_biz_account_list": {"endpoint": "/rest/req_hana_biz_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_biz_transaction_history": {"endpoint": "/rest/req_hana_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_account_list": {"endpoint": "/rest/req_nh_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_transaction_history": {"endpoint": "/rest/req_nh_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kb_account_detail": {"endpoint": "/rest/req_kb_account_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kb_biz_account_detail": {"endpoint": "/rest/req_kb_biz_account_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_account_detail": {"endpoint": "/rest/req_ibk_account_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_account_detail": {"endpoint": "/rest/req_ibk_biz_account_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_account_detail": {"endpoint": "/rest/req_hana_account_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_biz_account_detail": {"endpoint": "/rest/req_hana_biz_account_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_account_detail": {"endpoint": "/rest/req_nh_account_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kb_transfer_limit": {"endpoint": "/rest/req_kb_transfer_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kb_biz_transfer_limit": {"endpoint": "/rest/req_kb_biz_transfer_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_transfer_limit": {"endpoint": "/rest/req_ibk_transfer_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_transfer_limit": {"endpoint": "/rest/req_ibk_biz_transfer_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_transfer_limit": {"endpoint": "/rest/req_hana_transfer_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_biz_transfer_limit": {"endpoint": "/rest/req_hana_biz_transfer_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_transfer_limit": {"endpoint": "/rest/req_nh_transfer_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kb_passbook_copy": {"endpoint": "/rest/req_kb_passbook_copy", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kb_biz_passbook_copy": {"endpoint": "/rest/req_kb_biz_passbook_copy", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_passbook_copy": {"endpoint": "/rest/req_ibk_passbook_copy", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_passbook_copy": {"endpoint": "/rest/req_ibk_biz_passbook_copy", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_passbook_copy": {"endpoint": "/rest/req_hana_passbook_copy", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_biz_passbook_copy": {"endpoint": "/rest/req_hana_biz_passbook_copy", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_passbook_copy": {"endpoint": "/rest/req_nh_passbook_copy", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kb_bank_bundle": {"endpoint": "/rest/req_kb_bank_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kb_biz_bank_bundle": {"endpoint": "/rest/req_kb_biz_bank_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_bank_bundle": {"endpoint": "/rest/req_ibk_bank_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_bank_bundle": {"endpoint": "/rest/req_ibk_biz_bank_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_bank_bundle": {"endpoint": "/rest/req_hana_bank_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_biz_bank_bundle": {"endpoint": "/rest/req_hana_biz_bank_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhan_biz_account_list": {"endpoint": "/rest/req_shinhan_biz_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhan_biz_transaction_history": {"endpoint": "/rest/req_shinhan_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhan_biz_account_detail": {"endpoint": "/rest/req_shinhan_biz_account_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhan_biz_passbook_copy": {"endpoint": "/rest/req_shinhan_biz_passbook_copy", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhan_biz_bank_bundle": {"endpoint": "/rest/req_shinhan_biz_bank_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_bank_bundle": {"endpoint": "/rest/req_nh_bank_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhan_biz_transfer_limit": {"endpoint": "/rest/req_shinhan_biz_transfer_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_woori_biz_transfer_limit": {"endpoint": "/rest/req_woori_biz_transfer_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_biz_transfer_limit": {"endpoint": "/rest/req_nh_biz_transfer_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_bccard_biz_card_limit": {"endpoint": "/rest/req_bccard_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhancard_biz_card_limit": {"endpoint": "/rest/req_shinhancard_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hanacard_biz_card_limit": {"endpoint": "/rest/req_hanacard_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_biz_card_limit": {"endpoint": "/rest/req_hana_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_woori_biz_card_limit": {"endpoint": "/rest/req_woori_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhan_biz_card_limit": {"endpoint": "/rest/req_shinhan_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_lottecard_biz_card_list": {"endpoint": "/rest/req_lottecard_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_lottecard_biz_transaction_history": {"endpoint": "/rest/req_lottecard_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_lottecard_biz_card_limit": {"endpoint": "/rest/req_lottecard_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_samsungcard_biz_card_list": {"endpoint": "/rest/req_samsungcard_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_samsungcard_biz_transaction_history": {"endpoint": "/rest/req_samsungcard_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_samsungcard_biz_card_limit": {"endpoint": "/rest/req_samsungcard_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_wooricard_biz_card_list": {"endpoint": "/rest/req_wooricard_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_wooricard_biz_transaction_history": {"endpoint": "/rest/req_wooricard_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_wooricard_biz_card_limit": {"endpoint": "/rest/req_wooricard_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nhcard_biz_card_list": {"endpoint": "/rest/req_nhcard_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nhcard_biz_transaction_history": {"endpoint": "/rest/req_nhcard_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nhcard_biz_card_limit": {"endpoint": "/rest/req_nhcard_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hyundaicard_biz_card_list": {"endpoint": "/rest/req_hyundaicard_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hyundaicard_biz_transaction_history": {"endpoint": "/rest/req_hyundaicard_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hyundaicard_biz_card_limit": {"endpoint": "/rest/req_hyundaicard_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_woori_biz_account_list": {"endpoint": "/rest/req_woori_biz_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_woori_biz_transaction_history": {"endpoint": "/rest/req_woori_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_woori_biz_account_detail": {"endpoint": "/rest/req_woori_biz_account_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_biz_account_list": {"endpoint": "/rest/req_nh_biz_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_biz_transaction_history": {"endpoint": "/rest/req_nh_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kbcard_biz_card_list": {"endpoint": "/rest/req_kbcard_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kbcard_biz_card_limit": {"endpoint": "/rest/req_kbcard_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kbcard_biz_card_detail": {"endpoint": "/rest/req_kbcard_biz_card_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kbcard_biz_transaction_history": {"endpoint": "/rest/req_kbcard_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kbcard_biz_transaction_detail": {"endpoint": "/rest/req_kbcard_biz_transaction_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kbcard_biz_statement": {"endpoint": "/rest/req_kbcard_biz_statement", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kbcard_biz_next_payment": {"endpoint": "/rest/req_kbcard_biz_next_payment", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kbcard_biz_overdue": {"endpoint": "/rest/req_kbcard_biz_overdue", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kbcard_biz_monthly_usage": {"endpoint": "/rest/req_kbcard_biz_monthly_usage", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_kbcard_biz_slip_history": {"endpoint": "/rest/req_kbcard_biz_slip_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hanacard_biz_statement": {"endpoint": "/rest/req_hanacard_biz_statement", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hanacard_biz_next_payment": {"endpoint": "/rest/req_hanacard_biz_next_payment", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hanacard_biz_overdue": {"endpoint": "/rest/req_hanacard_biz_overdue", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hanacard_biz_monthly_usage": {"endpoint": "/rest/req_hanacard_biz_monthly_usage", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hanacard_biz_slip_history": {"endpoint": "/rest/req_hanacard_biz_slip_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhancard_biz_statement": {"endpoint": "/rest/req_shinhancard_biz_statement", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhancard_biz_next_payment": {"endpoint": "/rest/req_shinhancard_biz_next_payment", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhancard_biz_overdue": {"endpoint": "/rest/req_shinhancard_biz_overdue", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhancard_biz_monthly_usage": {"endpoint": "/rest/req_shinhancard_biz_monthly_usage", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhancard_biz_slip_history": {"endpoint": "/rest/req_shinhancard_biz_slip_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_lottecard_biz_statement": {"endpoint": "/rest/req_lottecard_biz_statement", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_lottecard_biz_next_payment": {"endpoint": "/rest/req_lottecard_biz_next_payment", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_lottecard_biz_overdue": {"endpoint": "/rest/req_lottecard_biz_overdue", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_lottecard_biz_monthly_usage": {"endpoint": "/rest/req_lottecard_biz_monthly_usage", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_lottecard_biz_slip_history": {"endpoint": "/rest/req_lottecard_biz_slip_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_wooricard_biz_statement": {"endpoint": "/rest/req_wooricard_biz_statement", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_wooricard_biz_next_payment": {"endpoint": "/rest/req_wooricard_biz_next_payment", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_wooricard_biz_overdue": {"endpoint": "/rest/req_wooricard_biz_overdue", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_wooricard_biz_monthly_usage": {"endpoint": "/rest/req_wooricard_biz_monthly_usage", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_wooricard_biz_slip_history": {"endpoint": "/rest/req_wooricard_biz_slip_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nhcard_biz_statement": {"endpoint": "/rest/req_nhcard_biz_statement", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nhcard_biz_next_payment": {"endpoint": "/rest/req_nhcard_biz_next_payment", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nhcard_biz_overdue": {"endpoint": "/rest/req_nhcard_biz_overdue", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nhcard_biz_monthly_usage": {"endpoint": "/rest/req_nhcard_biz_monthly_usage", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nhcard_biz_slip_history": {"endpoint": "/rest/req_nhcard_biz_slip_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hanacard_biz_transaction_detail": {"endpoint": "/rest/req_hanacard_biz_transaction_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhancard_biz_transaction_detail": {"endpoint": "/rest/req_shinhancard_biz_transaction_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_lottecard_biz_transaction_detail": {"endpoint": "/rest/req_lottecard_biz_transaction_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_wooricard_biz_transaction_detail": {"endpoint": "/rest/req_wooricard_biz_transaction_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nhcard_biz_transaction_detail": {"endpoint": "/rest/req_nhcard_biz_transaction_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_bccard_biz_transaction_detail": {"endpoint": "/rest/req_bccard_biz_transaction_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_wetax_history": {"endpoint": "/rest/req_wetax_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_biz_account_detail": {"endpoint": "/rest/req_nh_biz_account_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_biz_passbook_copy": {"endpoint": "/rest/req_nh_biz_passbook_copy", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_woori_biz_passbook_copy": {"endpoint": "/rest/req_woori_biz_passbook_copy", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_biz_foreign_account_list": {"endpoint": "/rest/req_nh_biz_foreign_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_biz_loan_account_list": {"endpoint": "/rest/req_nh_biz_loan_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_woori_biz_foreign_account_list": {"endpoint": "/rest/req_woori_biz_foreign_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_woori_biz_loan_account_list": {"endpoint": "/rest/req_woori_biz_loan_account_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nh_biz_bank_bundle": {"endpoint": "/rest/req_nh_biz_bank_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_woori_biz_bank_bundle": {"endpoint": "/rest/req_woori_biz_bank_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_bccard_biz_card_list": {"endpoint": "/rest/req_bccard_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_bccard_biz_transaction_history": {"endpoint": "/rest/req_bccard_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhancard_biz_card_list": {"endpoint": "/rest/req_shinhancard_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhancard_biz_transaction_history": {"endpoint": "/rest/req_shinhancard_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_corporate_loan_check": {"endpoint": "/rest/req_pkg_corporate_loan_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_phone_sale_check": {"endpoint": "/rest/req_pkg_phone_sale_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_phone_recycle_check": {"endpoint": "/rest/req_pkg_phone_recycle_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_rental_customer_check": {"endpoint": "/rest/req_pkg_rental_customer_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_rental_install_check": {"endpoint": "/rest/req_pkg_rental_install_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_seller_onboarding_check": {"endpoint": "/rest/req_pkg_seller_onboarding_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "request_pkg_rental_biz_check": {"endpoint": "/rest/req_pkg_rental_biz_check", "method": "POST", "json": True, "output": "json", "timeout": 35, "filename": None},
    "scourt_case": {"endpoint": "/rest/scourt_case", "method": "POST", "json": False, "output": "json", "timeout": 65, "filename": None},
    "request_hana_biz_card_list": {"endpoint": "/rest/req_hana_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hana_biz_card_transaction_history": {"endpoint": "/rest/req_hana_biz_card_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hanacard_biz_card_list": {"endpoint": "/rest/req_hanacard_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hanacard_biz_transaction_history": {"endpoint": "/rest/req_hanacard_biz_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhan_biz_card_list": {"endpoint": "/rest/req_shinhan_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_shinhan_biz_card_transaction_history": {"endpoint": "/rest/req_shinhan_biz_card_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_woori_biz_card_list": {"endpoint": "/rest/req_woori_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_card_list": {"endpoint": "/rest/req_ibk_biz_card_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_card_limit": {"endpoint": "/rest/req_ibk_biz_card_limit", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_card_transaction_history": {"endpoint": "/rest/req_ibk_biz_card_transaction_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_card_transaction_detail": {"endpoint": "/rest/req_ibk_biz_card_transaction_detail", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_monthly_usage": {"endpoint": "/rest/req_ibk_biz_monthly_usage", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_next_payment": {"endpoint": "/rest/req_ibk_biz_next_payment", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_statement": {"endpoint": "/rest/req_ibk_biz_statement", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_overdue": {"endpoint": "/rest/req_ibk_biz_overdue", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_slip_history": {"endpoint": "/rest/req_ibk_biz_slip_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_ibk_biz_transit_history": {"endpoint": "/rest/req_ibk_biz_transit_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_local_tax_payment": {"endpoint": "/rest/req_local_tax_payment", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_police_penalty": {"endpoint": "/rest/req_police_penalty", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_mortgage_loan": {"endpoint": "/rest/req_mortgage_loan", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_housing_refund_balance": {"endpoint": "/rest/req_housing_refund_balance", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_housing_pension_balance": {"endpoint": "/rest/req_housing_pension_balance", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_housing_loan_stage": {"endpoint": "/rest/req_housing_loan_stage", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_mortgage_application": {"endpoint": "/rest/req_mortgage_application", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_parking_fine_target": {"endpoint": "/rest/req_parking_fine_target", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_confirm_verify": {"endpoint": "/rest/req_confirm_verify", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_power_bill": {"endpoint": "/rest/req_power_bill", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_military_service_cert": {"endpoint": "/rest/req_military_service_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_driver_career_cert": {"endpoint": "/rest/req_driver_career_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_local_tax_clearance_cert": {"endpoint": "/rest/req_local_tax_clearance_cert", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_building_register_cho": {"endpoint": "/rest/req_building_register_cho", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_land_register": {"endpoint": "/rest/req_land_register", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_cadastral_map": {"endpoint": "/rest/req_cadastral_map", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_forest_map": {"endpoint": "/rest/req_forest_map", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_tax_return_pdf": {"endpoint": "/rest/req_tax_return_pdf", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_business_sales": {"endpoint": "/rest/req_business_sales", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_business_purchase": {"endpoint": "/rest/req_business_purchase", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_etax_sales_list": {"endpoint": "/rest/req_etax_sales_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_etax_purchase_list": {"endpoint": "/rest/req_etax_purchase_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_etax_sales_summary": {"endpoint": "/rest/req_etax_sales_summary", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_etax_purchase_summary": {"endpoint": "/rest/req_etax_purchase_summary", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_etax_stats": {"endpoint": "/rest/req_etax_stats", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_etax_client_list": {"endpoint": "/rest/req_etax_client_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_etax_item_list": {"endpoint": "/rest/req_etax_item_list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_etax_issue": {"endpoint": "/rest/req_etax_issue", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_etax_amend": {"endpoint": "/rest/req_etax_amend", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_etax_status": {"endpoint": "/rest/req_etax_status", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_vehicle_history": {"endpoint": "/rest/req_vehicle_history", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_income_bundle": {"endpoint": "/rest/req_income_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_tax_bundle": {"endpoint": "/rest/req_tax_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_housing_bundle": {"endpoint": "/rest/req_housing_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_license_bundle": {"endpoint": "/rest/req_license_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "kras_report_jobs_create": {"endpoint": "/rest/kras_report_jobs", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "kras_report_jobs_status": {"endpoint": "/rest/kras_report_jobs/status", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "kras_report_jobs_pdf": {"endpoint": "/rest/kras_report_jobs/pdf", "method": "POST", "json": False, "output": "auto", "timeout": 35, "filename": "kras_report_jobs_pdf"},
    "iros_monitor_register": {"endpoint": "/rest/iros_monitor", "method": "POST", "json": False, "output": "json", "timeout": 65, "filename": None},
    "iros_monitor_status": {"endpoint": "/rest/iros_monitor/status", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "iros_monitor_changed": {"endpoint": "/rest/iros_monitor/changed", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "iros_monitor_list": {"endpoint": "/rest/iros_monitor/list", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "biz_search": {"endpoint": "/rest/biz_search", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "reverse_ip": {"endpoint": "/rest/reverse_ip", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "ip_history": {"endpoint": "/rest/ip_history", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "url_html": {"endpoint": "/rest/url_html", "method": "POST", "json": False, "output": "json", "timeout": 80, "filename": None},
    "url_similarity": {"endpoint": "/rest/url_similarity", "method": "POST", "json": False, "output": "json", "timeout": 80, "filename": None},
    "google_lens_search": {"endpoint": "/rest/google_lens_search", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "crawl_youtube": {"endpoint": "/rest/crawl_youtube", "method": "POST", "json": False, "output": "json", "timeout": 50, "filename": None},
    "url_to_markdown": {"endpoint": "/rest/url_to_markdown", "method": "POST", "json": False, "output": "json", "timeout": 90, "filename": None},
    "web_capture_extract": {"endpoint": "/rest/web_capture_extract", "method": "POST", "json": False, "output": "json", "timeout": 90, "filename": None},
    "stt": {"endpoint": "/rest/stt", "method": "POST", "json": False, "output": "json", "timeout": 605, "filename": None},
    "voice_change": {"endpoint": "/rest/voice_change", "method": "POST", "json": False, "output": "auto", "timeout": 35, "filename": "voice_change"},
    "face_blur": {"endpoint": "/rest/face_blur", "method": "POST", "json": False, "output": "auto", "timeout": 40, "filename": "face_blur"},
    "pdf_to_docx": {"endpoint": "/rest/pdf_to_docx", "method": "POST", "json": False, "output": "auto", "timeout": 65, "filename": "pdf_to_docx"},
    "pdf_to_image": {"endpoint": "/rest/pdf_to_image", "method": "POST", "json": False, "output": "auto", "timeout": 65, "filename": "pdf_to_image"},
    "pdf_merge": {"endpoint": "/rest/pdf_merge", "method": "POST", "json": False, "output": "auto", "timeout": 65, "filename": "pdf_merge"},
    "docx_to_pdf": {"endpoint": "/rest/docx_to_pdf", "method": "POST", "json": False, "output": "auto", "timeout": 125, "filename": "docx_to_pdf"},
    "file_convert": {"endpoint": "/rest/file_convert", "method": "POST", "json": False, "output": "auto", "timeout": 125, "filename": "file_convert"},
    "hwp_to_pdf": {"endpoint": "/rest/hwp_to_pdf", "method": "POST", "json": False, "output": "auto", "timeout": 125, "filename": "hwp_to_pdf"},
    "file_to_markdown": {"endpoint": "/rest/file_to_markdown", "method": "POST", "json": False, "output": "json", "timeout": 125, "filename": None},
    "file_convert_formats": {"endpoint": "/rest/file_convert/formats", "method": "GET", "json": False, "output": "json", "timeout": 35, "filename": None},
    "base64_to_image": {"endpoint": "/rest/base64_to_image", "method": "POST", "json": False, "output": "auto", "timeout": 35, "filename": "base64_to_image"},
    "set_watermark": {"endpoint": "/rest/set_watermark", "method": "POST", "json": False, "output": "auto", "timeout": 35, "filename": "set_watermark"},
    "get_watermark": {"endpoint": "/rest/get_watermark", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "draw_watermark_pdf": {"endpoint": "/rest/draw_watermark_pdf", "method": "POST", "json": False, "output": "auto", "timeout": 35, "filename": "draw_watermark_pdf"},
    "draw_watermark_image": {"endpoint": "/rest/draw_watermark_image", "method": "POST", "json": False, "output": "auto", "timeout": 35, "filename": "draw_watermark_image"},
    "remove_watermark_image": {"endpoint": "/rest/remove_watermark_image", "method": "POST", "json": False, "output": "auto", "timeout": 75, "filename": "remove_watermark_image"},
    "remove_watermark_pdf": {"endpoint": "/rest/remove_watermark_pdf", "method": "POST", "json": False, "output": "auto", "timeout": 135, "filename": "remove_watermark_pdf"},
    "remove_watermark_video": {"endpoint": "/rest/remove_watermark_video", "method": "POST", "json": False, "output": "auto", "timeout": 315, "filename": "remove_watermark_video"},
    "nsfw_detection": {"endpoint": "/rest/nsfw_detection", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "image_similarity": {"endpoint": "/rest/image_similarity", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "video_to_mp3": {"endpoint": "/rest/video_to_mp3", "method": "POST", "json": False, "output": "auto", "timeout": 65, "filename": "video_to_mp3"},
    "extract_video_thumbnail": {"endpoint": "/rest/extract_video_thumbnail", "method": "POST", "json": False, "output": "auto", "timeout": 65, "filename": "extract_video_thumbnail"},
    "word_cloud": {"endpoint": "/rest/word_cloud", "method": "POST", "json": False, "output": "auto", "timeout": 80, "filename": "word_cloud"},
    "face_detection": {"endpoint": "/rest/face_detection", "method": "POST", "json": False, "output": "json", "timeout": 40, "filename": None},
    "kyc_verify": {"endpoint": "/rest/kyc_verify", "method": "POST", "json": False, "output": "json", "timeout": 95, "filename": None},
    "llm_models": {"endpoint": "/rest/llm/models", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "llm_chat": {"endpoint": "/rest/llm/chat", "method": "POST", "json": False, "output": "json", "timeout": 620, "filename": None},
    "image_batch_status": {"endpoint": "/rest/image-generation/jobs/{job_id}", "method": "GET", "json": False, "output": "json", "timeout": 35, "filename": None},
    "image_batch_result": {"endpoint": "/rest/image-generation/jobs/{job_id}/images/{index}", "method": "GET", "json": False, "output": "auto", "timeout": 35, "filename": "image_batch_result"},
    "llm_sessions": {"endpoint": "/rest/llm/sessions/create", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "text_pronunciation": {"endpoint": "/rest/llm/text_pronunciation", "method": "POST", "json": False, "output": "json", "timeout": 140, "filename": None},
}


class ServiceMethods:
    """서비스별 메서드 모음 / One method per service. 각 메서드는 ``call`` 의 단축입니다."""

    def call(self, service: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Any:  # pragma: no cover - 하위 클래스가 구현
        raise NotImplementedError

    def business_details(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_detail"""
        return self.call("business_details", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def venture_business(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/venture_biz_info"""
        return self.call("venture_business", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ecommerce_registration(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ecommerce_registration"""
        return self.call("ecommerce_registration", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def track_parcel(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/parcel_tracking"""
        return self.call("track_parcel", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def track_parcel_auto(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/parcel_tracking_auto"""
        return self.call("track_parcel_auto", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def validate_email(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/check_email_valid"""
        return self.call("validate_email", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def validate_phone(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/check_phone_valid"""
        return self.call("validate_phone", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def holidays(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/holiday_info"""
        return self.call("holidays", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def search_address(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/search_juso"""
        return self.call("search_address", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_model_info(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vehicle_model_info"""
        return self.call("vehicle_model_info", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_catalog(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vehicle_catalog"""
        return self.call("vehicle_catalog", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ocr(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ocr"""
        return self.call("ocr", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def read_business_document(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/business_doc_ocr"""
        return self.call("read_business_document", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def face_similarity(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/face_similarity"""
        return self.call("face_similarity", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def mask_resident_number(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/hide_rrn"""
        return self.call("mask_resident_number", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def mask_residence_card(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identity_document_residence_card"""
        return self.call("mask_residence_card", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def mask_passport(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identity_document_passport"""
        return self.call("mask_passport", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def mask_id_card(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identity_document_id_card"""
        return self.call("mask_id_card", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def mask_driver_license(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identity_document_driver_license"""
        return self.call("mask_driver_license", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def dns_lookup(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/nslookup"""
        return self.call("dns_lookup", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geolocate(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/location"""
        return self.call("geolocate", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def whois(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/whois"""
        return self.call("whois", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def google_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/google_search"""
        return self.call("google_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def google_image_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/google_image_search"""
        return self.call("google_image_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def google_news_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/google_news_search"""
        return self.call("google_news_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def google_shopping_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/google_shopping_search"""
        return self.call("google_shopping_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def google_maps_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/google_maps_search"""
        return self.call("google_maps_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def google_rank_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/google_rank_check"""
        return self.call("google_rank_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def instagram_profile(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/instagram_profile"""
        return self.call("instagram_profile", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def instagram_post(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/instagram_post"""
        return self.call("instagram_post", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def tiktok_profile(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/tiktok_profile"""
        return self.call("tiktok_profile", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def amazon_product(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/amazon_product"""
        return self.call("amazon_product", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def x_profile(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/x_profile"""
        return self.call("x_profile", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def x_post(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/x_post"""
        return self.call("x_post", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def coupang_product(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/coupang_product"""
        return self.call("coupang_product", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def naver_shopping_product(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/naver_shopping_product"""
        return self.call("naver_shopping_product", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def linkedin_profile(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/linkedin_profile"""
        return self.call("linkedin_profile", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def linkedin_company(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/linkedin_company"""
        return self.call("linkedin_company", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def linkedin_job(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/linkedin_job"""
        return self.call("linkedin_job", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction"""
        return self.call("court_auction", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_search"""
        return self.call("court_auction_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_changes(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_changes"""
        return self.call("court_auction_changes", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_photos(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_photos"""
        return self.call("court_auction_photos", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_docs(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_docs"""
        return self.call("court_auction_docs", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_docs_status(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_docs/status"""
        return self.call("court_auction_docs_status", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_appraisal(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_appraisal"""
        return self.call("court_auction_appraisal", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_appraisal_status(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_appraisal/status"""
        return self.call("court_auction_appraisal_status", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_job(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """GET /rest/court_auction_jobs/{jobId}"""
        return self.call("court_auction_job", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_job_file(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """GET /rest/court_auction_jobs/{jobId}/file"""
        return self.call("court_auction_job_file", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def bid_notice(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/bid_notice"""
        return self.call("bid_notice", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def bid_award(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/bid_award"""
        return self.call("bid_award", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def dart_disclosure(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/dart_disclosure"""
        return self.call("dart_disclosure", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def dart_company(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/dart_company"""
        return self.call("dart_company", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def dart_financials(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/dart_financials"""
        return self.call("dart_financials", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def rtms_trade(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/rtms_trade"""
        return self.call("rtms_trade", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def rtms_rent(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/rtms_rent"""
        return self.call("rtms_rent", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_doc_verify(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/registry_doc_verify"""
        return self.call("registry_doc_verify", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_pdf_parse(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/registry_pdf_parse"""
        return self.call("registry_pdf_parse", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def corp_finance(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/corp_finance"""
        return self.call("corp_finance", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def building_register(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/bldrgst"""
        return self.call("building_register", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def app_reviews(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/app_reviews"""
        return self.call("app_reviews", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_emission(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vehicle_emission"""
        return self.call("vehicle_emission", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def exchange_rate(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/exchange_rate"""
        return self.call("exchange_rate", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_recall(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vehicle_recall"""
        return self.call("vehicle_recall", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def hipass_unpaid(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/hipass_unpaid"""
        return self.call("hipass_unpaid", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def building_use_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/building_use_check"""
        return self.call("building_use_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_owner_match(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/registry_owner_match"""
        return self.call("registry_owner_match", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_secured_rights(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/registry_secured_rights"""
        return self.call("registry_secured_rights", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_restrictions(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/registry_restrictions"""
        return self.call("registry_restrictions", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def jeonse_registry_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/pkg_jeonse_registry_check"""
        return self.call("jeonse_registry_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def debarred_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/debarred_check"""
        return self.call("debarred_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_flood_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vehicle_flood_check"""
        return self.call("vehicle_flood_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_recall_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vehicle_recall_check"""
        return self.call("vehicle_recall_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def used_car_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/pkg_used_car_check"""
        return self.call("used_car_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_trust_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/registry_trust_check"""
        return self.call("registry_trust_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_shared_ownership(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/registry_shared_ownership"""
        return self.call("registry_shared_ownership", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def building_age_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/building_age_check"""
        return self.call("building_age_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_active_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_active_check"""
        return self.call("biz_active_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_ceo_match(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_ceo_match"""
        return self.call("biz_ceo_match", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def partner_onboarding_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/pkg_partner_onboarding"""
        return self.call("partner_onboarding_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def sale_registry_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/pkg_sale_registry_check"""
        return self.call("sale_registry_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_tax_calc(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vehicle_tax_calc"""
        return self.call("vehicle_tax_calc", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_standardize(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_standardize"""
        return self.call("geo_standardize", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_batch_geocode(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_batch_geocode"""
        return self.call("geo_batch_geocode", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_reverse(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_reverse"""
        return self.call("geo_reverse", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_address_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_address_search"""
        return self.call("geo_address_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_place_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_place_search"""
        return self.call("geo_place_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_admin_code(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_admin_code"""
        return self.call("geo_admin_code", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_compare_address(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_compare_address"""
        return self.call("geo_compare_address", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_measure(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_measure"""
        return self.call("geo_measure", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_geojson_analyze(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_geojson_analyze"""
        return self.call("geo_geojson_analyze", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_address_quality(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_address_quality"""
        return self.call("geo_address_quality", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_address_autocomplete(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_address_autocomplete"""
        return self.call("geo_address_autocomplete", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_district_boundary(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_district_boundary"""
        return self.call("geo_district_boundary", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_neighborhood(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_neighborhood"""
        return self.call("geo_neighborhood", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_realestate_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/registry_realestate_search"""
        return self.call("registry_realestate_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_corporate_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/registry_corporate_search"""
        return self.call("registry_corporate_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def create_registry_realestate_job(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/registry_realestate_jobs"""
        return self.call("create_registry_realestate_job", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def create_registry_corporate_job(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/registry_corporate_jobs"""
        return self.call("create_registry_corporate_job", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def screenshot(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/url_screenshot"""
        return self.call("screenshot", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def youtube_metadata(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/youtube_metadata"""
        return self.call("youtube_metadata", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def youtube_thumbnail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/youtube_thumbnail"""
        return self.call("youtube_thumbnail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def youtube_subtitle_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/youtube_subtitle_list"""
        return self.call("youtube_subtitle_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def youtube_subtitle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/youtube_subtitle"""
        return self.call("youtube_subtitle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def youtube_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/youtube_search"""
        return self.call("youtube_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def youtube_channel(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/youtube_channel"""
        return self.call("youtube_channel", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def youtube_playlist(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/youtube_playlist"""
        return self.call("youtube_playlist", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def youtube_hashtag(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/youtube_hashtag"""
        return self.call("youtube_hashtag", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def youtube_comments(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/youtube_comments"""
        return self.call("youtube_comments", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def create_tts_job(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/tts/jobs"""
        return self.call("create_tts_job", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def create_video_job(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/seedance/jobs"""
        return self.call("create_video_job", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def html_to_pdf(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/html_to_pdf"""
        return self.call("html_to_pdf", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_create"""
        return self.call("document_create", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_list"""
        return self.call("document_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_get"""
        return self.call("document_get", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_update"""
        return self.call("document_update", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_delete(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_delete"""
        return self.call("document_delete", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_ai_write(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_ai_write"""
        return self.call("document_ai_write", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_quote(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_quote"""
        return self.call("document_quote", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_download(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/document_download"""
        return self.call("document_download", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_quota(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_quota"""
        return self.call("document_quota", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_template(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_template"""
        return self.call("document_template", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_templates(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_templates"""
        return self.call("document_templates", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_assist(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_assist"""
        return self.call("document_assist", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_review(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_review"""
        return self.call("document_review", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_attachment_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_attachment_list"""
        return self.call("document_attachment_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_attachment_add(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_attachment_add"""
        return self.call("document_attachment_add", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_attachment_remove(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_attachment_remove"""
        return self.call("document_attachment_remove", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_download_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/document_download_bundle"""
        return self.call("document_download_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_download_pdf(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/document_download_pdf"""
        return self.call("document_download_pdf", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_workflow_quote(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_workflow_quote"""
        return self.call("document_workflow_quote", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_workflow_start(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_workflow_start"""
        return self.call("document_workflow_start", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_workflow_get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_workflow_get"""
        return self.call("document_workflow_get", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_workflow_answer(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_workflow_answer"""
        return self.call("document_workflow_answer", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_workflow_apply(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_workflow_apply"""
        return self.call("document_workflow_apply", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_workflow_cancel(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_workflow_cancel"""
        return self.call("document_workflow_cancel", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_verify(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_verify"""
        return self.call("document_verify", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def document_finalize(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/document_finalize"""
        return self.call("document_finalize", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def form_document(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/form_document"""
        return self.call("form_document", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def form_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/form_document_batch"""
        return self.call("form_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def form_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/form_list"""
        return self.call("form_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def form_fields(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/form_fields"""
        return self.call("form_fields", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def form_preview(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/form_preview"""
        return self.call("form_preview", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def form_ai_fill(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/form_ai_fill"""
        return self.call("form_ai_fill", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def json_to_excel(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """POST /rest/json_to_excel"""
        return self.call("json_to_excel", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def summarize(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/llm/text_summary"""
        return self.call("summarize", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def polish(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/llm/text_polish"""
        return self.call("polish", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def generate_images(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/image-generation/generate"""
        return self.call("generate_images", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_employment(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_employment"""
        return self.call("request_employment", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_personal_income(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_personal_income"""
        return self.call("request_personal_income", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_join_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_join_history"""
        return self.call("request_nps_join_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_deduction_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_deduction_cert"""
        return self.call("request_nps_deduction_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_career_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_career_history"""
        return self.call("request_nps_career_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_join_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_join_cert"""
        return self.call("request_nps_join_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_career_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_career_cert"""
        return self.call("request_nps_career_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_lump_sum_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_lump_sum_cert"""
        return self.call("request_nps_lump_sum_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_rehabilitation_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_rehabilitation_cert"""
        return self.call("request_nps_rehabilitation_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_pension_tax_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_pension_tax_cert"""
        return self.call("request_nps_pension_tax_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_pension_payment_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_pension_payment_cert"""
        return self.call("request_nps_pension_payment_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_member_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_member_cert"""
        return self.call("request_nps_member_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_paid_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_paid_cert"""
        return self.call("request_nps_paid_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_contribution_unpaid_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_contribution_unpaid_cert"""
        return self.call("request_nps_contribution_unpaid_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_driving_license(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_driving_license"""
        return self.call("request_driving_license", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_driving_license_valid(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_driving_license_valid"""
        return self.call("request_driving_license_valid", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_health_checkup(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_health_checkup"""
        return self.call("request_health_checkup", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_cash_receipt_deduction(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_cash_receipt_deduction"""
        return self.call("request_cash_receipt_deduction", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_tax_return_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_tax_return_history"""
        return self.call("request_tax_return_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_income_amount_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_income_amount_cert"""
        return self.call("request_income_amount_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pension_credit_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pension_credit_cert"""
        return self.call("request_pension_credit_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_fact_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_fact_cert"""
        return self.call("request_fact_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_tax_clearance_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_tax_clearance_cert"""
        return self.call("request_tax_clearance_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_income_cert_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_income_cert_bundle"""
        return self.call("request_income_cert_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_business_cert_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_business_cert_bundle"""
        return self.call("request_business_cert_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_business_registration_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_business_registration_cert"""
        return self.call("request_business_registration_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vat_tax_base_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vat_tax_base_cert"""
        return self.call("request_vat_tax_base_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_financial_statement_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_financial_statement_cert"""
        return self.call("request_financial_statement_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_closure_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_closure_cert"""
        return self.call("request_closure_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_resident_registration(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_resident_registration"""
        return self.call("request_resident_registration", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_resident_registration_cho(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_resident_registration_cho"""
        return self.call("request_resident_registration_cho", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_gov24_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_gov24_bundle"""
        return self.call("request_gov24_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vehicle_register_doc(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_register_doc"""
        return self.call("request_vehicle_register_doc", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_bundle"""
        return self.call("request_nps_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hometax_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hometax_bundle"""
        return self.call("request_hometax_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hometax_biz_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hometax_biz_bundle"""
        return self.call("request_hometax_biz_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_license_info(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_license_info"""
        return self.call("request_efine_license_info", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_penalty_points(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_penalty_points"""
        return self.call("request_efine_penalty_points", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_license_suspension(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_license_suspension"""
        return self.call("request_efine_license_suspension", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_license_incapacity(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_license_incapacity"""
        return self.call("request_efine_license_incapacity", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_international_license(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_international_license"""
        return self.call("request_efine_international_license", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_muin_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_muin_list"""
        return self.call("request_efine_muin_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_fine_unpaid(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_fine_unpaid"""
        return self.call("request_efine_fine_unpaid", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_fine_paid(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_fine_paid"""
        return self.call("request_efine_fine_paid", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_penalty_unpaid(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_penalty_unpaid"""
        return self.call("request_efine_penalty_unpaid", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_penalty_paid(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_penalty_paid"""
        return self.call("request_efine_penalty_paid", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_violation_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_violation_check"""
        return self.call("request_efine_violation_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_accident_confirm(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_accident_confirm"""
        return self.call("request_efine_accident_confirm", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_efine_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_efine_bundle"""
        return self.call("request_efine_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_employment_insurance_burden(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_employment_insurance_burden"""
        return self.call("request_employment_insurance_burden", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_gwangju_water_bill(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_gwangju_water_bill"""
        return self.call("request_gwangju_water_bill", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_tech_cert_verify(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_tech_cert_verify"""
        return self.call("request_tech_cert_verify", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_social_insurance_workplace(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_social_insurance_workplace"""
        return self.call("request_social_insurance_workplace", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhis_premium_status(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhis_premium_status"""
        return self.call("request_nhis_premium_status", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_accident_free7y(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_accident_free_7y"""
        return self.call("request_accident_free7y", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_franchise_sales_total(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_franchise_sales_total"""
        return self.call("request_franchise_sales_total", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_biz_purchase_total(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_biz_purchase_total"""
        return self.call("request_biz_purchase_total", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_consumer_usage_total(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_consumer_usage_total"""
        return self.call("request_consumer_usage_total", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_standard_pay_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_standard_pay_history"""
        return self.call("request_standard_pay_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_passport_status(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_passport_status"""
        return self.call("request_passport_status", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_passport_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_passport_history"""
        return self.call("request_passport_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_scrape(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_scrape"""
        return self.call("web_scrape", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_reader(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_reader"""
        return self.call("web_reader", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_map(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_map"""
        return self.call("web_map", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_links(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_links"""
        return self.call("web_links", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_metadata(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_metadata"""
        return self.call("web_metadata", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_sitemap(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_sitemap"""
        return self.call("web_sitemap", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_parse_pdf(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_parse_pdf"""
        return self.call("web_parse_pdf", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_diff(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_diff"""
        return self.call("web_diff", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_extract(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_extract"""
        return self.call("web_extract", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_site_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_site_search"""
        return self.call("web_site_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_search"""
        return self.call("web_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_crawl(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_crawl"""
        return self.call("web_crawl", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_batch_scrape(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_batch_scrape"""
        return self.call("web_batch_scrape", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def price_watch(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/price_watch"""
        return self.call("price_watch", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def subsidy_program(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/subsidy_program"""
        return self.call("subsidy_program", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def company_news(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/company_news"""
        return self.call("company_news", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def realestate_news(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/realestate_news"""
        return self.call("realestate_news", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def get_web_job(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """GET /rest/web_jobs/status"""
        return self.call("get_web_job", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_llmstxt(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_llmstxt"""
        return self.call("web_llmstxt", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_research(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_research"""
        return self.call("web_research", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def firecrawl_scrape(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/v1/scrape"""
        return self.call("firecrawl_scrape", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def firecrawl_map(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/v1/map"""
        return self.call("firecrawl_map", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def firecrawl_crawl(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/v1/crawl"""
        return self.call("firecrawl_crawl", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def firecrawl_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/v1/search"""
        return self.call("firecrawl_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def firecrawl_batch_scrape(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/v1/batch/scrape"""
        return self.call("firecrawl_batch_scrape", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def firecrawl_extract(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/v1/extract"""
        return self.call("firecrawl_extract", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def jina_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """GET /rest/jina/search"""
        return self.call("jina_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def firecrawl_llmstxt(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/v2/llmstxt"""
        return self.call("firecrawl_llmstxt", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def firecrawl_deep_research(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/v2/deep-research"""
        return self.call("firecrawl_deep_research", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def jina_reader_post(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/r"""
        return self.call("jina_reader_post", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def jina_deep_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/deepsearch/v1/chat/completions"""
        return self.call("jina_deep_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def public_price(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/public_price"""
        return self.call("public_price", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_address(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_address"""
        return self.call("court_auction_address", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_estimate(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_estimate"""
        return self.call("court_auction_estimate", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_stats(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_stats"""
        return self.call("court_auction_stats", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_market(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_market"""
        return self.call("court_auction_market", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_rights(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_rights"""
        return self.call("court_auction_rights", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_report(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_report"""
        return self.call("court_auction_report", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_ai(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_ai"""
        return self.call("court_auction_ai", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_bid_calc(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_bid_calc"""
        return self.call("court_auction_bid_calc", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_batch(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_batch"""
        return self.call("court_auction_batch", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_brief(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_brief"""
        return self.call("court_auction_brief", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_recommend(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_recommend"""
        return self.call("court_auction_recommend", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_compare(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_compare"""
        return self.call("court_auction_compare", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_investment(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_investment"""
        return self.call("court_auction_investment", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_market_report(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_market_report"""
        return self.call("court_auction_market_report", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geocode(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geocode"""
        return self.call("geocode", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_pro(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_pro"""
        return self.call("biz_search_pro", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_marketing(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_marketing"""
        return self.call("biz_search_marketing", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_mobile(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_mobile"""
        return self.call("biz_search_mobile", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_email(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_email"""
        return self.call("biz_search_email", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_seller(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_seller"""
        return self.call("biz_search_seller", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_fresh(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_fresh"""
        return self.call("biz_search_fresh", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_closed(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_closed"""
        return self.call("biz_search_closed", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_food(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_food"""
        return self.call("biz_search_food", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_cafe(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_cafe"""
        return self.call("biz_search_cafe", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_medical(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_medical"""
        return self.call("biz_search_medical", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_beauty(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_beauty"""
        return self.call("biz_search_beauty", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_academy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_academy"""
        return self.call("biz_search_academy", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_factory(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_factory"""
        return self.call("biz_search_factory", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_it(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_it"""
        return self.call("biz_search_it", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_construction(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_construction"""
        return self.call("biz_search_construction", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_realty(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_realty"""
        return self.call("biz_search_realty", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_region(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_region"""
        return self.call("biz_search_region", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_nearby(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_nearby"""
        return self.call("biz_search_nearby", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_scale(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_scale"""
        return self.call("biz_search_scale", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_finance(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_finance"""
        return self.call("biz_search_finance", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_venture(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_venture"""
        return self.call("biz_search_venture", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_procurement(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_procurement"""
        return self.call("biz_search_procurement", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search_stats(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search_stats"""
        return self.call("biz_search_stats", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_package_lead(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_package_lead"""
        return self.call("biz_package_lead", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_package_company(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_package_company"""
        return self.call("biz_package_company", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_package_region(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_package_region"""
        return self.call("biz_package_region", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_bulk_match(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_bulk_match"""
        return self.call("biz_bulk_match", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_address_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_address_history"""
        return self.call("biz_address_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_workforce(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_workforce"""
        return self.call("biz_workforce", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_bid_profile(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_bid_profile"""
        return self.call("biz_bid_profile", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_change_feed(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_change_feed"""
        return self.call("biz_change_feed", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_data_file(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_data_file"""
        return self.call("biz_data_file", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_vin(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vehicle_vin"""
        return self.call("vehicle_vin", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_maintenance_kit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vehicle_maintenance_kit"""
        return self.call("vehicle_maintenance_kit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_intel(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_intel"""
        return self.call("ip_intel", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_family_cert_basic(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_family_cert_basic"""
        return self.call("request_family_cert_basic", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_family_cert_family(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_family_cert_family"""
        return self.call("request_family_cert_family", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_family_cert_marriage(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_family_cert_marriage"""
        return self.call("request_family_cert_marriage", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_family_cert_basic_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_family_cert_basic_detail"""
        return self.call("request_family_cert_basic_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_family_cert_family_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_family_cert_family_detail"""
        return self.call("request_family_cert_family_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_family_cert_marriage_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_family_cert_marriage_detail"""
        return self.call("request_family_cert_marriage_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_family_cert_adoption(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_family_cert_adoption"""
        return self.call("request_family_cert_adoption", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_family_cert_adoption_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_family_cert_adoption_detail"""
        return self.call("request_family_cert_adoption_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_family_cert_full_adoption(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_family_cert_full_adoption"""
        return self.call("request_family_cert_full_adoption", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_family_cert_full_adoption_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_family_cert_full_adoption_detail"""
        return self.call("request_family_cert_full_adoption_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhis_payment_certificate(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhis_payment_certificate"""
        return self.call("request_nhis_payment_certificate", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_withholding_submit_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_withholding_submit_history"""
        return self.call("request_withholding_submit_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_wage_income_statement(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_wage_income_statement"""
        return self.call("request_wage_income_statement", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vehicle_owner_verify(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_owner_verify"""
        return self.call("request_vehicle_owner_verify", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_immigration_fact_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_immigration_fact_cert"""
        return self.call("request_immigration_fact_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhis_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhis_bundle"""
        return self.call("request_nhis_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_family_cert_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_family_cert_bundle"""
        return self.call("request_family_cert_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_cert_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_cert_bundle"""
        return self.call("request_nps_cert_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_insolvency_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_insolvency_bundle"""
        return self.call("request_nps_insolvency_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_driver_hiring_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_driver_hiring_check"""
        return self.call("request_pkg_driver_hiring_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_career_verification(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_career_verification"""
        return self.call("request_pkg_career_verification", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_year_end_tax_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_year_end_tax_check"""
        return self.call("request_pkg_year_end_tax_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_personal_rehabilitation_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_personal_rehabilitation_check"""
        return self.call("request_pkg_personal_rehabilitation_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_business_loan_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_business_loan_check"""
        return self.call("request_pkg_business_loan_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_business_closure_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_business_closure_check"""
        return self.call("request_pkg_business_closure_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_rental_eligibility_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_rental_eligibility_check"""
        return self.call("request_pkg_rental_eligibility_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_traffic_accident_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_traffic_accident_check"""
        return self.call("request_pkg_traffic_accident_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_healthcare_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_healthcare_check"""
        return self.call("request_pkg_healthcare_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_vat_filing_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_vat_filing_check"""
        return self.call("request_pkg_vat_filing_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_franchise_sales_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_franchise_sales_check"""
        return self.call("request_pkg_franchise_sales_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_counterparty_docs_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_counterparty_docs_check"""
        return self.call("request_pkg_counterparty_docs_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_total_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/pkg_vehicle_total_check"""
        return self.call("vehicle_total_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def realestate_total_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/pkg_realestate_total_check"""
        return self.call("realestate_total_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def threat_ip_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/threat_ip_check"""
        return self.call("threat_ip_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def threat_wallet_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/threat_wallet_check"""
        return self.call("threat_wallet_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def threat_phone_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/threat_phone_check"""
        return self.call("threat_phone_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def threat_ip_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/threat_ip_list"""
        return self.call("threat_ip_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_threat(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_threat"""
        return self.call("ip_threat", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_threat_bulk(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_threat/bulk"""
        return self.call("ip_threat_bulk", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_threat_feed(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_threat/feed"""
        return self.call("ip_threat_feed", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_ai_analysis(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/registry_ai_analysis"""
        return self.call("registry_ai_analysis", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_realestate_ai(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/registry_realestate_ai"""
        return self.call("registry_realestate_ai", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_rights_ai_request(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_rights_ai/request"""
        return self.call("court_auction_rights_ai_request", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_rights_ai_result(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/court_auction_rights_ai/result"""
        return self.call("court_auction_rights_ai_result", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_rights_ai(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/court_auction_rights_ai"""
        return self.call("court_auction_rights_ai", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_total_ai_request(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_total_ai/request"""
        return self.call("court_auction_total_ai_request", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_total_ai_result(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/court_auction_total_ai/result"""
        return self.call("court_auction_total_ai_result", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_total_ai(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/court_auction_total_ai"""
        return self.call("court_auction_total_ai", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def dart_financial_trend(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/dart_financial_trend"""
        return self.call("dart_financial_trend", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def dart_ownership(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/dart_ownership"""
        return self.call("dart_ownership", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def dart_company_report(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/dart_company_report"""
        return self.call("dart_company_report", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_risk(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/registry_risk"""
        return self.call("registry_risk", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def lease_safety_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/lease_safety_check"""
        return self.call("lease_safety_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def counterparty_compliance_report(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/counterparty_compliance_report"""
        return self.call("counterparty_compliance_report", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def naver_rank(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/naver_rank"""
        return self.call("naver_rank", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def job_postings(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/job_postings"""
        return self.call("job_postings", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def hiring_signal(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/hiring_signal"""
        return self.call("hiring_signal", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def used_car_price(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/used_car_price"""
        return self.call("used_car_price", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def car_market_trend(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/car_market_trend"""
        return self.call("car_market_trend", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def apt_school(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/apt_school"""
        return self.call("apt_school", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def commercial_zone(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/commercial_zone"""
        return self.call("commercial_zone", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def auction_insight(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/auction_insight"""
        return self.call("auction_insight", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def call_api(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/"""
        return self.call("call_api", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhis_premium_arrears_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhis_premium_arrears_check"""
        return self.call("request_nhis_premium_arrears_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vehicle_status_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_status_check"""
        return self.call("request_vehicle_status_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vehicle_commercial_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_commercial_check"""
        return self.call("request_vehicle_commercial_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vehicle_vin_match(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_vin_match"""
        return self.call("request_vehicle_vin_match", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vehicle_inspection_due(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_inspection_due"""
        return self.call("request_vehicle_inspection_due", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vehicle_lien_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_lien_check"""
        return self.call("request_vehicle_lien_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vehicle_tax_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_tax_check"""
        return self.call("request_vehicle_tax_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vehicle_insurance_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_insurance_check"""
        return self.call("request_vehicle_insurance_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vehicle_tuning_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_tuning_check"""
        return self.call("request_vehicle_tuning_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vehicle_total_loss_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_total_loss_check"""
        return self.call("request_vehicle_total_loss_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_local_tax_arrears_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_local_tax_arrears_check"""
        return self.call("request_local_tax_arrears_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_landlord_tax_arrears_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_landlord_tax_arrears_check"""
        return self.call("request_landlord_tax_arrears_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_building_owner_match(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_building_owner_match"""
        return self.call("request_building_owner_match", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def registry_case_status(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/registry_case_status"""
        return self.call("registry_case_status", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def sanctions_screening(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/sanctions_screening"""
        return self.call("sanctions_screening", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_intel_population(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_intel_population"""
        return self.call("geo_intel_population", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_intel_household(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_intel_household"""
        return self.call("geo_intel_household", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_intel_company(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_intel_company"""
        return self.call("geo_intel_company", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_intel_boundary(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_intel_boundary"""
        return self.call("geo_intel_boundary", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_intel_transcoord(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_intel_transcoord"""
        return self.call("geo_intel_transcoord", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_intel_reverse(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_intel_reverse"""
        return self.call("geo_intel_reverse", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_intel_living_pop(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_intel_living_pop"""
        return self.call("geo_intel_living_pop", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_intel_living_pop_district(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_intel_living_pop_district"""
        return self.call("geo_intel_living_pop_district", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_intel_est_sales(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_intel_est_sales"""
        return self.call("geo_intel_est_sales", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_intel_subway_flow(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_intel_subway_flow"""
        return self.call("geo_intel_subway_flow", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_density(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_density"""
        return self.call("biz_density", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_industry_mix(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_industry_mix"""
        return self.call("biz_industry_mix", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_open_close(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_open_close"""
        return self.call("biz_open_close", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_competitors(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_competitors"""
        return self.call("biz_competitors", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_vacancy_scan(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_vacancy_scan"""
        return self.call("biz_vacancy_scan", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_status_lookup(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_status_lookup"""
        return self.call("biz_status_lookup", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_survival_stats(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_survival_stats"""
        return self.call("biz_survival_stats", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_compare(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_compare"""
        return self.call("biz_compare", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_heat_grid(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_heat_grid"""
        return self.call("biz_heat_grid", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_new_stores(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_new_stores"""
        return self.call("biz_new_stores", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def auction_location_brief(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/auction_location_brief"""
        return self.call("auction_location_brief", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def building_area_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/building_area_check"""
        return self.call("building_area_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def land_zoning_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/land_zoning_check"""
        return self.call("land_zoning_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def building_seismic_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/building_seismic_check"""
        return self.call("building_seismic_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def building_parking_elevator_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/building_parking_elevator_check"""
        return self.call("building_parking_elevator_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def account_holder_match(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/account_holder_match"""
        return self.call("account_holder_match", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def building_profile_autofill(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/building_profile_autofill"""
        return self.call("building_profile_autofill", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_invoice_ready(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_invoice_ready"""
        return self.call("biz_invoice_ready", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_registry_summary(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_registry_summary"""
        return self.call("biz_registry_summary", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_monthly_sales_estimate(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_monthly_sales_estimate"""
        return self.call("biz_monthly_sales_estimate", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_page_diff_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_page_diff_check"""
        return self.call("web_page_diff_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def jeonse_ratio_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/jeonse_ratio_check"""
        return self.call("jeonse_ratio_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_density_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_density_check"""
        return self.call("biz_density_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vin_decode_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vin_decode_check"""
        return self.call("vin_decode_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def tire_size_match(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/tire_size_match"""
        return self.call("tire_size_match", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def webhook_signature_verify(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/webhook_signature_verify"""
        return self.call("webhook_signature_verify", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def business_doc_valid(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/business_doc_valid"""
        return self.call("business_doc_valid", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def doc_struct_ready(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/doc_struct_ready"""
        return self.call("doc_struct_ready", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def doc_schema_extract(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/doc_schema_extract"""
        return self.call("doc_schema_extract", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def contract_clause_extract(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/contract_clause_extract"""
        return self.call("contract_clause_extract", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def text_translate(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/text_translate"""
        return self.call("text_translate", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def text_embedding(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/text_embedding"""
        return self.call("text_embedding", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def apt_price_trend(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/apt_price_trend"""
        return self.call("apt_price_trend", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def seoul_poptime_report(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/seoul_poptime_report"""
        return self.call("seoul_poptime_report", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def seoul_pop_compare(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/seoul_pop_compare"""
        return self.call("seoul_pop_compare", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def seoul_pop_trend(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/seoul_pop_trend"""
        return self.call("seoul_pop_trend", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_age_structure(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_age_structure"""
        return self.call("geo_age_structure", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_extinction_index(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_extinction_index"""
        return self.call("geo_extinction_index", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def seoul_subway_crowd_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/seoul_subway_crowd_check"""
        return self.call("seoul_subway_crowd_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def seoul_pop_evening_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/seoul_pop_evening_check"""
        return self.call("seoul_pop_evening_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_open_close_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_open_close_check"""
        return self.call("biz_open_close_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_survival_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_survival_check"""
        return self.call("biz_survival_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_vacancy_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_vacancy_check"""
        return self.call("biz_vacancy_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_status_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_status_check"""
        return self.call("biz_status_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_area_compare(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_area_compare"""
        return self.call("biz_area_compare", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_new_stores_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_new_stores_check"""
        return self.call("biz_new_stores_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def toll_fare(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/toll_fare"""
        return self.call("toll_fare", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def charging_station(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/charging_station"""
        return self.call("charging_station", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def corp_outline_lookup(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/corp_outline_lookup"""
        return self.call("corp_outline_lookup", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_license_lookup(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_license_lookup"""
        return self.call("biz_license_lookup", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def bid_contract_lookup(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/bid_contract_lookup"""
        return self.call("bid_contract_lookup", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_geo_basic(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_geo_basic"""
        return self.call("ip_geo_basic", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_geo_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_geo_detail"""
        return self.call("ip_geo_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_asn(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_asn"""
        return self.call("ip_asn", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_isp(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_isp"""
        return self.call("ip_isp", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_domain(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_domain"""
        return self.call("ip_domain", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_connection_type(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_connection_type"""
        return self.call("ip_connection_type", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_network(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_network"""
        return self.call("ip_network", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_geo_confidence(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_geo_confidence"""
        return self.call("ip_geo_confidence", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_eu_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_eu_check"""
        return self.call("ip_eu_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_company(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_company"""
        return self.call("ip_company", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_vpn_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_vpn_check"""
        return self.call("ip_vpn_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_proxy_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_proxy_check"""
        return self.call("ip_proxy_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_hosting_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_hosting_check"""
        return self.call("ip_hosting_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_tor_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_tor_check"""
        return self.call("ip_tor_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_anonymous(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_anonymous"""
        return self.call("ip_anonymous", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_risk_score(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_risk_score"""
        return self.call("ip_risk_score", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_region_policy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_region_policy"""
        return self.call("ip_region_policy", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_bot_likelihood(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_bot_likelihood"""
        return self.call("ip_bot_likelihood", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_geo_batch(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_geo_batch"""
        return self.call("ip_geo_batch", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def image_quote(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/image-generation/quote"""
        return self.call("image_quote", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def doc_struct(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/doc_struct"""
        return self.call("doc_struct", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def transfer1won(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/transfer_1won"""
        return self.call("transfer1won", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def account_realname(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/account_realname"""
        return self.call("account_realname", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def bank_code(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/bank_code"""
        return self.call("bank_code", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def seomin_loan_products(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/seomin_loan_products"""
        return self.call("seomin_loan_products", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def fund_products(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/fund_products"""
        return self.call("fund_products", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def disclosure_info(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/disclosure_info"""
        return self.call("disclosure_info", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def stock_issuance(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/stock_issuance"""
        return self.call("stock_issuance", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def governance_disclosure(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/governance_disclosure"""
        return self.call("governance_disclosure", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def market_other_disclosure(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/market_other_disclosure"""
        return self.call("market_other_disclosure", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def retirement_pension_products(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/retirement_pension_products"""
        return self.call("retirement_pension_products", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def variable_insurance_products(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/variable_insurance_products"""
        return self.call("variable_insurance_products", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def market_statistics(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/market_statistics"""
        return self.call("market_statistics", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def derivative_statistics(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/derivative_statistics"""
        return self.call("derivative_statistics", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def trade_fx_rate(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/trade_fx_rate"""
        return self.call("trade_fx_rate", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def rent_loan_rate(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/rent_loan_rate"""
        return self.call("rent_loan_rate", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def rent_loan_rate_by_segment(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/rent_loan_rate_by_segment"""
        return self.call("rent_loan_rate_by_segment", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def u_loan_rate(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/u_loan_rate"""
        return self.call("u_loan_rate", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def mortgage_sales_by_region(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/mortgage_sales_by_region"""
        return self.call("mortgage_sales_by_region", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def corp_financial_statements(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/corp_financial_statements"""
        return self.call("corp_financial_statements", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def loan_interest_rate(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/loan_interest_rate"""
        return self.call("loan_interest_rate", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def intl_interest_rate(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/intl_interest_rate"""
        return self.call("intl_interest_rate", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def identi_card1(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identi_card/1"""
        return self.call("identi_card1", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def identi_card2(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identi_card/2"""
        return self.call("identi_card2", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def identi_card3(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identi_card/3"""
        return self.call("identi_card3", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def identi_card4(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identi_card/4"""
        return self.call("identi_card4", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def identi_card5(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identi_card/5"""
        return self.call("identi_card5", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def identi_card_image1(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identi_card_image/1"""
        return self.call("identi_card_image1", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def identi_card_image2(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identi_card_image/2"""
        return self.call("identi_card_image2", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def identi_card_image3(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identi_card_image/3"""
        return self.call("identi_card_image3", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def identi_card_image4(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identi_card_image/4"""
        return self.call("identi_card_image4", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def identi_card_image5(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/identi_card_image/5"""
        return self.call("identi_card_image5", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def name_rrn_auth(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/name_rrn_auth"""
        return self.call("name_rrn_auth", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def payment_card_ocr(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/payment_card_ocr"""
        return self.call("payment_card_ocr", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ocr_identi1(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ocr_identi1"""
        return self.call("ocr_identi1", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ocr_identi2(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ocr_identi2"""
        return self.call("ocr_identi2", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ocr_identi3(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ocr_identi3"""
        return self.call("ocr_identi3", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ocr_identi4(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ocr_identi4"""
        return self.call("ocr_identi4", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ocr_identi5(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ocr_identi5"""
        return self.call("ocr_identi5", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def land_rt_price(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/land_rt_price"""
        return self.call("land_rt_price", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pccc(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pccc"""
        return self.call("request_pccc", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def get_car_flooding(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/get_car_flooding"""
        return self.call("get_car_flooding", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def get_car_scrap(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/get_car_scrap"""
        return self.call("get_car_scrap", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_parts(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vehicle_parts"""
        return self.call("vehicle_parts", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_part(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vehicle_part"""
        return self.call("vehicle_part", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def vehicle_part_fit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/vehicle_part_fit"""
        return self.call("vehicle_part_fit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def email_risk_batch(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/email_risk_batch"""
        return self.call("email_risk_batch", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def check_spam_number(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/check_spam_number"""
        return self.call("check_spam_number", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def info(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/info"""
        return self.call("info", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def debarred_company(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/debarred_company"""
        return self.call("debarred_company", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def land_info(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/land_info"""
        return self.call("land_info", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def tax_cert_verify(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/tax_cert_verify"""
        return self.call("tax_cert_verify", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def tax_invoice_third_party_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/tax_invoice_third_party_check"""
        return self.call("tax_invoice_third_party_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def std_price_commercial(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/std_price_commercial"""
        return self.call("std_price_commercial", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def building_std_value(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/building_std_value"""
        return self.call("building_std_value", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def house_market_value(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/house_market_value"""
        return self.call("house_market_value", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def property_trade_cases(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/property_trade_cases"""
        return self.call("property_trade_cases", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_site_score(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_site_score"""
        return self.call("geo_site_score", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def geo_address_cleanup(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/geo_address_cleanup"""
        return self.call("geo_address_cleanup", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_building_register(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_building_register"""
        return self.call("request_building_register", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_cash_receipt_issue(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_cash_receipt_issue"""
        return self.call("request_cash_receipt_issue", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_cash_receipt_cancel(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_cash_receipt_cancel"""
        return self.call("request_cash_receipt_cancel", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_cash_receipt_amend(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_cash_receipt_amend"""
        return self.call("request_cash_receipt_amend", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_cash_receipt_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_cash_receipt_list"""
        return self.call("request_cash_receipt_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_income_by_payer(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_income_by_payer"""
        return self.call("request_income_by_payer", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_income_data_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_income_data_check"""
        return self.call("request_income_data_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_tax_payment_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_tax_payment_history"""
        return self.call("request_tax_payment_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kb_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kb_account_list"""
        return self.call("request_kb_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kb_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kb_transaction_history"""
        return self.call("request_kb_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kb_biz_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kb_biz_account_list"""
        return self.call("request_kb_biz_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kb_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kb_biz_transaction_history"""
        return self.call("request_kb_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_account_list"""
        return self.call("request_ibk_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_transaction_history"""
        return self.call("request_ibk_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_account_list"""
        return self.call("request_ibk_biz_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_transaction_history"""
        return self.call("request_ibk_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_account_list"""
        return self.call("request_hana_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_transaction_history"""
        return self.call("request_hana_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_biz_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_biz_account_list"""
        return self.call("request_hana_biz_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_biz_transaction_history"""
        return self.call("request_hana_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_account_list"""
        return self.call("request_nh_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_transaction_history"""
        return self.call("request_nh_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kb_account_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kb_account_detail"""
        return self.call("request_kb_account_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kb_biz_account_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kb_biz_account_detail"""
        return self.call("request_kb_biz_account_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_account_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_account_detail"""
        return self.call("request_ibk_account_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_account_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_account_detail"""
        return self.call("request_ibk_biz_account_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_account_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_account_detail"""
        return self.call("request_hana_account_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_biz_account_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_biz_account_detail"""
        return self.call("request_hana_biz_account_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_account_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_account_detail"""
        return self.call("request_nh_account_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kb_transfer_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kb_transfer_limit"""
        return self.call("request_kb_transfer_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kb_biz_transfer_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kb_biz_transfer_limit"""
        return self.call("request_kb_biz_transfer_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_transfer_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_transfer_limit"""
        return self.call("request_ibk_transfer_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_transfer_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_transfer_limit"""
        return self.call("request_ibk_biz_transfer_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_transfer_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_transfer_limit"""
        return self.call("request_hana_transfer_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_biz_transfer_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_biz_transfer_limit"""
        return self.call("request_hana_biz_transfer_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_transfer_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_transfer_limit"""
        return self.call("request_nh_transfer_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kb_passbook_copy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kb_passbook_copy"""
        return self.call("request_kb_passbook_copy", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kb_biz_passbook_copy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kb_biz_passbook_copy"""
        return self.call("request_kb_biz_passbook_copy", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_passbook_copy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_passbook_copy"""
        return self.call("request_ibk_passbook_copy", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_passbook_copy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_passbook_copy"""
        return self.call("request_ibk_biz_passbook_copy", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_passbook_copy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_passbook_copy"""
        return self.call("request_hana_passbook_copy", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_biz_passbook_copy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_biz_passbook_copy"""
        return self.call("request_hana_biz_passbook_copy", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_passbook_copy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_passbook_copy"""
        return self.call("request_nh_passbook_copy", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kb_bank_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kb_bank_bundle"""
        return self.call("request_kb_bank_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kb_biz_bank_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kb_biz_bank_bundle"""
        return self.call("request_kb_biz_bank_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_bank_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_bank_bundle"""
        return self.call("request_ibk_bank_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_bank_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_bank_bundle"""
        return self.call("request_ibk_biz_bank_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_bank_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_bank_bundle"""
        return self.call("request_hana_bank_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_biz_bank_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_biz_bank_bundle"""
        return self.call("request_hana_biz_bank_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhan_biz_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhan_biz_account_list"""
        return self.call("request_shinhan_biz_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhan_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhan_biz_transaction_history"""
        return self.call("request_shinhan_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhan_biz_account_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhan_biz_account_detail"""
        return self.call("request_shinhan_biz_account_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhan_biz_passbook_copy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhan_biz_passbook_copy"""
        return self.call("request_shinhan_biz_passbook_copy", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhan_biz_bank_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhan_biz_bank_bundle"""
        return self.call("request_shinhan_biz_bank_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_bank_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_bank_bundle"""
        return self.call("request_nh_bank_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhan_biz_transfer_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhan_biz_transfer_limit"""
        return self.call("request_shinhan_biz_transfer_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_woori_biz_transfer_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_woori_biz_transfer_limit"""
        return self.call("request_woori_biz_transfer_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_biz_transfer_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_biz_transfer_limit"""
        return self.call("request_nh_biz_transfer_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_bccard_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_bccard_biz_card_limit"""
        return self.call("request_bccard_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhancard_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhancard_biz_card_limit"""
        return self.call("request_shinhancard_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hanacard_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hanacard_biz_card_limit"""
        return self.call("request_hanacard_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_biz_card_limit"""
        return self.call("request_hana_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_woori_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_woori_biz_card_limit"""
        return self.call("request_woori_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhan_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhan_biz_card_limit"""
        return self.call("request_shinhan_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_lottecard_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_lottecard_biz_card_list"""
        return self.call("request_lottecard_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_lottecard_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_lottecard_biz_transaction_history"""
        return self.call("request_lottecard_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_lottecard_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_lottecard_biz_card_limit"""
        return self.call("request_lottecard_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_samsungcard_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_samsungcard_biz_card_list"""
        return self.call("request_samsungcard_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_samsungcard_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_samsungcard_biz_transaction_history"""
        return self.call("request_samsungcard_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_samsungcard_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_samsungcard_biz_card_limit"""
        return self.call("request_samsungcard_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_wooricard_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_wooricard_biz_card_list"""
        return self.call("request_wooricard_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_wooricard_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_wooricard_biz_transaction_history"""
        return self.call("request_wooricard_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_wooricard_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_wooricard_biz_card_limit"""
        return self.call("request_wooricard_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhcard_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhcard_biz_card_list"""
        return self.call("request_nhcard_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhcard_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhcard_biz_transaction_history"""
        return self.call("request_nhcard_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhcard_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhcard_biz_card_limit"""
        return self.call("request_nhcard_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hyundaicard_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hyundaicard_biz_card_list"""
        return self.call("request_hyundaicard_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hyundaicard_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hyundaicard_biz_transaction_history"""
        return self.call("request_hyundaicard_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hyundaicard_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hyundaicard_biz_card_limit"""
        return self.call("request_hyundaicard_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_woori_biz_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_woori_biz_account_list"""
        return self.call("request_woori_biz_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_woori_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_woori_biz_transaction_history"""
        return self.call("request_woori_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_woori_biz_account_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_woori_biz_account_detail"""
        return self.call("request_woori_biz_account_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_biz_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_biz_account_list"""
        return self.call("request_nh_biz_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_biz_transaction_history"""
        return self.call("request_nh_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kbcard_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kbcard_biz_card_list"""
        return self.call("request_kbcard_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kbcard_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kbcard_biz_card_limit"""
        return self.call("request_kbcard_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kbcard_biz_card_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kbcard_biz_card_detail"""
        return self.call("request_kbcard_biz_card_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kbcard_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kbcard_biz_transaction_history"""
        return self.call("request_kbcard_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kbcard_biz_transaction_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kbcard_biz_transaction_detail"""
        return self.call("request_kbcard_biz_transaction_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kbcard_biz_statement(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kbcard_biz_statement"""
        return self.call("request_kbcard_biz_statement", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kbcard_biz_next_payment(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kbcard_biz_next_payment"""
        return self.call("request_kbcard_biz_next_payment", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kbcard_biz_overdue(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kbcard_biz_overdue"""
        return self.call("request_kbcard_biz_overdue", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kbcard_biz_monthly_usage(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kbcard_biz_monthly_usage"""
        return self.call("request_kbcard_biz_monthly_usage", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_kbcard_biz_slip_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_kbcard_biz_slip_history"""
        return self.call("request_kbcard_biz_slip_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hanacard_biz_statement(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hanacard_biz_statement"""
        return self.call("request_hanacard_biz_statement", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hanacard_biz_next_payment(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hanacard_biz_next_payment"""
        return self.call("request_hanacard_biz_next_payment", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hanacard_biz_overdue(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hanacard_biz_overdue"""
        return self.call("request_hanacard_biz_overdue", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hanacard_biz_monthly_usage(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hanacard_biz_monthly_usage"""
        return self.call("request_hanacard_biz_monthly_usage", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hanacard_biz_slip_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hanacard_biz_slip_history"""
        return self.call("request_hanacard_biz_slip_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhancard_biz_statement(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhancard_biz_statement"""
        return self.call("request_shinhancard_biz_statement", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhancard_biz_next_payment(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhancard_biz_next_payment"""
        return self.call("request_shinhancard_biz_next_payment", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhancard_biz_overdue(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhancard_biz_overdue"""
        return self.call("request_shinhancard_biz_overdue", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhancard_biz_monthly_usage(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhancard_biz_monthly_usage"""
        return self.call("request_shinhancard_biz_monthly_usage", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhancard_biz_slip_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhancard_biz_slip_history"""
        return self.call("request_shinhancard_biz_slip_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_lottecard_biz_statement(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_lottecard_biz_statement"""
        return self.call("request_lottecard_biz_statement", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_lottecard_biz_next_payment(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_lottecard_biz_next_payment"""
        return self.call("request_lottecard_biz_next_payment", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_lottecard_biz_overdue(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_lottecard_biz_overdue"""
        return self.call("request_lottecard_biz_overdue", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_lottecard_biz_monthly_usage(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_lottecard_biz_monthly_usage"""
        return self.call("request_lottecard_biz_monthly_usage", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_lottecard_biz_slip_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_lottecard_biz_slip_history"""
        return self.call("request_lottecard_biz_slip_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_wooricard_biz_statement(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_wooricard_biz_statement"""
        return self.call("request_wooricard_biz_statement", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_wooricard_biz_next_payment(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_wooricard_biz_next_payment"""
        return self.call("request_wooricard_biz_next_payment", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_wooricard_biz_overdue(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_wooricard_biz_overdue"""
        return self.call("request_wooricard_biz_overdue", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_wooricard_biz_monthly_usage(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_wooricard_biz_monthly_usage"""
        return self.call("request_wooricard_biz_monthly_usage", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_wooricard_biz_slip_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_wooricard_biz_slip_history"""
        return self.call("request_wooricard_biz_slip_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhcard_biz_statement(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhcard_biz_statement"""
        return self.call("request_nhcard_biz_statement", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhcard_biz_next_payment(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhcard_biz_next_payment"""
        return self.call("request_nhcard_biz_next_payment", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhcard_biz_overdue(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhcard_biz_overdue"""
        return self.call("request_nhcard_biz_overdue", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhcard_biz_monthly_usage(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhcard_biz_monthly_usage"""
        return self.call("request_nhcard_biz_monthly_usage", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhcard_biz_slip_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhcard_biz_slip_history"""
        return self.call("request_nhcard_biz_slip_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hanacard_biz_transaction_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hanacard_biz_transaction_detail"""
        return self.call("request_hanacard_biz_transaction_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhancard_biz_transaction_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhancard_biz_transaction_detail"""
        return self.call("request_shinhancard_biz_transaction_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_lottecard_biz_transaction_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_lottecard_biz_transaction_detail"""
        return self.call("request_lottecard_biz_transaction_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_wooricard_biz_transaction_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_wooricard_biz_transaction_detail"""
        return self.call("request_wooricard_biz_transaction_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nhcard_biz_transaction_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nhcard_biz_transaction_detail"""
        return self.call("request_nhcard_biz_transaction_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_bccard_biz_transaction_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_bccard_biz_transaction_detail"""
        return self.call("request_bccard_biz_transaction_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_wetax_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_wetax_history"""
        return self.call("request_wetax_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_biz_account_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_biz_account_detail"""
        return self.call("request_nh_biz_account_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_biz_passbook_copy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_biz_passbook_copy"""
        return self.call("request_nh_biz_passbook_copy", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_woori_biz_passbook_copy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_woori_biz_passbook_copy"""
        return self.call("request_woori_biz_passbook_copy", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_biz_foreign_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_biz_foreign_account_list"""
        return self.call("request_nh_biz_foreign_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_biz_loan_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_biz_loan_account_list"""
        return self.call("request_nh_biz_loan_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_woori_biz_foreign_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_woori_biz_foreign_account_list"""
        return self.call("request_woori_biz_foreign_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_woori_biz_loan_account_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_woori_biz_loan_account_list"""
        return self.call("request_woori_biz_loan_account_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nh_biz_bank_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nh_biz_bank_bundle"""
        return self.call("request_nh_biz_bank_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_woori_biz_bank_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_woori_biz_bank_bundle"""
        return self.call("request_woori_biz_bank_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_bccard_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_bccard_biz_card_list"""
        return self.call("request_bccard_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_bccard_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_bccard_biz_transaction_history"""
        return self.call("request_bccard_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhancard_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhancard_biz_card_list"""
        return self.call("request_shinhancard_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhancard_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhancard_biz_transaction_history"""
        return self.call("request_shinhancard_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_corporate_loan_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_corporate_loan_check"""
        return self.call("request_pkg_corporate_loan_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_phone_sale_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_phone_sale_check"""
        return self.call("request_pkg_phone_sale_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_phone_recycle_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_phone_recycle_check"""
        return self.call("request_pkg_phone_recycle_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_rental_customer_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_rental_customer_check"""
        return self.call("request_pkg_rental_customer_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_rental_install_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_rental_install_check"""
        return self.call("request_pkg_rental_install_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_seller_onboarding_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_seller_onboarding_check"""
        return self.call("request_pkg_seller_onboarding_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_pkg_rental_biz_check(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_pkg_rental_biz_check"""
        return self.call("request_pkg_rental_biz_check", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def scourt_case(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/scourt_case"""
        return self.call("scourt_case", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_biz_card_list"""
        return self.call("request_hana_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hana_biz_card_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hana_biz_card_transaction_history"""
        return self.call("request_hana_biz_card_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hanacard_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hanacard_biz_card_list"""
        return self.call("request_hanacard_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hanacard_biz_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hanacard_biz_transaction_history"""
        return self.call("request_hanacard_biz_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhan_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhan_biz_card_list"""
        return self.call("request_shinhan_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_shinhan_biz_card_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_shinhan_biz_card_transaction_history"""
        return self.call("request_shinhan_biz_card_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_woori_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_woori_biz_card_list"""
        return self.call("request_woori_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_card_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_card_list"""
        return self.call("request_ibk_biz_card_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_card_limit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_card_limit"""
        return self.call("request_ibk_biz_card_limit", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_card_transaction_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_card_transaction_history"""
        return self.call("request_ibk_biz_card_transaction_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_card_transaction_detail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_card_transaction_detail"""
        return self.call("request_ibk_biz_card_transaction_detail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_monthly_usage(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_monthly_usage"""
        return self.call("request_ibk_biz_monthly_usage", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_next_payment(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_next_payment"""
        return self.call("request_ibk_biz_next_payment", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_statement(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_statement"""
        return self.call("request_ibk_biz_statement", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_overdue(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_overdue"""
        return self.call("request_ibk_biz_overdue", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_slip_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_slip_history"""
        return self.call("request_ibk_biz_slip_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_ibk_biz_transit_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_ibk_biz_transit_history"""
        return self.call("request_ibk_biz_transit_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_local_tax_payment(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_local_tax_payment"""
        return self.call("request_local_tax_payment", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_police_penalty(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_police_penalty"""
        return self.call("request_police_penalty", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_mortgage_loan(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_mortgage_loan"""
        return self.call("request_mortgage_loan", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_housing_refund_balance(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_housing_refund_balance"""
        return self.call("request_housing_refund_balance", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_housing_pension_balance(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_housing_pension_balance"""
        return self.call("request_housing_pension_balance", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_housing_loan_stage(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_housing_loan_stage"""
        return self.call("request_housing_loan_stage", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_mortgage_application(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_mortgage_application"""
        return self.call("request_mortgage_application", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_parking_fine_target(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_parking_fine_target"""
        return self.call("request_parking_fine_target", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_confirm_verify(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_confirm_verify"""
        return self.call("request_confirm_verify", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_power_bill(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_power_bill"""
        return self.call("request_power_bill", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_military_service_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_military_service_cert"""
        return self.call("request_military_service_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_driver_career_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_driver_career_cert"""
        return self.call("request_driver_career_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_local_tax_clearance_cert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_local_tax_clearance_cert"""
        return self.call("request_local_tax_clearance_cert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_building_register_cho(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_building_register_cho"""
        return self.call("request_building_register_cho", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_land_register(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_land_register"""
        return self.call("request_land_register", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_cadastral_map(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_cadastral_map"""
        return self.call("request_cadastral_map", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_forest_map(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_forest_map"""
        return self.call("request_forest_map", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_tax_return_pdf(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_tax_return_pdf"""
        return self.call("request_tax_return_pdf", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_business_sales(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_business_sales"""
        return self.call("request_business_sales", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_business_purchase(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_business_purchase"""
        return self.call("request_business_purchase", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_etax_sales_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_etax_sales_list"""
        return self.call("request_etax_sales_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_etax_purchase_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_etax_purchase_list"""
        return self.call("request_etax_purchase_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_etax_sales_summary(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_etax_sales_summary"""
        return self.call("request_etax_sales_summary", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_etax_purchase_summary(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_etax_purchase_summary"""
        return self.call("request_etax_purchase_summary", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_etax_stats(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_etax_stats"""
        return self.call("request_etax_stats", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_etax_client_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_etax_client_list"""
        return self.call("request_etax_client_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_etax_item_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_etax_item_list"""
        return self.call("request_etax_item_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_etax_issue(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_etax_issue"""
        return self.call("request_etax_issue", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_etax_amend(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_etax_amend"""
        return self.call("request_etax_amend", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_etax_status(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_etax_status"""
        return self.call("request_etax_status", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_vehicle_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_history"""
        return self.call("request_vehicle_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_income_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_income_bundle"""
        return self.call("request_income_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_tax_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_tax_bundle"""
        return self.call("request_tax_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_housing_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_housing_bundle"""
        return self.call("request_housing_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_license_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_license_bundle"""
        return self.call("request_license_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def kras_report_jobs_create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/kras_report_jobs"""
        return self.call("kras_report_jobs_create", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def kras_report_jobs_status(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/kras_report_jobs/status"""
        return self.call("kras_report_jobs_status", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def kras_report_jobs_pdf(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/kras_report_jobs/pdf"""
        return self.call("kras_report_jobs_pdf", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def iros_monitor_register(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/iros_monitor"""
        return self.call("iros_monitor_register", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def iros_monitor_status(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/iros_monitor/status"""
        return self.call("iros_monitor_status", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def iros_monitor_changed(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/iros_monitor/changed"""
        return self.call("iros_monitor_changed", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def iros_monitor_list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/iros_monitor/list"""
        return self.call("iros_monitor_list", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def biz_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/biz_search"""
        return self.call("biz_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def reverse_ip(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/reverse_ip"""
        return self.call("reverse_ip", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def ip_history(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/ip_history"""
        return self.call("ip_history", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def url_html(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/url_html"""
        return self.call("url_html", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def url_similarity(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/url_similarity"""
        return self.call("url_similarity", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def google_lens_search(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/google_lens_search"""
        return self.call("google_lens_search", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def crawl_youtube(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/crawl_youtube"""
        return self.call("crawl_youtube", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def url_to_markdown(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/url_to_markdown"""
        return self.call("url_to_markdown", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def web_capture_extract(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/web_capture_extract"""
        return self.call("web_capture_extract", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def stt(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/stt"""
        return self.call("stt", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def voice_change(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/voice_change"""
        return self.call("voice_change", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def face_blur(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/face_blur"""
        return self.call("face_blur", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def pdf_to_docx(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/pdf_to_docx"""
        return self.call("pdf_to_docx", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def pdf_to_image(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/pdf_to_image"""
        return self.call("pdf_to_image", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def pdf_merge(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/pdf_merge"""
        return self.call("pdf_merge", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def docx_to_pdf(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/docx_to_pdf"""
        return self.call("docx_to_pdf", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def file_convert(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/file_convert"""
        return self.call("file_convert", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def hwp_to_pdf(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/hwp_to_pdf"""
        return self.call("hwp_to_pdf", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def file_to_markdown(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/file_to_markdown"""
        return self.call("file_to_markdown", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def file_convert_formats(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """GET /rest/file_convert/formats"""
        return self.call("file_convert_formats", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def base64_to_image(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/base64_to_image"""
        return self.call("base64_to_image", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def set_watermark(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/set_watermark"""
        return self.call("set_watermark", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def get_watermark(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/get_watermark"""
        return self.call("get_watermark", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def draw_watermark_pdf(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/draw_watermark_pdf"""
        return self.call("draw_watermark_pdf", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def draw_watermark_image(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/draw_watermark_image"""
        return self.call("draw_watermark_image", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def remove_watermark_image(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/remove_watermark_image"""
        return self.call("remove_watermark_image", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def remove_watermark_pdf(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/remove_watermark_pdf"""
        return self.call("remove_watermark_pdf", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def remove_watermark_video(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/remove_watermark_video"""
        return self.call("remove_watermark_video", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def nsfw_detection(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/nsfw_detection"""
        return self.call("nsfw_detection", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def image_similarity(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/image_similarity"""
        return self.call("image_similarity", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def video_to_mp3(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/video_to_mp3"""
        return self.call("video_to_mp3", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def extract_video_thumbnail(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/extract_video_thumbnail"""
        return self.call("extract_video_thumbnail", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def word_cloud(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """POST /rest/word_cloud"""
        return self.call("word_cloud", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def face_detection(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/face_detection"""
        return self.call("face_detection", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def kyc_verify(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/kyc_verify"""
        return self.call("kyc_verify", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def llm_models(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/llm/models"""
        return self.call("llm_models", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def llm_chat(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/llm/chat"""
        return self.call("llm_chat", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def image_batch_status(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """GET /rest/image-generation/jobs/{job_id}"""
        return self.call("image_batch_status", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def image_batch_result(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Union[ApickResult, ApickBinaryResult]:
        """GET /rest/image-generation/jobs/{job_id}/images/{index}"""
        return self.call("image_batch_result", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def llm_sessions(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/llm/sessions/create"""
        return self.call("llm_sessions", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def text_pronunciation(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/llm/text_pronunciation"""
        return self.call("text_pronunciation", params, idempotency_key=idempotency_key, timeout=timeout, **fields)
