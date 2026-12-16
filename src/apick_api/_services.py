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
    "court_auction_job": {"endpoint": "/rest/court_auction_jobs", "method": "GET", "json": False, "output": "json", "timeout": 20, "filename": None},
    "court_auction_job_file": {"endpoint": "/rest/court_auction_jobs", "method": "GET", "json": False, "output": "binary", "timeout": 120, "filename": "court_auction_file"},
    "bid_notice": {"endpoint": "/rest/bid_notice", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "bid_award": {"endpoint": "/rest/bid_award", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "dart_disclosure": {"endpoint": "/rest/dart_disclosure", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "dart_company": {"endpoint": "/rest/dart_company", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "dart_financials": {"endpoint": "/rest/dart_financials", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "rtms_trade": {"endpoint": "/rest/rtms_trade", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "rtms_rent": {"endpoint": "/rest/rtms_rent", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "registry_doc_verify": {"endpoint": "/rest/registry_doc_verify", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "corp_finance": {"endpoint": "/rest/corp_finance", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "building_register": {"endpoint": "/rest/bldrgst", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "app_reviews": {"endpoint": "/rest/app_reviews", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "vehicle_emission": {"endpoint": "/rest/vehicle_emission", "method": "POST", "json": False, "output": "json", "timeout": 25, "filename": None},
    "exchange_rate": {"endpoint": "/rest/exchange_rate", "method": "POST", "json": False, "output": "json", "timeout": 25, "filename": None},
    "vehicle_recall": {"endpoint": "/rest/vehicle_recall", "method": "POST", "json": False, "output": "json", "timeout": 45, "filename": None},
    "hipass_unpaid": {"endpoint": "/rest/hipass_unpaid", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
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
    "request_vehicle_register_doc": {"endpoint": "/rest/req_vehicle_register_doc", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_nps_bundle": {"endpoint": "/rest/req_nps_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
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
    "court_auction_appraisal": {"endpoint": "/rest/court_auction_appraisal", "method": "POST", "json": False, "output": "json", "timeout": 30, "filename": None},
    "court_auction_appraisal_status": {"endpoint": "/rest/court_auction_appraisal/status", "method": "POST", "json": False, "output": "json", "timeout": 20, "filename": None},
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
    "request_driving_license_valid": {"endpoint": "/rest/req_driving_license_valid", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_gov24_bundle": {"endpoint": "/rest/req_gov24_bundle", "method": "POST", "json": False, "output": "json", "timeout": 35, "filename": None},
    "request_hometax_bundle": {"endpoint": "/rest/req_hometax_bundle", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
    "request_hometax_biz_bundle": {"endpoint": "/rest/req_hometax_biz_bundle", "method": "POST", "json": False, "output": "json", "timeout": 60, "filename": None},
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

    def court_auction_job(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """GET /rest/court_auction_jobs"""
        return self.call("court_auction_job", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_job_file(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickBinaryResult:
        """GET /rest/court_auction_jobs"""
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

    def request_vehicle_register_doc(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_vehicle_register_doc"""
        return self.call("request_vehicle_register_doc", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_nps_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_nps_bundle"""
        return self.call("request_nps_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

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

    def court_auction_appraisal(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_appraisal"""
        return self.call("court_auction_appraisal", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def court_auction_appraisal_status(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/court_auction_appraisal/status"""
        return self.call("court_auction_appraisal_status", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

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

    def request_driving_license_valid(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_driving_license_valid"""
        return self.call("request_driving_license_valid", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_gov24_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_gov24_bundle"""
        return self.call("request_gov24_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hometax_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hometax_bundle"""
        return self.call("request_hometax_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

    def request_hometax_biz_bundle(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ApickResult:
        """POST /rest/req_hometax_biz_bundle"""
        return self.call("request_hometax_biz_bundle", params, idempotency_key=idempotency_key, timeout=timeout, **fields)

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
