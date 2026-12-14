# 호출 목록 / Service list

자동 생성 파일입니다(`scripts/generate_python.js`). 요청 값 이름과 응답은 [에이픽 개발가이드](https://apick.app/dev_guide)를 보세요.
Generated file. See the [APICK developer guide](https://apick.app/dev_guide) for parameters and responses.

| Python 메서드 / method | 방식 / HTTP | 경로 / path | 출력 / output |
| --- | --- | --- | --- |
| `business_details` | POST | `/rest/biz_detail` | JSON |
| `venture_business` | POST | `/rest/venture_biz_info` | JSON |
| `ecommerce_registration` | POST | `/rest/ecommerce_registration` | JSON |
| `track_parcel` | POST | `/rest/parcel_tracking` | JSON |
| `track_parcel_auto` | POST | `/rest/parcel_tracking_auto` | JSON |
| `validate_email` | POST | `/rest/check_email_valid` | JSON |
| `validate_phone` | POST | `/rest/check_phone_valid` | JSON |
| `holidays` | POST | `/rest/holiday_info` | JSON |
| `search_address` | POST | `/rest/search_juso` | JSON |
| `vehicle_model_info` | POST | `/rest/vehicle_model_info` | JSON |
| `vehicle_catalog` | POST | `/rest/vehicle_catalog` | JSON |
| `ocr` | POST | `/rest/ocr` | JSON |
| `read_business_document` | POST | `/rest/business_doc_ocr` | JSON |
| `face_similarity` | POST | `/rest/face_similarity` | JSON |
| `mask_resident_number` | POST | `/rest/hide_rrn` | 파일 / file |
| `mask_residence_card` | POST | `/rest/identity_document_residence_card` | JSON |
| `mask_passport` | POST | `/rest/identity_document_passport` | JSON |
| `mask_id_card` | POST | `/rest/identity_document_id_card` | JSON |
| `mask_driver_license` | POST | `/rest/identity_document_driver_license` | JSON |
| `dns_lookup` | POST | `/rest/nslookup` | JSON |
| `geolocate` | POST | `/rest/location` | JSON |
| `whois` | POST | `/rest/whois` | JSON |
| `google_search` | POST | `/rest/google_search` | JSON |
| `google_image_search` | POST | `/rest/google_image_search` | JSON |
| `google_news_search` | POST | `/rest/google_news_search` | JSON |
| `google_shopping_search` | POST | `/rest/google_shopping_search` | JSON |
| `google_maps_search` | POST | `/rest/google_maps_search` | JSON |
| `google_rank_check` | POST | `/rest/google_rank_check` | JSON |
| `instagram_profile` | POST | `/rest/instagram_profile` | JSON |
| `instagram_post` | POST | `/rest/instagram_post` | JSON |
| `tiktok_profile` | POST | `/rest/tiktok_profile` | JSON |
| `amazon_product` | POST | `/rest/amazon_product` | JSON |
| `x_profile` | POST | `/rest/x_profile` | JSON |
| `x_post` | POST | `/rest/x_post` | JSON |
| `coupang_product` | POST | `/rest/coupang_product` | JSON |
| `naver_shopping_product` | POST | `/rest/naver_shopping_product` | JSON |
| `linkedin_profile` | POST | `/rest/linkedin_profile` | JSON |
| `linkedin_company` | POST | `/rest/linkedin_company` | JSON |
| `linkedin_job` | POST | `/rest/linkedin_job` | JSON |
| `court_auction` | POST | `/rest/court_auction` | JSON |
| `court_auction_search` | POST | `/rest/court_auction_search` | JSON |
| `court_auction_changes` | POST | `/rest/court_auction_changes` | JSON |
| `court_auction_photos` | POST | `/rest/court_auction_photos` | JSON |
| `court_auction_docs` | POST | `/rest/court_auction_docs` | JSON |
| `court_auction_docs_status` | POST | `/rest/court_auction_docs/status` | JSON |
| `court_auction_job` | GET | `/rest/court_auction_jobs` | JSON |
| `court_auction_job_file` | GET | `/rest/court_auction_jobs` | 파일 / file |
| `bid_notice` | POST | `/rest/bid_notice` | JSON |
| `bid_award` | POST | `/rest/bid_award` | JSON |
| `dart_disclosure` | POST | `/rest/dart_disclosure` | JSON |
| `dart_company` | POST | `/rest/dart_company` | JSON |
| `dart_financials` | POST | `/rest/dart_financials` | JSON |
| `rtms_trade` | POST | `/rest/rtms_trade` | JSON |
| `rtms_rent` | POST | `/rest/rtms_rent` | JSON |
| `registry_doc_verify` | POST | `/rest/registry_doc_verify` | JSON |
| `corp_finance` | POST | `/rest/corp_finance` | JSON |
| `building_register` | POST | `/rest/bldrgst` | JSON |
| `app_reviews` | POST | `/rest/app_reviews` | JSON |
| `vehicle_emission` | POST | `/rest/vehicle_emission` | JSON |
| `exchange_rate` | POST | `/rest/exchange_rate` | JSON |
| `vehicle_recall` | POST | `/rest/vehicle_recall` | JSON |
| `hipass_unpaid` | POST | `/rest/hipass_unpaid` | JSON |
| `vehicle_tax_calc` | POST | `/rest/vehicle_tax_calc` | JSON |
| `geo_standardize` | POST (JSON) | `/rest/geo_standardize` | JSON |
| `geo_batch_geocode` | POST (JSON) | `/rest/geo_batch_geocode` | JSON |
| `geo_reverse` | POST (JSON) | `/rest/geo_reverse` | JSON |
| `geo_address_search` | POST (JSON) | `/rest/geo_address_search` | JSON |
| `geo_place_search` | POST (JSON) | `/rest/geo_place_search` | JSON |
| `geo_admin_code` | POST (JSON) | `/rest/geo_admin_code` | JSON |
| `geo_compare_address` | POST (JSON) | `/rest/geo_compare_address` | JSON |
| `geo_measure` | POST (JSON) | `/rest/geo_measure` | JSON |
| `geo_geojson_analyze` | POST (JSON) | `/rest/geo_geojson_analyze` | JSON |
| `geo_address_quality` | POST (JSON) | `/rest/geo_address_quality` | JSON |
| `geo_address_autocomplete` | POST (JSON) | `/rest/geo_address_autocomplete` | JSON |
| `geo_district_boundary` | POST (JSON) | `/rest/geo_district_boundary` | JSON |
| `geo_neighborhood` | POST (JSON) | `/rest/geo_neighborhood` | JSON |
| `registry_realestate_search` | POST | `/rest/registry_realestate_search` | JSON |
| `registry_corporate_search` | POST | `/rest/registry_corporate_search` | JSON |
| `create_registry_realestate_job` | POST | `/rest/registry_realestate_jobs` | 파일 / file |
| `create_registry_corporate_job` | POST | `/rest/registry_corporate_jobs` | 파일 / file |
| `screenshot` | POST | `/rest/url_screenshot` | 파일 / file |
| `youtube_metadata` | POST | `/rest/youtube_metadata` | JSON |
| `youtube_thumbnail` | POST | `/rest/youtube_thumbnail` | 파일 / file |
| `youtube_subtitle_list` | POST | `/rest/youtube_subtitle_list` | JSON |
| `youtube_subtitle` | POST | `/rest/youtube_subtitle` | 파일 / file |
| `youtube_search` | POST | `/rest/youtube_search` | JSON |
| `youtube_channel` | POST | `/rest/youtube_channel` | JSON |
| `youtube_playlist` | POST | `/rest/youtube_playlist` | JSON |
| `youtube_hashtag` | POST | `/rest/youtube_hashtag` | JSON |
| `youtube_comments` | POST | `/rest/youtube_comments` | JSON |
| `create_tts_job` | POST | `/rest/tts/jobs` | JSON |
| `create_video_job` | POST | `/rest/seedance/jobs` | JSON |
| `html_to_pdf` | POST | `/rest/html_to_pdf` | 파일 / file |
| `document_create` | POST (JSON) | `/rest/document_create` | JSON |
| `document_list` | POST (JSON) | `/rest/document_list` | JSON |
| `document_get` | POST (JSON) | `/rest/document_get` | JSON |
| `document_update` | POST (JSON) | `/rest/document_update` | JSON |
| `document_delete` | POST (JSON) | `/rest/document_delete` | JSON |
| `document_ai_write` | POST (JSON) | `/rest/document_ai_write` | JSON |
| `document_quote` | POST (JSON) | `/rest/document_quote` | JSON |
| `document_download` | POST (JSON) | `/rest/document_download` | 파일 / file |
| `document_quota` | POST (JSON) | `/rest/document_quota` | JSON |
| `document_template` | POST (JSON) | `/rest/document_template` | JSON |
| `document_templates` | POST (JSON) | `/rest/document_templates` | JSON |
| `document_assist` | POST (JSON) | `/rest/document_assist` | JSON |
| `document_review` | POST (JSON) | `/rest/document_review` | JSON |
| `document_attachment_list` | POST (JSON) | `/rest/document_attachment_list` | JSON |
| `document_attachment_add` | POST (JSON) | `/rest/document_attachment_add` | JSON |
| `document_attachment_remove` | POST (JSON) | `/rest/document_attachment_remove` | JSON |
| `document_download_bundle` | POST (JSON) | `/rest/document_download_bundle` | 파일 / file |
| `document_download_pdf` | POST (JSON) | `/rest/document_download_pdf` | 파일 / file |
| `document_workflow_quote` | POST (JSON) | `/rest/document_workflow_quote` | JSON |
| `document_workflow_start` | POST (JSON) | `/rest/document_workflow_start` | JSON |
| `document_workflow_get` | POST (JSON) | `/rest/document_workflow_get` | JSON |
| `document_workflow_answer` | POST (JSON) | `/rest/document_workflow_answer` | JSON |
| `document_workflow_apply` | POST (JSON) | `/rest/document_workflow_apply` | JSON |
| `document_workflow_cancel` | POST (JSON) | `/rest/document_workflow_cancel` | JSON |
| `document_verify` | POST (JSON) | `/rest/document_verify` | JSON |
| `document_finalize` | POST (JSON) | `/rest/document_finalize` | JSON |
| `form_document` | POST (JSON) | `/rest/form_document` | 파일 / file |
| `form_bundle` | POST | `/rest/form_document_batch` | 파일 / file |
| `form_list` | POST | `/rest/form_list` | JSON |
| `form_fields` | POST | `/rest/form_fields` | JSON |
| `form_preview` | POST | `/rest/form_preview` | JSON |
| `form_ai_fill` | POST (JSON) | `/rest/form_ai_fill` | JSON |
| `json_to_excel` | POST | `/rest/json_to_excel` | 파일 / file |
| `summarize` | POST | `/rest/llm/text_summary` | JSON |
| `polish` | POST | `/rest/llm/text_polish` | JSON |
| `generate_images` | POST | `/rest/image-generation/generate` | JSON |
| `request_employment` | POST | `/rest/req_employment` | JSON |
| `request_personal_income` | POST | `/rest/req_personal_income` | JSON |
| `request_nps_join_history` | POST | `/rest/req_nps_join_history` | JSON |
| `request_nps_deduction_cert` | POST | `/rest/req_nps_deduction_cert` | JSON |
| `request_nps_career_history` | POST | `/rest/req_nps_career_history` | JSON |
| `request_nps_join_cert` | POST | `/rest/req_nps_join_cert` | JSON |
| `request_nps_career_cert` | POST | `/rest/req_nps_career_cert` | JSON |
| `request_nps_lump_sum_cert` | POST | `/rest/req_nps_lump_sum_cert` | JSON |
| `request_nps_rehabilitation_cert` | POST | `/rest/req_nps_rehabilitation_cert` | JSON |
| `request_nps_pension_tax_cert` | POST | `/rest/req_nps_pension_tax_cert` | JSON |
| `request_nps_pension_payment_cert` | POST | `/rest/req_nps_pension_payment_cert` | JSON |
| `request_nps_member_cert` | POST | `/rest/req_nps_member_cert` | JSON |
| `request_nps_paid_cert` | POST | `/rest/req_nps_paid_cert` | JSON |
| `request_nps_contribution_unpaid_cert` | POST | `/rest/req_nps_contribution_unpaid_cert` | JSON |
| `request_driving_license` | POST | `/rest/req_driving_license` | JSON |
| `request_health_checkup` | POST | `/rest/req_health_checkup` | JSON |
| `request_cash_receipt_deduction` | POST | `/rest/req_cash_receipt_deduction` | JSON |
| `request_tax_return_history` | POST | `/rest/req_tax_return_history` | JSON |
| `request_income_amount_cert` | POST | `/rest/req_income_amount_cert` | JSON |
| `request_pension_credit_cert` | POST | `/rest/req_pension_credit_cert` | JSON |
| `request_fact_cert` | POST | `/rest/req_fact_cert` | JSON |
| `request_tax_clearance_cert` | POST | `/rest/req_tax_clearance_cert` | JSON |
| `request_income_cert_bundle` | POST | `/rest/req_income_cert_bundle` | JSON |
| `request_business_cert_bundle` | POST | `/rest/req_business_cert_bundle` | JSON |
| `request_business_registration_cert` | POST | `/rest/req_business_registration_cert` | JSON |
| `request_vat_tax_base_cert` | POST | `/rest/req_vat_tax_base_cert` | JSON |
| `request_financial_statement_cert` | POST | `/rest/req_financial_statement_cert` | JSON |
| `request_closure_cert` | POST | `/rest/req_closure_cert` | JSON |
| `request_resident_registration` | POST | `/rest/req_resident_registration` | JSON |
| `request_resident_registration_cho` | POST | `/rest/req_resident_registration_cho` | JSON |
| `request_vehicle_register_doc` | POST | `/rest/req_vehicle_register_doc` | JSON |
| `request_nps_bundle` | POST | `/rest/req_nps_bundle` | JSON |
| `request_efine_license_info` | POST | `/rest/req_efine_license_info` | JSON |
| `request_efine_penalty_points` | POST | `/rest/req_efine_penalty_points` | JSON |
| `request_efine_license_suspension` | POST | `/rest/req_efine_license_suspension` | JSON |
| `request_efine_license_incapacity` | POST | `/rest/req_efine_license_incapacity` | JSON |
| `request_efine_international_license` | POST | `/rest/req_efine_international_license` | JSON |
| `request_efine_muin_list` | POST | `/rest/req_efine_muin_list` | JSON |
| `request_efine_fine_unpaid` | POST | `/rest/req_efine_fine_unpaid` | JSON |
| `request_efine_fine_paid` | POST | `/rest/req_efine_fine_paid` | JSON |
| `request_efine_penalty_unpaid` | POST | `/rest/req_efine_penalty_unpaid` | JSON |
| `request_efine_penalty_paid` | POST | `/rest/req_efine_penalty_paid` | JSON |
| `request_efine_violation_check` | POST | `/rest/req_efine_violation_check` | JSON |
| `request_efine_accident_confirm` | POST | `/rest/req_efine_accident_confirm` | JSON |
| `request_efine_bundle` | POST | `/rest/req_efine_bundle` | JSON |
| `request_employment_insurance_burden` | POST | `/rest/req_employment_insurance_burden` | JSON |
| `request_gwangju_water_bill` | POST | `/rest/req_gwangju_water_bill` | JSON |
| `request_tech_cert_verify` | POST | `/rest/req_tech_cert_verify` | JSON |
| `request_social_insurance_workplace` | POST | `/rest/req_social_insurance_workplace` | JSON |
| `request_nhis_premium_status` | POST | `/rest/req_nhis_premium_status` | JSON |
| `request_accident_free7y` | POST | `/rest/req_accident_free_7y` | JSON |
| `request_franchise_sales_total` | POST | `/rest/req_franchise_sales_total` | JSON |
| `request_biz_purchase_total` | POST | `/rest/req_biz_purchase_total` | JSON |
| `request_consumer_usage_total` | POST | `/rest/req_consumer_usage_total` | JSON |
| `request_standard_pay_history` | POST | `/rest/req_standard_pay_history` | JSON |
| `request_passport_status` | POST | `/rest/req_passport_status` | JSON |
| `request_passport_history` | POST | `/rest/req_passport_history` | JSON |
| `web_scrape` | POST (JSON) | `/rest/web_scrape` | JSON |
| `web_reader` | POST (JSON) | `/rest/web_reader` | JSON |
| `web_map` | POST (JSON) | `/rest/web_map` | JSON |
| `web_links` | POST (JSON) | `/rest/web_links` | JSON |
| `web_metadata` | POST (JSON) | `/rest/web_metadata` | JSON |
| `web_sitemap` | POST (JSON) | `/rest/web_sitemap` | JSON |
| `web_parse_pdf` | POST (JSON) | `/rest/web_parse_pdf` | JSON |
| `web_diff` | POST (JSON) | `/rest/web_diff` | JSON |
| `web_extract` | POST (JSON) | `/rest/web_extract` | JSON |
| `web_site_search` | POST (JSON) | `/rest/web_site_search` | JSON |
| `web_search` | POST (JSON) | `/rest/web_search` | JSON |
| `web_crawl` | POST (JSON) | `/rest/web_crawl` | JSON |
| `web_batch_scrape` | POST (JSON) | `/rest/web_batch_scrape` | JSON |
| `price_watch` | POST (JSON) | `/rest/price_watch` | JSON |
| `subsidy_program` | POST (JSON) | `/rest/subsidy_program` | JSON |
| `company_news` | POST (JSON) | `/rest/company_news` | JSON |
| `realestate_news` | POST (JSON) | `/rest/realestate_news` | JSON |
| `get_web_job` | GET | `/rest/web_jobs/status` | JSON |
| `web_llmstxt` | POST (JSON) | `/rest/web_llmstxt` | JSON |
| `web_research` | POST (JSON) | `/rest/web_research` | JSON |
| `firecrawl_scrape` | POST (JSON) | `/rest/v1/scrape` | JSON |
| `firecrawl_map` | POST (JSON) | `/rest/v1/map` | JSON |
| `firecrawl_crawl` | POST (JSON) | `/rest/v1/crawl` | JSON |
| `firecrawl_search` | POST (JSON) | `/rest/v1/search` | JSON |
| `firecrawl_batch_scrape` | POST (JSON) | `/rest/v1/batch/scrape` | JSON |
| `firecrawl_extract` | POST (JSON) | `/rest/v1/extract` | JSON |
| `jina_search` | GET | `/rest/jina/search` | JSON |
| `firecrawl_llmstxt` | POST (JSON) | `/rest/v2/llmstxt` | JSON |
| `firecrawl_deep_research` | POST (JSON) | `/rest/v2/deep-research` | JSON |
| `jina_reader_post` | POST (JSON) | `/rest/r` | JSON |
| `jina_deep_search` | POST (JSON) | `/rest/deepsearch/v1/chat/completions` | JSON |
