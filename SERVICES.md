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
| `court_auction_appraisal` | POST | `/rest/court_auction_appraisal` | JSON |
| `court_auction_appraisal_status` | POST | `/rest/court_auction_appraisal/status` | JSON |
| `court_auction_job` | GET | `/rest/court_auction_jobs/{jobId}` | JSON |
| `court_auction_job_file` | GET | `/rest/court_auction_jobs/{jobId}/file` | 파일 / file |
| `bid_notice` | POST | `/rest/bid_notice` | JSON |
| `bid_award` | POST | `/rest/bid_award` | JSON |
| `dart_disclosure` | POST | `/rest/dart_disclosure` | JSON |
| `dart_company` | POST | `/rest/dart_company` | JSON |
| `dart_financials` | POST | `/rest/dart_financials` | JSON |
| `rtms_trade` | POST | `/rest/rtms_trade` | JSON |
| `rtms_rent` | POST | `/rest/rtms_rent` | JSON |
| `registry_doc_verify` | POST | `/rest/registry_doc_verify` | JSON |
| `registry_pdf_parse` | POST | `/rest/registry_pdf_parse` | JSON |
| `corp_finance` | POST | `/rest/corp_finance` | JSON |
| `building_register` | POST | `/rest/bldrgst` | JSON |
| `app_reviews` | POST | `/rest/app_reviews` | JSON |
| `vehicle_emission` | POST | `/rest/vehicle_emission` | JSON |
| `exchange_rate` | POST | `/rest/exchange_rate` | JSON |
| `vehicle_recall` | POST | `/rest/vehicle_recall` | JSON |
| `hipass_unpaid` | POST | `/rest/hipass_unpaid` | JSON |
| `building_use_check` | POST | `/rest/building_use_check` | JSON |
| `registry_owner_match` | POST | `/rest/registry_owner_match` | JSON |
| `registry_secured_rights` | POST | `/rest/registry_secured_rights` | JSON |
| `registry_restrictions` | POST | `/rest/registry_restrictions` | JSON |
| `jeonse_registry_check` | POST | `/rest/pkg_jeonse_registry_check` | JSON |
| `debarred_check` | POST | `/rest/debarred_check` | JSON |
| `vehicle_flood_check` | POST | `/rest/vehicle_flood_check` | JSON |
| `vehicle_recall_check` | POST | `/rest/vehicle_recall_check` | JSON |
| `used_car_check` | POST | `/rest/pkg_used_car_check` | JSON |
| `registry_trust_check` | POST | `/rest/registry_trust_check` | JSON |
| `registry_shared_ownership` | POST | `/rest/registry_shared_ownership` | JSON |
| `building_age_check` | POST | `/rest/building_age_check` | JSON |
| `biz_active_check` | POST | `/rest/biz_active_check` | JSON |
| `biz_ceo_match` | POST | `/rest/biz_ceo_match` | JSON |
| `partner_onboarding_check` | POST | `/rest/pkg_partner_onboarding` | JSON |
| `sale_registry_check` | POST | `/rest/pkg_sale_registry_check` | JSON |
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
| `request_driving_license_valid` | POST | `/rest/req_driving_license_valid` | JSON |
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
| `request_gov24_bundle` | POST | `/rest/req_gov24_bundle` | JSON |
| `request_vehicle_register_doc` | POST | `/rest/req_vehicle_register_doc` | JSON |
| `request_nps_bundle` | POST | `/rest/req_nps_bundle` | JSON |
| `request_hometax_bundle` | POST | `/rest/req_hometax_bundle` | JSON |
| `request_hometax_biz_bundle` | POST | `/rest/req_hometax_biz_bundle` | JSON |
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
| `public_price` | POST (JSON) | `/rest/public_price` | JSON |
| `court_auction_address` | POST (JSON) | `/rest/court_auction_address` | JSON |
| `court_auction_estimate` | POST (JSON) | `/rest/court_auction_estimate` | JSON |
| `court_auction_stats` | POST (JSON) | `/rest/court_auction_stats` | JSON |
| `court_auction_market` | POST (JSON) | `/rest/court_auction_market` | JSON |
| `court_auction_rights` | POST (JSON) | `/rest/court_auction_rights` | JSON |
| `court_auction_report` | POST (JSON) | `/rest/court_auction_report` | JSON |
| `court_auction_ai` | POST (JSON) | `/rest/court_auction_ai` | JSON |
| `court_auction_bid_calc` | POST (JSON) | `/rest/court_auction_bid_calc` | JSON |
| `court_auction_batch` | POST (JSON) | `/rest/court_auction_batch` | JSON |
| `court_auction_brief` | POST (JSON) | `/rest/court_auction_brief` | JSON |
| `court_auction_recommend` | POST (JSON) | `/rest/court_auction_recommend` | JSON |
| `court_auction_compare` | POST (JSON) | `/rest/court_auction_compare` | JSON |
| `court_auction_investment` | POST (JSON) | `/rest/court_auction_investment` | JSON |
| `court_auction_market_report` | POST (JSON) | `/rest/court_auction_market_report` | JSON |
| `geocode` | POST (JSON) | `/rest/geocode` | JSON |
| `biz_search_pro` | POST (JSON) | `/rest/biz_search_pro` | JSON |
| `biz_search_marketing` | POST (JSON) | `/rest/biz_search_marketing` | JSON |
| `biz_search_mobile` | POST (JSON) | `/rest/biz_search_mobile` | JSON |
| `biz_search_email` | POST (JSON) | `/rest/biz_search_email` | JSON |
| `biz_search_seller` | POST (JSON) | `/rest/biz_search_seller` | JSON |
| `biz_search_fresh` | POST (JSON) | `/rest/biz_search_fresh` | JSON |
| `biz_search_closed` | POST (JSON) | `/rest/biz_search_closed` | JSON |
| `biz_search_food` | POST (JSON) | `/rest/biz_search_food` | JSON |
| `biz_search_cafe` | POST (JSON) | `/rest/biz_search_cafe` | JSON |
| `biz_search_medical` | POST (JSON) | `/rest/biz_search_medical` | JSON |
| `biz_search_beauty` | POST (JSON) | `/rest/biz_search_beauty` | JSON |
| `biz_search_academy` | POST (JSON) | `/rest/biz_search_academy` | JSON |
| `biz_search_factory` | POST (JSON) | `/rest/biz_search_factory` | JSON |
| `biz_search_it` | POST (JSON) | `/rest/biz_search_it` | JSON |
| `biz_search_construction` | POST (JSON) | `/rest/biz_search_construction` | JSON |
| `biz_search_realty` | POST (JSON) | `/rest/biz_search_realty` | JSON |
| `biz_search_region` | POST (JSON) | `/rest/biz_search_region` | JSON |
| `biz_search_nearby` | POST (JSON) | `/rest/biz_search_nearby` | JSON |
| `biz_search_scale` | POST (JSON) | `/rest/biz_search_scale` | JSON |
| `biz_search_finance` | POST (JSON) | `/rest/biz_search_finance` | JSON |
| `biz_search_venture` | POST (JSON) | `/rest/biz_search_venture` | JSON |
| `biz_search_procurement` | POST (JSON) | `/rest/biz_search_procurement` | JSON |
| `biz_search_stats` | POST (JSON) | `/rest/biz_search_stats` | JSON |
| `biz_package_lead` | POST (JSON) | `/rest/biz_package_lead` | JSON |
| `biz_package_company` | POST (JSON) | `/rest/biz_package_company` | JSON |
| `biz_package_region` | POST (JSON) | `/rest/biz_package_region` | JSON |
| `biz_bulk_match` | POST (JSON) | `/rest/biz_bulk_match` | JSON |
| `biz_address_history` | POST (JSON) | `/rest/biz_address_history` | JSON |
| `biz_workforce` | POST (JSON) | `/rest/biz_workforce` | JSON |
| `biz_bid_profile` | POST (JSON) | `/rest/biz_bid_profile` | JSON |
| `biz_change_feed` | POST (JSON) | `/rest/biz_change_feed` | JSON |
| `biz_data_file` | POST (JSON) | `/rest/biz_data_file` | JSON |
| `vehicle_vin` | POST (JSON) | `/rest/vehicle_vin` | JSON |
| `vehicle_maintenance_kit` | POST (JSON) | `/rest/vehicle_maintenance_kit` | JSON |
| `ip_intel` | POST (JSON) | `/rest/ip_intel` | JSON |
| `request_family_cert_basic` | POST (JSON) | `/rest/req_family_cert_basic` | JSON |
| `request_family_cert_family` | POST (JSON) | `/rest/req_family_cert_family` | JSON |
| `request_family_cert_marriage` | POST (JSON) | `/rest/req_family_cert_marriage` | JSON |
| `request_family_cert_basic_detail` | POST (JSON) | `/rest/req_family_cert_basic_detail` | JSON |
| `request_family_cert_family_detail` | POST (JSON) | `/rest/req_family_cert_family_detail` | JSON |
| `request_family_cert_marriage_detail` | POST (JSON) | `/rest/req_family_cert_marriage_detail` | JSON |
| `request_family_cert_adoption` | POST (JSON) | `/rest/req_family_cert_adoption` | JSON |
| `request_family_cert_adoption_detail` | POST (JSON) | `/rest/req_family_cert_adoption_detail` | JSON |
| `request_family_cert_full_adoption` | POST (JSON) | `/rest/req_family_cert_full_adoption` | JSON |
| `request_family_cert_full_adoption_detail` | POST (JSON) | `/rest/req_family_cert_full_adoption_detail` | JSON |
| `request_nhis_payment_certificate` | POST (JSON) | `/rest/req_nhis_payment_certificate` | JSON |
| `request_withholding_submit_history` | POST (JSON) | `/rest/req_withholding_submit_history` | JSON |
| `request_wage_income_statement` | POST (JSON) | `/rest/req_wage_income_statement` | JSON |
| `request_vehicle_owner_verify` | POST (JSON) | `/rest/req_vehicle_owner_verify` | JSON |
| `request_immigration_fact_cert` | POST (JSON) | `/rest/req_immigration_fact_cert` | JSON |
| `request_nhis_bundle` | POST (JSON) | `/rest/req_nhis_bundle` | JSON |
| `request_family_cert_bundle` | POST (JSON) | `/rest/req_family_cert_bundle` | JSON |
| `request_nps_cert_bundle` | POST (JSON) | `/rest/req_nps_cert_bundle` | JSON |
| `request_nps_insolvency_bundle` | POST (JSON) | `/rest/req_nps_insolvency_bundle` | JSON |
| `request_pkg_driver_hiring_check` | POST (JSON) | `/rest/req_pkg_driver_hiring_check` | JSON |
| `request_pkg_career_verification` | POST (JSON) | `/rest/req_pkg_career_verification` | JSON |
| `request_pkg_year_end_tax_check` | POST (JSON) | `/rest/req_pkg_year_end_tax_check` | JSON |
| `request_pkg_personal_rehabilitation_check` | POST (JSON) | `/rest/req_pkg_personal_rehabilitation_check` | JSON |
| `request_pkg_business_loan_check` | POST (JSON) | `/rest/req_pkg_business_loan_check` | JSON |
| `request_pkg_business_closure_check` | POST (JSON) | `/rest/req_pkg_business_closure_check` | JSON |
| `request_pkg_rental_eligibility_check` | POST (JSON) | `/rest/req_pkg_rental_eligibility_check` | JSON |
| `request_pkg_traffic_accident_check` | POST (JSON) | `/rest/req_pkg_traffic_accident_check` | JSON |
| `request_pkg_healthcare_check` | POST (JSON) | `/rest/req_pkg_healthcare_check` | JSON |
| `request_pkg_vat_filing_check` | POST (JSON) | `/rest/req_pkg_vat_filing_check` | JSON |
| `request_pkg_franchise_sales_check` | POST (JSON) | `/rest/req_pkg_franchise_sales_check` | JSON |
| `request_pkg_counterparty_docs_check` | POST (JSON) | `/rest/req_pkg_counterparty_docs_check` | JSON |
| `vehicle_total_check` | POST (JSON) | `/rest/pkg_vehicle_total_check` | JSON |
| `realestate_total_check` | POST (JSON) | `/rest/pkg_realestate_total_check` | JSON |
| `threat_ip_check` | POST (JSON) | `/rest/threat_ip_check` | JSON |
| `threat_wallet_check` | POST (JSON) | `/rest/threat_wallet_check` | JSON |
| `threat_phone_check` | POST (JSON) | `/rest/threat_phone_check` | JSON |
| `threat_ip_list` | POST (JSON) | `/rest/threat_ip_list` | JSON |
| `ip_threat` | POST (JSON) | `/rest/ip_threat` | JSON |
| `ip_threat_bulk` | POST (JSON) | `/rest/ip_threat/bulk` | JSON |
| `ip_threat_feed` | POST (JSON) | `/rest/ip_threat/feed` | JSON |
| `registry_ai_analysis` | POST (JSON) | `/rest/registry_ai_analysis` | JSON 또는 파일 / JSON or file |
| `registry_realestate_ai` | POST (JSON) | `/rest/registry_realestate_ai` | JSON 또는 파일 / JSON or file |
| `court_auction_rights_ai_request` | POST (JSON) | `/rest/court_auction_rights_ai/request` | JSON |
| `court_auction_rights_ai_result` | POST (JSON) | `/rest/court_auction_rights_ai/result` | JSON 또는 파일 / JSON or file |
| `court_auction_rights_ai` | POST (JSON) | `/rest/court_auction_rights_ai` | JSON 또는 파일 / JSON or file |
| `court_auction_total_ai_request` | POST (JSON) | `/rest/court_auction_total_ai/request` | JSON |
| `court_auction_total_ai_result` | POST (JSON) | `/rest/court_auction_total_ai/result` | JSON 또는 파일 / JSON or file |
| `court_auction_total_ai` | POST (JSON) | `/rest/court_auction_total_ai` | JSON 또는 파일 / JSON or file |
| `dart_financial_trend` | POST (JSON) | `/rest/dart_financial_trend` | JSON |
| `dart_ownership` | POST (JSON) | `/rest/dart_ownership` | JSON |
| `dart_company_report` | POST (JSON) | `/rest/dart_company_report` | JSON |
| `registry_risk` | POST (JSON) | `/rest/registry_risk` | JSON |
| `lease_safety_check` | POST (JSON) | `/rest/lease_safety_check` | JSON |
| `counterparty_compliance_report` | POST (JSON) | `/rest/counterparty_compliance_report` | JSON |
| `naver_rank` | POST (JSON) | `/rest/naver_rank` | JSON |
| `job_postings` | POST (JSON) | `/rest/job_postings` | JSON |
| `hiring_signal` | POST (JSON) | `/rest/hiring_signal` | JSON |
| `used_car_price` | POST (JSON) | `/rest/used_car_price` | JSON |
| `car_market_trend` | POST (JSON) | `/rest/car_market_trend` | JSON |
| `apt_school` | POST (JSON) | `/rest/apt_school` | JSON |
| `commercial_zone` | POST (JSON) | `/rest/commercial_zone` | JSON |
| `auction_insight` | POST (JSON) | `/rest/auction_insight` | JSON |
| `call_api` | POST (JSON) | `/rest/` | JSON 또는 파일 / JSON or file |
| `request_nhis_premium_arrears_check` | POST (JSON) | `/rest/req_nhis_premium_arrears_check` | JSON |
| `request_vehicle_status_check` | POST (JSON) | `/rest/req_vehicle_status_check` | JSON |
| `request_vehicle_commercial_check` | POST (JSON) | `/rest/req_vehicle_commercial_check` | JSON |
| `request_vehicle_vin_match` | POST (JSON) | `/rest/req_vehicle_vin_match` | JSON |
| `request_vehicle_inspection_due` | POST (JSON) | `/rest/req_vehicle_inspection_due` | JSON |
| `request_vehicle_lien_check` | POST (JSON) | `/rest/req_vehicle_lien_check` | JSON |
| `request_vehicle_tax_check` | POST (JSON) | `/rest/req_vehicle_tax_check` | JSON |
| `request_vehicle_insurance_check` | POST (JSON) | `/rest/req_vehicle_insurance_check` | JSON |
| `request_vehicle_tuning_check` | POST (JSON) | `/rest/req_vehicle_tuning_check` | JSON |
| `request_vehicle_total_loss_check` | POST (JSON) | `/rest/req_vehicle_total_loss_check` | JSON |
| `request_local_tax_arrears_check` | POST (JSON) | `/rest/req_local_tax_arrears_check` | JSON |
| `request_landlord_tax_arrears_check` | POST (JSON) | `/rest/req_landlord_tax_arrears_check` | JSON |
| `request_building_owner_match` | POST (JSON) | `/rest/req_building_owner_match` | JSON |
| `registry_case_status` | POST (JSON) | `/rest/registry_case_status` | JSON |
| `sanctions_screening` | POST (JSON) | `/rest/sanctions_screening` | JSON |
| `geo_intel_population` | POST (JSON) | `/rest/geo_intel_population` | JSON |
| `geo_intel_household` | POST (JSON) | `/rest/geo_intel_household` | JSON |
| `geo_intel_company` | POST (JSON) | `/rest/geo_intel_company` | JSON |
| `geo_intel_boundary` | POST (JSON) | `/rest/geo_intel_boundary` | JSON |
| `geo_intel_transcoord` | POST (JSON) | `/rest/geo_intel_transcoord` | JSON |
| `geo_intel_reverse` | POST (JSON) | `/rest/geo_intel_reverse` | JSON |
| `geo_intel_living_pop` | POST (JSON) | `/rest/geo_intel_living_pop` | JSON |
| `geo_intel_living_pop_district` | POST (JSON) | `/rest/geo_intel_living_pop_district` | JSON |
| `geo_intel_est_sales` | POST (JSON) | `/rest/geo_intel_est_sales` | JSON |
| `geo_intel_subway_flow` | POST (JSON) | `/rest/geo_intel_subway_flow` | JSON |
| `biz_density` | POST (JSON) | `/rest/biz_density` | JSON |
| `biz_industry_mix` | POST (JSON) | `/rest/biz_industry_mix` | JSON |
| `biz_open_close` | POST (JSON) | `/rest/biz_open_close` | JSON |
| `biz_competitors` | POST (JSON) | `/rest/biz_competitors` | JSON |
| `biz_vacancy_scan` | POST (JSON) | `/rest/biz_vacancy_scan` | JSON |
| `biz_status_lookup` | POST (JSON) | `/rest/biz_status_lookup` | JSON |
| `biz_survival_stats` | POST (JSON) | `/rest/biz_survival_stats` | JSON |
| `biz_compare` | POST (JSON) | `/rest/biz_compare` | JSON |
| `biz_heat_grid` | POST (JSON) | `/rest/biz_heat_grid` | JSON |
| `biz_new_stores` | POST (JSON) | `/rest/biz_new_stores` | JSON |
| `auction_location_brief` | POST (JSON) | `/rest/auction_location_brief` | JSON |
| `building_area_check` | POST (JSON) | `/rest/building_area_check` | JSON |
| `land_zoning_check` | POST (JSON) | `/rest/land_zoning_check` | JSON |
| `building_seismic_check` | POST (JSON) | `/rest/building_seismic_check` | JSON |
| `building_parking_elevator_check` | POST (JSON) | `/rest/building_parking_elevator_check` | JSON |
| `account_holder_match` | POST (JSON) | `/rest/account_holder_match` | JSON |
| `building_profile_autofill` | POST (JSON) | `/rest/building_profile_autofill` | JSON |
| `biz_invoice_ready` | POST (JSON) | `/rest/biz_invoice_ready` | JSON |
| `biz_registry_summary` | POST (JSON) | `/rest/biz_registry_summary` | JSON |
| `biz_monthly_sales_estimate` | POST (JSON) | `/rest/biz_monthly_sales_estimate` | JSON |
| `web_page_diff_check` | POST (JSON) | `/rest/web_page_diff_check` | JSON |
| `jeonse_ratio_check` | POST (JSON) | `/rest/jeonse_ratio_check` | JSON |
| `biz_density_check` | POST (JSON) | `/rest/biz_density_check` | JSON |
| `vin_decode_check` | POST (JSON) | `/rest/vin_decode_check` | JSON |
| `tire_size_match` | POST (JSON) | `/rest/tire_size_match` | JSON |
| `webhook_signature_verify` | POST (JSON) | `/rest/webhook_signature_verify` | JSON |
| `business_doc_valid` | POST (JSON) | `/rest/business_doc_valid` | JSON |
| `doc_struct_ready` | POST (JSON) | `/rest/doc_struct_ready` | JSON |
| `doc_schema_extract` | POST (JSON) | `/rest/doc_schema_extract` | JSON |
| `contract_clause_extract` | POST (JSON) | `/rest/contract_clause_extract` | JSON |
| `text_translate` | POST (JSON) | `/rest/text_translate` | JSON |
| `text_embedding` | POST (JSON) | `/rest/text_embedding` | JSON |
| `apt_price_trend` | POST (JSON) | `/rest/apt_price_trend` | JSON |
| `seoul_poptime_report` | POST (JSON) | `/rest/seoul_poptime_report` | JSON |
| `seoul_pop_compare` | POST (JSON) | `/rest/seoul_pop_compare` | JSON |
| `seoul_pop_trend` | POST (JSON) | `/rest/seoul_pop_trend` | JSON |
| `geo_age_structure` | POST (JSON) | `/rest/geo_age_structure` | JSON |
| `geo_extinction_index` | POST (JSON) | `/rest/geo_extinction_index` | JSON |
| `seoul_subway_crowd_check` | POST (JSON) | `/rest/seoul_subway_crowd_check` | JSON |
| `seoul_pop_evening_check` | POST (JSON) | `/rest/seoul_pop_evening_check` | JSON |
| `biz_open_close_check` | POST (JSON) | `/rest/biz_open_close_check` | JSON |
| `biz_survival_check` | POST (JSON) | `/rest/biz_survival_check` | JSON |
| `biz_vacancy_check` | POST (JSON) | `/rest/biz_vacancy_check` | JSON |
| `biz_status_check` | POST (JSON) | `/rest/biz_status_check` | JSON |
| `biz_area_compare` | POST (JSON) | `/rest/biz_area_compare` | JSON |
| `biz_new_stores_check` | POST (JSON) | `/rest/biz_new_stores_check` | JSON |
| `toll_fare` | POST (JSON) | `/rest/toll_fare` | JSON |
| `charging_station` | POST (JSON) | `/rest/charging_station` | JSON |
| `corp_outline_lookup` | POST (JSON) | `/rest/corp_outline_lookup` | JSON |
| `biz_license_lookup` | POST (JSON) | `/rest/biz_license_lookup` | JSON |
| `bid_contract_lookup` | POST (JSON) | `/rest/bid_contract_lookup` | JSON |
| `ip_geo_basic` | POST (JSON) | `/rest/ip_geo_basic` | JSON |
| `ip_geo_detail` | POST (JSON) | `/rest/ip_geo_detail` | JSON |
| `ip_asn` | POST (JSON) | `/rest/ip_asn` | JSON |
| `ip_isp` | POST (JSON) | `/rest/ip_isp` | JSON |
| `ip_domain` | POST (JSON) | `/rest/ip_domain` | JSON |
| `ip_connection_type` | POST (JSON) | `/rest/ip_connection_type` | JSON |
| `ip_network` | POST (JSON) | `/rest/ip_network` | JSON |
| `ip_geo_confidence` | POST (JSON) | `/rest/ip_geo_confidence` | JSON |
| `ip_eu_check` | POST (JSON) | `/rest/ip_eu_check` | JSON |
| `ip_company` | POST (JSON) | `/rest/ip_company` | JSON |
| `ip_vpn_check` | POST (JSON) | `/rest/ip_vpn_check` | JSON |
| `ip_proxy_check` | POST (JSON) | `/rest/ip_proxy_check` | JSON |
| `ip_hosting_check` | POST (JSON) | `/rest/ip_hosting_check` | JSON |
| `ip_tor_check` | POST (JSON) | `/rest/ip_tor_check` | JSON |
| `ip_anonymous` | POST (JSON) | `/rest/ip_anonymous` | JSON |
| `ip_risk_score` | POST (JSON) | `/rest/ip_risk_score` | JSON |
| `ip_region_policy` | POST (JSON) | `/rest/ip_region_policy` | JSON |
| `ip_bot_likelihood` | POST (JSON) | `/rest/ip_bot_likelihood` | JSON |
| `ip_geo_batch` | POST (JSON) | `/rest/ip_geo_batch` | JSON |
| `image_quote` | POST (JSON) | `/rest/image-generation/quote` | JSON |
| `doc_struct` | POST (JSON) | `/rest/doc_struct` | JSON |
| `transfer1won` | POST | `/rest/transfer_1won` | JSON |
| `account_realname` | POST | `/rest/account_realname` | JSON |
| `bank_code` | POST | `/rest/bank_code` | JSON |
| `seomin_loan_products` | POST (JSON) | `/rest/seomin_loan_products` | JSON |
| `fund_products` | POST (JSON) | `/rest/fund_products` | JSON |
| `disclosure_info` | POST (JSON) | `/rest/disclosure_info` | JSON |
| `stock_issuance` | POST (JSON) | `/rest/stock_issuance` | JSON |
| `governance_disclosure` | POST (JSON) | `/rest/governance_disclosure` | JSON |
| `market_other_disclosure` | POST (JSON) | `/rest/market_other_disclosure` | JSON |
| `retirement_pension_products` | POST (JSON) | `/rest/retirement_pension_products` | JSON |
| `variable_insurance_products` | POST (JSON) | `/rest/variable_insurance_products` | JSON |
| `market_statistics` | POST (JSON) | `/rest/market_statistics` | JSON |
| `derivative_statistics` | POST (JSON) | `/rest/derivative_statistics` | JSON |
| `trade_fx_rate` | POST (JSON) | `/rest/trade_fx_rate` | JSON |
| `rent_loan_rate` | POST (JSON) | `/rest/rent_loan_rate` | JSON |
| `rent_loan_rate_by_segment` | POST (JSON) | `/rest/rent_loan_rate_by_segment` | JSON |
| `u_loan_rate` | POST (JSON) | `/rest/u_loan_rate` | JSON |
| `mortgage_sales_by_region` | POST (JSON) | `/rest/mortgage_sales_by_region` | JSON |
| `corp_financial_statements` | POST (JSON) | `/rest/corp_financial_statements` | JSON |
| `loan_interest_rate` | POST | `/rest/loan_interest_rate` | JSON |
| `intl_interest_rate` | POST | `/rest/intl_interest_rate` | JSON |
| `identi_card1` | POST | `/rest/identi_card/1` | JSON |
| `identi_card2` | POST | `/rest/identi_card/2` | JSON |
| `identi_card3` | POST | `/rest/identi_card/3` | JSON |
| `identi_card4` | POST | `/rest/identi_card/4` | JSON |
| `identi_card5` | POST | `/rest/identi_card/5` | JSON |
| `identi_card_image1` | POST | `/rest/identi_card_image/1` | JSON |
| `identi_card_image2` | POST | `/rest/identi_card_image/2` | JSON |
| `identi_card_image3` | POST | `/rest/identi_card_image/3` | JSON |
| `identi_card_image4` | POST | `/rest/identi_card_image/4` | JSON |
| `identi_card_image5` | POST | `/rest/identi_card_image/5` | JSON |
| `name_rrn_auth` | POST | `/rest/name_rrn_auth` | JSON |
| `payment_card_ocr` | POST | `/rest/payment_card_ocr` | JSON |
| `ocr_identi1` | POST | `/rest/ocr_identi1` | JSON |
| `ocr_identi2` | POST | `/rest/ocr_identi2` | JSON |
| `ocr_identi3` | POST | `/rest/ocr_identi3` | JSON |
| `ocr_identi4` | POST | `/rest/ocr_identi4` | JSON |
| `ocr_identi5` | POST | `/rest/ocr_identi5` | JSON |
| `land_rt_price` | POST | `/rest/land_rt_price` | JSON |
| `request_pccc` | POST | `/rest/req_pccc` | JSON |
| `get_car_flooding` | POST | `/rest/get_car_flooding` | JSON |
| `get_car_scrap` | POST | `/rest/get_car_scrap` | JSON |
| `vehicle_parts` | POST | `/rest/vehicle_parts` | JSON |
| `vehicle_part` | POST | `/rest/vehicle_part` | JSON |
| `vehicle_part_fit` | POST | `/rest/vehicle_part_fit` | JSON |
| `email_risk_batch` | POST (JSON) | `/rest/email_risk_batch` | JSON |
| `check_spam_number` | POST | `/rest/check_spam_number` | JSON |
| `info` | POST | `/rest/info` | JSON |
| `debarred_company` | POST | `/rest/debarred_company` | JSON |
| `land_info` | POST | `/rest/land_info` | JSON |
| `tax_cert_verify` | POST | `/rest/tax_cert_verify` | JSON |
| `tax_invoice_third_party_check` | POST | `/rest/tax_invoice_third_party_check` | JSON |
| `std_price_commercial` | POST | `/rest/std_price_commercial` | JSON |
| `building_std_value` | POST | `/rest/building_std_value` | JSON |
| `house_market_value` | POST | `/rest/house_market_value` | JSON |
| `property_trade_cases` | POST | `/rest/property_trade_cases` | JSON |
| `geo_site_score` | POST | `/rest/geo_site_score` | JSON |
| `geo_address_cleanup` | POST | `/rest/geo_address_cleanup` | JSON |
| `request_building_register` | POST | `/rest/req_building_register` | JSON |
| `request_cash_receipt_issue` | POST | `/rest/req_cash_receipt_issue` | JSON |
| `request_cash_receipt_cancel` | POST | `/rest/req_cash_receipt_cancel` | JSON |
| `request_cash_receipt_amend` | POST | `/rest/req_cash_receipt_amend` | JSON |
| `request_cash_receipt_list` | POST | `/rest/req_cash_receipt_list` | JSON |
| `request_income_by_payer` | POST | `/rest/req_income_by_payer` | JSON |
| `request_income_data_check` | POST | `/rest/req_income_data_check` | JSON |
| `request_tax_payment_history` | POST | `/rest/req_tax_payment_history` | JSON |
| `request_kb_account_list` | POST | `/rest/req_kb_account_list` | JSON |
| `request_kb_transaction_history` | POST | `/rest/req_kb_transaction_history` | JSON |
| `request_kb_biz_account_list` | POST | `/rest/req_kb_biz_account_list` | JSON |
| `request_kb_biz_transaction_history` | POST | `/rest/req_kb_biz_transaction_history` | JSON |
| `request_ibk_account_list` | POST | `/rest/req_ibk_account_list` | JSON |
| `request_ibk_transaction_history` | POST | `/rest/req_ibk_transaction_history` | JSON |
| `request_ibk_biz_account_list` | POST | `/rest/req_ibk_biz_account_list` | JSON |
| `request_ibk_biz_transaction_history` | POST | `/rest/req_ibk_biz_transaction_history` | JSON |
| `request_hana_account_list` | POST | `/rest/req_hana_account_list` | JSON |
| `request_hana_transaction_history` | POST | `/rest/req_hana_transaction_history` | JSON |
| `request_hana_biz_account_list` | POST | `/rest/req_hana_biz_account_list` | JSON |
| `request_hana_biz_transaction_history` | POST | `/rest/req_hana_biz_transaction_history` | JSON |
| `request_nh_account_list` | POST | `/rest/req_nh_account_list` | JSON |
| `request_nh_transaction_history` | POST | `/rest/req_nh_transaction_history` | JSON |
| `request_kb_account_detail` | POST | `/rest/req_kb_account_detail` | JSON |
| `request_kb_biz_account_detail` | POST | `/rest/req_kb_biz_account_detail` | JSON |
| `request_ibk_account_detail` | POST | `/rest/req_ibk_account_detail` | JSON |
| `request_ibk_biz_account_detail` | POST | `/rest/req_ibk_biz_account_detail` | JSON |
| `request_hana_account_detail` | POST | `/rest/req_hana_account_detail` | JSON |
| `request_hana_biz_account_detail` | POST | `/rest/req_hana_biz_account_detail` | JSON |
| `request_nh_account_detail` | POST | `/rest/req_nh_account_detail` | JSON |
| `request_kb_transfer_limit` | POST | `/rest/req_kb_transfer_limit` | JSON |
| `request_kb_biz_transfer_limit` | POST | `/rest/req_kb_biz_transfer_limit` | JSON |
| `request_ibk_transfer_limit` | POST | `/rest/req_ibk_transfer_limit` | JSON |
| `request_ibk_biz_transfer_limit` | POST | `/rest/req_ibk_biz_transfer_limit` | JSON |
| `request_hana_transfer_limit` | POST | `/rest/req_hana_transfer_limit` | JSON |
| `request_hana_biz_transfer_limit` | POST | `/rest/req_hana_biz_transfer_limit` | JSON |
| `request_nh_transfer_limit` | POST | `/rest/req_nh_transfer_limit` | JSON |
| `request_kb_passbook_copy` | POST | `/rest/req_kb_passbook_copy` | JSON |
| `request_kb_biz_passbook_copy` | POST | `/rest/req_kb_biz_passbook_copy` | JSON |
| `request_ibk_passbook_copy` | POST | `/rest/req_ibk_passbook_copy` | JSON |
| `request_ibk_biz_passbook_copy` | POST | `/rest/req_ibk_biz_passbook_copy` | JSON |
| `request_hana_passbook_copy` | POST | `/rest/req_hana_passbook_copy` | JSON |
| `request_hana_biz_passbook_copy` | POST | `/rest/req_hana_biz_passbook_copy` | JSON |
| `request_nh_passbook_copy` | POST | `/rest/req_nh_passbook_copy` | JSON |
| `request_kb_bank_bundle` | POST | `/rest/req_kb_bank_bundle` | JSON |
| `request_kb_biz_bank_bundle` | POST | `/rest/req_kb_biz_bank_bundle` | JSON |
| `request_ibk_bank_bundle` | POST | `/rest/req_ibk_bank_bundle` | JSON |
| `request_ibk_biz_bank_bundle` | POST | `/rest/req_ibk_biz_bank_bundle` | JSON |
| `request_hana_bank_bundle` | POST | `/rest/req_hana_bank_bundle` | JSON |
| `request_hana_biz_bank_bundle` | POST | `/rest/req_hana_biz_bank_bundle` | JSON |
| `request_shinhan_biz_account_list` | POST | `/rest/req_shinhan_biz_account_list` | JSON |
| `request_shinhan_biz_transaction_history` | POST | `/rest/req_shinhan_biz_transaction_history` | JSON |
| `request_shinhan_biz_account_detail` | POST | `/rest/req_shinhan_biz_account_detail` | JSON |
| `request_shinhan_biz_passbook_copy` | POST | `/rest/req_shinhan_biz_passbook_copy` | JSON |
| `request_shinhan_biz_bank_bundle` | POST | `/rest/req_shinhan_biz_bank_bundle` | JSON |
| `request_nh_bank_bundle` | POST | `/rest/req_nh_bank_bundle` | JSON |
| `request_shinhan_biz_transfer_limit` | POST | `/rest/req_shinhan_biz_transfer_limit` | JSON |
| `request_woori_biz_transfer_limit` | POST | `/rest/req_woori_biz_transfer_limit` | JSON |
| `request_nh_biz_transfer_limit` | POST | `/rest/req_nh_biz_transfer_limit` | JSON |
| `request_bccard_biz_card_limit` | POST | `/rest/req_bccard_biz_card_limit` | JSON |
| `request_shinhancard_biz_card_limit` | POST | `/rest/req_shinhancard_biz_card_limit` | JSON |
| `request_hanacard_biz_card_limit` | POST | `/rest/req_hanacard_biz_card_limit` | JSON |
| `request_hana_biz_card_limit` | POST | `/rest/req_hana_biz_card_limit` | JSON |
| `request_woori_biz_card_limit` | POST | `/rest/req_woori_biz_card_limit` | JSON |
| `request_shinhan_biz_card_limit` | POST | `/rest/req_shinhan_biz_card_limit` | JSON |
| `request_lottecard_biz_card_list` | POST | `/rest/req_lottecard_biz_card_list` | JSON |
| `request_lottecard_biz_transaction_history` | POST | `/rest/req_lottecard_biz_transaction_history` | JSON |
| `request_lottecard_biz_card_limit` | POST | `/rest/req_lottecard_biz_card_limit` | JSON |
| `request_samsungcard_biz_card_list` | POST | `/rest/req_samsungcard_biz_card_list` | JSON |
| `request_samsungcard_biz_transaction_history` | POST | `/rest/req_samsungcard_biz_transaction_history` | JSON |
| `request_samsungcard_biz_card_limit` | POST | `/rest/req_samsungcard_biz_card_limit` | JSON |
| `request_wooricard_biz_card_list` | POST | `/rest/req_wooricard_biz_card_list` | JSON |
| `request_wooricard_biz_transaction_history` | POST | `/rest/req_wooricard_biz_transaction_history` | JSON |
| `request_wooricard_biz_card_limit` | POST | `/rest/req_wooricard_biz_card_limit` | JSON |
| `request_nhcard_biz_card_list` | POST | `/rest/req_nhcard_biz_card_list` | JSON |
| `request_nhcard_biz_transaction_history` | POST | `/rest/req_nhcard_biz_transaction_history` | JSON |
| `request_nhcard_biz_card_limit` | POST | `/rest/req_nhcard_biz_card_limit` | JSON |
| `request_hyundaicard_biz_card_list` | POST | `/rest/req_hyundaicard_biz_card_list` | JSON |
| `request_hyundaicard_biz_transaction_history` | POST | `/rest/req_hyundaicard_biz_transaction_history` | JSON |
| `request_hyundaicard_biz_card_limit` | POST | `/rest/req_hyundaicard_biz_card_limit` | JSON |
| `request_woori_biz_account_list` | POST | `/rest/req_woori_biz_account_list` | JSON |
| `request_woori_biz_transaction_history` | POST | `/rest/req_woori_biz_transaction_history` | JSON |
| `request_woori_biz_account_detail` | POST | `/rest/req_woori_biz_account_detail` | JSON |
| `request_nh_biz_account_list` | POST | `/rest/req_nh_biz_account_list` | JSON |
| `request_nh_biz_transaction_history` | POST | `/rest/req_nh_biz_transaction_history` | JSON |
| `request_kbcard_biz_card_list` | POST | `/rest/req_kbcard_biz_card_list` | JSON |
| `request_kbcard_biz_card_limit` | POST | `/rest/req_kbcard_biz_card_limit` | JSON |
| `request_kbcard_biz_card_detail` | POST | `/rest/req_kbcard_biz_card_detail` | JSON |
| `request_kbcard_biz_transaction_history` | POST | `/rest/req_kbcard_biz_transaction_history` | JSON |
| `request_kbcard_biz_transaction_detail` | POST | `/rest/req_kbcard_biz_transaction_detail` | JSON |
| `request_kbcard_biz_statement` | POST | `/rest/req_kbcard_biz_statement` | JSON |
| `request_kbcard_biz_next_payment` | POST | `/rest/req_kbcard_biz_next_payment` | JSON |
| `request_kbcard_biz_overdue` | POST | `/rest/req_kbcard_biz_overdue` | JSON |
| `request_kbcard_biz_monthly_usage` | POST | `/rest/req_kbcard_biz_monthly_usage` | JSON |
| `request_kbcard_biz_slip_history` | POST | `/rest/req_kbcard_biz_slip_history` | JSON |
| `request_hanacard_biz_statement` | POST | `/rest/req_hanacard_biz_statement` | JSON |
| `request_hanacard_biz_next_payment` | POST | `/rest/req_hanacard_biz_next_payment` | JSON |
| `request_hanacard_biz_overdue` | POST | `/rest/req_hanacard_biz_overdue` | JSON |
| `request_hanacard_biz_monthly_usage` | POST | `/rest/req_hanacard_biz_monthly_usage` | JSON |
| `request_hanacard_biz_slip_history` | POST | `/rest/req_hanacard_biz_slip_history` | JSON |
| `request_shinhancard_biz_statement` | POST | `/rest/req_shinhancard_biz_statement` | JSON |
| `request_shinhancard_biz_next_payment` | POST | `/rest/req_shinhancard_biz_next_payment` | JSON |
| `request_shinhancard_biz_overdue` | POST | `/rest/req_shinhancard_biz_overdue` | JSON |
| `request_shinhancard_biz_monthly_usage` | POST | `/rest/req_shinhancard_biz_monthly_usage` | JSON |
| `request_shinhancard_biz_slip_history` | POST | `/rest/req_shinhancard_biz_slip_history` | JSON |
| `request_lottecard_biz_statement` | POST | `/rest/req_lottecard_biz_statement` | JSON |
| `request_lottecard_biz_next_payment` | POST | `/rest/req_lottecard_biz_next_payment` | JSON |
| `request_lottecard_biz_overdue` | POST | `/rest/req_lottecard_biz_overdue` | JSON |
| `request_lottecard_biz_monthly_usage` | POST | `/rest/req_lottecard_biz_monthly_usage` | JSON |
| `request_lottecard_biz_slip_history` | POST | `/rest/req_lottecard_biz_slip_history` | JSON |
| `request_wooricard_biz_statement` | POST | `/rest/req_wooricard_biz_statement` | JSON |
| `request_wooricard_biz_next_payment` | POST | `/rest/req_wooricard_biz_next_payment` | JSON |
| `request_wooricard_biz_overdue` | POST | `/rest/req_wooricard_biz_overdue` | JSON |
| `request_wooricard_biz_monthly_usage` | POST | `/rest/req_wooricard_biz_monthly_usage` | JSON |
| `request_wooricard_biz_slip_history` | POST | `/rest/req_wooricard_biz_slip_history` | JSON |
| `request_nhcard_biz_statement` | POST | `/rest/req_nhcard_biz_statement` | JSON |
| `request_nhcard_biz_next_payment` | POST | `/rest/req_nhcard_biz_next_payment` | JSON |
| `request_nhcard_biz_overdue` | POST | `/rest/req_nhcard_biz_overdue` | JSON |
| `request_nhcard_biz_monthly_usage` | POST | `/rest/req_nhcard_biz_monthly_usage` | JSON |
| `request_nhcard_biz_slip_history` | POST | `/rest/req_nhcard_biz_slip_history` | JSON |
| `request_hanacard_biz_transaction_detail` | POST | `/rest/req_hanacard_biz_transaction_detail` | JSON |
| `request_shinhancard_biz_transaction_detail` | POST | `/rest/req_shinhancard_biz_transaction_detail` | JSON |
| `request_lottecard_biz_transaction_detail` | POST | `/rest/req_lottecard_biz_transaction_detail` | JSON |
| `request_wooricard_biz_transaction_detail` | POST | `/rest/req_wooricard_biz_transaction_detail` | JSON |
| `request_nhcard_biz_transaction_detail` | POST | `/rest/req_nhcard_biz_transaction_detail` | JSON |
| `request_bccard_biz_transaction_detail` | POST | `/rest/req_bccard_biz_transaction_detail` | JSON |
| `request_wetax_history` | POST | `/rest/req_wetax_history` | JSON |
| `request_nh_biz_account_detail` | POST | `/rest/req_nh_biz_account_detail` | JSON |
| `request_nh_biz_passbook_copy` | POST | `/rest/req_nh_biz_passbook_copy` | JSON |
| `request_woori_biz_passbook_copy` | POST | `/rest/req_woori_biz_passbook_copy` | JSON |
| `request_nh_biz_foreign_account_list` | POST | `/rest/req_nh_biz_foreign_account_list` | JSON |
| `request_nh_biz_loan_account_list` | POST | `/rest/req_nh_biz_loan_account_list` | JSON |
| `request_woori_biz_foreign_account_list` | POST | `/rest/req_woori_biz_foreign_account_list` | JSON |
| `request_woori_biz_loan_account_list` | POST | `/rest/req_woori_biz_loan_account_list` | JSON |
| `request_nh_biz_bank_bundle` | POST | `/rest/req_nh_biz_bank_bundle` | JSON |
| `request_woori_biz_bank_bundle` | POST | `/rest/req_woori_biz_bank_bundle` | JSON |
| `request_bccard_biz_card_list` | POST | `/rest/req_bccard_biz_card_list` | JSON |
| `request_bccard_biz_transaction_history` | POST | `/rest/req_bccard_biz_transaction_history` | JSON |
| `request_shinhancard_biz_card_list` | POST | `/rest/req_shinhancard_biz_card_list` | JSON |
| `request_shinhancard_biz_transaction_history` | POST | `/rest/req_shinhancard_biz_transaction_history` | JSON |
| `request_pkg_corporate_loan_check` | POST (JSON) | `/rest/req_pkg_corporate_loan_check` | JSON |
| `request_pkg_phone_sale_check` | POST (JSON) | `/rest/req_pkg_phone_sale_check` | JSON |
| `request_pkg_phone_recycle_check` | POST (JSON) | `/rest/req_pkg_phone_recycle_check` | JSON |
| `request_pkg_rental_customer_check` | POST (JSON) | `/rest/req_pkg_rental_customer_check` | JSON |
| `request_pkg_rental_install_check` | POST (JSON) | `/rest/req_pkg_rental_install_check` | JSON |
| `request_pkg_seller_onboarding_check` | POST (JSON) | `/rest/req_pkg_seller_onboarding_check` | JSON |
| `request_pkg_rental_biz_check` | POST (JSON) | `/rest/req_pkg_rental_biz_check` | JSON |
| `scourt_case` | POST | `/rest/scourt_case` | JSON |
| `request_hana_biz_card_list` | POST | `/rest/req_hana_biz_card_list` | JSON |
| `request_hana_biz_card_transaction_history` | POST | `/rest/req_hana_biz_card_transaction_history` | JSON |
| `request_hanacard_biz_card_list` | POST | `/rest/req_hanacard_biz_card_list` | JSON |
| `request_hanacard_biz_transaction_history` | POST | `/rest/req_hanacard_biz_transaction_history` | JSON |
| `request_shinhan_biz_card_list` | POST | `/rest/req_shinhan_biz_card_list` | JSON |
| `request_shinhan_biz_card_transaction_history` | POST | `/rest/req_shinhan_biz_card_transaction_history` | JSON |
| `request_woori_biz_card_list` | POST | `/rest/req_woori_biz_card_list` | JSON |
| `request_ibk_biz_card_list` | POST | `/rest/req_ibk_biz_card_list` | JSON |
| `request_ibk_biz_card_limit` | POST | `/rest/req_ibk_biz_card_limit` | JSON |
| `request_ibk_biz_card_transaction_history` | POST | `/rest/req_ibk_biz_card_transaction_history` | JSON |
| `request_ibk_biz_card_transaction_detail` | POST | `/rest/req_ibk_biz_card_transaction_detail` | JSON |
| `request_ibk_biz_monthly_usage` | POST | `/rest/req_ibk_biz_monthly_usage` | JSON |
| `request_ibk_biz_next_payment` | POST | `/rest/req_ibk_biz_next_payment` | JSON |
| `request_ibk_biz_statement` | POST | `/rest/req_ibk_biz_statement` | JSON |
| `request_ibk_biz_overdue` | POST | `/rest/req_ibk_biz_overdue` | JSON |
| `request_ibk_biz_slip_history` | POST | `/rest/req_ibk_biz_slip_history` | JSON |
| `request_ibk_biz_transit_history` | POST | `/rest/req_ibk_biz_transit_history` | JSON |
| `request_local_tax_payment` | POST | `/rest/req_local_tax_payment` | JSON |
| `request_police_penalty` | POST | `/rest/req_police_penalty` | JSON |
| `request_mortgage_loan` | POST | `/rest/req_mortgage_loan` | JSON |
| `request_housing_refund_balance` | POST | `/rest/req_housing_refund_balance` | JSON |
| `request_housing_pension_balance` | POST | `/rest/req_housing_pension_balance` | JSON |
| `request_housing_loan_stage` | POST | `/rest/req_housing_loan_stage` | JSON |
| `request_mortgage_application` | POST | `/rest/req_mortgage_application` | JSON |
| `request_parking_fine_target` | POST | `/rest/req_parking_fine_target` | JSON |
| `request_confirm_verify` | POST | `/rest/req_confirm_verify` | JSON |
| `request_power_bill` | POST | `/rest/req_power_bill` | JSON |
| `request_military_service_cert` | POST | `/rest/req_military_service_cert` | JSON |
| `request_driver_career_cert` | POST | `/rest/req_driver_career_cert` | JSON |
| `request_local_tax_clearance_cert` | POST | `/rest/req_local_tax_clearance_cert` | JSON |
| `request_building_register_cho` | POST | `/rest/req_building_register_cho` | JSON |
| `request_land_register` | POST | `/rest/req_land_register` | JSON |
| `request_cadastral_map` | POST | `/rest/req_cadastral_map` | JSON |
| `request_forest_map` | POST | `/rest/req_forest_map` | JSON |
| `request_tax_return_pdf` | POST | `/rest/req_tax_return_pdf` | JSON |
| `request_business_sales` | POST | `/rest/req_business_sales` | JSON |
| `request_business_purchase` | POST | `/rest/req_business_purchase` | JSON |
| `request_etax_sales_list` | POST | `/rest/req_etax_sales_list` | JSON |
| `request_etax_purchase_list` | POST | `/rest/req_etax_purchase_list` | JSON |
| `request_etax_sales_summary` | POST | `/rest/req_etax_sales_summary` | JSON |
| `request_etax_purchase_summary` | POST | `/rest/req_etax_purchase_summary` | JSON |
| `request_etax_stats` | POST | `/rest/req_etax_stats` | JSON |
| `request_etax_client_list` | POST | `/rest/req_etax_client_list` | JSON |
| `request_etax_item_list` | POST | `/rest/req_etax_item_list` | JSON |
| `request_etax_issue` | POST | `/rest/req_etax_issue` | JSON |
| `request_etax_amend` | POST | `/rest/req_etax_amend` | JSON |
| `request_etax_status` | POST | `/rest/req_etax_status` | JSON |
| `request_vehicle_history` | POST | `/rest/req_vehicle_history` | JSON |
| `request_income_bundle` | POST | `/rest/req_income_bundle` | JSON |
| `request_tax_bundle` | POST | `/rest/req_tax_bundle` | JSON |
| `request_housing_bundle` | POST | `/rest/req_housing_bundle` | JSON |
| `request_license_bundle` | POST | `/rest/req_license_bundle` | JSON |
| `kras_report_jobs_create` | POST | `/rest/kras_report_jobs` | JSON |
| `kras_report_jobs_status` | POST | `/rest/kras_report_jobs/status` | JSON |
| `kras_report_jobs_pdf` | POST | `/rest/kras_report_jobs/pdf` | JSON 또는 파일 / JSON or file |
| `iros_monitor_register` | POST | `/rest/iros_monitor` | JSON |
| `iros_monitor_status` | POST | `/rest/iros_monitor/status` | JSON |
| `iros_monitor_changed` | POST | `/rest/iros_monitor/changed` | JSON |
| `iros_monitor_list` | POST | `/rest/iros_monitor/list` | JSON |
| `biz_search` | POST | `/rest/biz_search` | JSON |
| `reverse_ip` | POST | `/rest/reverse_ip` | JSON |
| `ip_history` | POST | `/rest/ip_history` | JSON |
| `url_html` | POST | `/rest/url_html` | JSON |
| `url_similarity` | POST | `/rest/url_similarity` | JSON |
| `google_lens_search` | POST | `/rest/google_lens_search` | JSON |
| `crawl_youtube` | POST | `/rest/crawl_youtube` | JSON |
| `url_to_markdown` | POST | `/rest/url_to_markdown` | JSON |
| `web_capture_extract` | POST | `/rest/web_capture_extract` | JSON |
| `stt` | POST | `/rest/stt` | JSON |
| `voice_change` | POST | `/rest/voice_change` | JSON 또는 파일 / JSON or file |
| `face_blur` | POST | `/rest/face_blur` | JSON 또는 파일 / JSON or file |
| `pdf_to_docx` | POST | `/rest/pdf_to_docx` | JSON 또는 파일 / JSON or file |
| `pdf_to_image` | POST | `/rest/pdf_to_image` | JSON 또는 파일 / JSON or file |
| `pdf_merge` | POST | `/rest/pdf_merge` | JSON 또는 파일 / JSON or file |
| `docx_to_pdf` | POST | `/rest/docx_to_pdf` | JSON 또는 파일 / JSON or file |
| `file_convert` | POST | `/rest/file_convert` | JSON 또는 파일 / JSON or file |
| `hwp_to_pdf` | POST | `/rest/hwp_to_pdf` | JSON 또는 파일 / JSON or file |
| `file_to_markdown` | POST | `/rest/file_to_markdown` | JSON |
| `file_convert_formats` | GET | `/rest/file_convert/formats` | JSON |
| `base64_to_image` | POST | `/rest/base64_to_image` | JSON 또는 파일 / JSON or file |
| `set_watermark` | POST | `/rest/set_watermark` | JSON 또는 파일 / JSON or file |
| `get_watermark` | POST | `/rest/get_watermark` | JSON |
| `draw_watermark_pdf` | POST | `/rest/draw_watermark_pdf` | JSON 또는 파일 / JSON or file |
| `draw_watermark_image` | POST | `/rest/draw_watermark_image` | JSON 또는 파일 / JSON or file |
| `remove_watermark_image` | POST | `/rest/remove_watermark_image` | JSON 또는 파일 / JSON or file |
| `remove_watermark_pdf` | POST | `/rest/remove_watermark_pdf` | JSON 또는 파일 / JSON or file |
| `remove_watermark_video` | POST | `/rest/remove_watermark_video` | JSON 또는 파일 / JSON or file |
| `nsfw_detection` | POST | `/rest/nsfw_detection` | JSON |
| `image_similarity` | POST | `/rest/image_similarity` | JSON |
| `video_to_mp3` | POST | `/rest/video_to_mp3` | JSON 또는 파일 / JSON or file |
| `extract_video_thumbnail` | POST | `/rest/extract_video_thumbnail` | JSON 또는 파일 / JSON or file |
| `word_cloud` | POST | `/rest/word_cloud` | JSON 또는 파일 / JSON or file |
| `face_detection` | POST | `/rest/face_detection` | JSON |
| `kyc_verify` | POST | `/rest/kyc_verify` | JSON |
| `llm_models` | POST | `/rest/llm/models` | JSON |
| `llm_chat` | POST | `/rest/llm/chat` | JSON |
| `image_batch_status` | GET | `/rest/image-generation/jobs/{job_id}` | JSON |
| `image_batch_result` | GET | `/rest/image-generation/jobs/{job_id}/images/{index}` | JSON 또는 파일 / JSON or file |
| `llm_sessions` | POST | `/rest/llm/sessions/create` | JSON |
| `text_pronunciation` | POST | `/rest/llm/text_pronunciation` | JSON |
