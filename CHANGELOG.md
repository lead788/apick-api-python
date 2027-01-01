# Changelog

## 1.2.2 (2027-01-01)

- 금융 지표 상품 16개를 추가하고 폐지된 암호화폐 시세·주유소 가격 조회를 뺐습니다(총 756개).
- Added 16 financial indicator services and removed retired crypto market and fuel price calls (756 total).

## 1.2.1 (2026-12-31)

- 이미지 일괄 생성의 상태·결과 조회를 추가했습니다(총 733개).
- 경로에 작업 번호가 들어가는 호출(경매 작업 조회·파일, 이미지 일괄 생성)이 올바른 주소로 나가도록 고쳤습니다.
- Added image batch status/result calls and fixed path parameters for job lookups.

## 1.2.0 (2026-12-31)

- 호출 메서드를 최신 상품 목록으로 늘렸습니다(총 731개): 사업자·상권 분석, 은행·법인카드, 차량·부동산 점검, IP·위협 조회, 문서 변환, 통계 조회 등.
- Service methods now cover the latest product list (731 total).

## 1.1.0 (2026-12-16)

- 호출 메서드를 217개에서 332개로 늘렸습니다. 경매 물건 권리분석 묶음(`court_auction_rights_ai_*`·`court_auction_total_ai_*`, 요청·결과·동기), 기업 공시 분석(`dart_financial_trend`·`dart_ownership`·`dart_company_report`), 등기부 AI 권리분석(`registry_ai_analysis`·`registry_realestate_ai`), 법원 경매 분석·감정평가서, 조건별 사업자 검색, 가족관계·건강보험·국민연금 증명 접수, 점검 묶음 상품 등을 더했습니다.
- 출력 `auto` 를 지원합니다. 형식을 고르는 상품은 파일이면 `ApickBinaryResult`, JSON 이면 `ApickResult` 를 돌려줍니다(`request(..., output="auto")` 도 가능).
- Added 115 service methods (332 total), including the court auction rights analysis bundle, company disclosure analysis and registry AI analysis, and the `auto` output mode.

## 1.0.0

- 최초 공개. 의존성 없는 Python 클라이언트: 217개 호출 메서드, `call`·`request`, 파일(바이너리) 결과, 오류 클래스, 키 가림.
- Initial release: zero-dependency Python client with 217 service methods, `call`/`request`, binary results, typed errors and key redaction.
