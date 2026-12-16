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
| `court_auction_appraisal` | POST | `/rest/court_auction_appraisal` | JSON |
| `court_auction_appraisal_status` | POST | `/rest/court_auction_appraisal/status` | JSON |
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
| `request_driving_license_valid` | POST | `/rest/req_driving_license_valid` | JSON |
| `request_gov24_bundle` | POST | `/rest/req_gov24_bundle` | JSON |
| `request_hometax_bundle` | POST | `/rest/req_hometax_bundle` | JSON |
| `request_hometax_biz_bundle` | POST | `/rest/req_hometax_biz_bundle` | JSON |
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
