# apick-api — APICK API Python client

**에이픽(APICK) 한국 데이터·AI API를 API 키 하나로 호출하는 Python 클라이언트** · **Zero-dependency Python client for the APICK API**

[![PyPI](https://img.shields.io/pypi/v/apick-api?color=%230a7cff)](https://pypi.org/project/apick-api/)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

사업자·신분증·OCR·계좌·택배·부동산·차량·웹 데이터(페이지 Markdown, 검색, 크롤, llms.txt, 딥 리서치) 등 332개 호출을 메서드로 제공합니다. 외부 패키지 없이 표준 라이브러리만 씁니다.
332 service methods, standard library only: business lookup, ID checks, OCR, parcel tracking, web data (page → Markdown, search, crawl, llms.txt, deep research) and more.

## 설치 / Install

```bash
pip install apick-api
```

## 빠른 시작 / Quick start

API 키는 [apick.app](https://apick.app) 가입 후 마이페이지에서 발급받습니다(가입 시 무료 포인트 제공).
Get an API key from your account page at [apick.app](https://apick.app) (free points on sign-up).

```bash
export APICK_API_KEY="<내_인증키>"
```

```python
from apick_api import ApickClient

client = ApickClient()                      # APICK_API_KEY 환경변수를 읽습니다 / reads APICK_API_KEY
result = client.business_details(biz_no="4398700761")
print(result.data)                          # 응답의 data / the response "data"
print(result.meta.cost)                     # 사용한 포인트 / points charged
```

요청 값 이름은 REST 파라미터 이름 그대로입니다. 파라미터와 응답은 [개발가이드](https://apick.app/dev_guide)에 있습니다. 모든 메서드 목록은 [SERVICES.md](SERVICES.md)입니다.
Parameter names are the REST parameter names; see the [developer guide](https://apick.app/dev_guide). All methods are listed in [SERVICES.md](SERVICES.md).

### 웹 데이터 / Web data

```python
page = client.web_scrape(url="https://example.com")            # 페이지 → Markdown
found = client.web_search(query="에이픽 API")                    # 검색
site = client.web_llmstxt(url="https://example.com")           # llms.txt 생성
answer = client.web_research(query="한국 사업자 조회 API 비교")   # 근거 링크가 달린 종합 답변
```

Firecrawl·Jina Reader 호환 주소도 같은 방식으로 호출합니다 / Firecrawl- and Jina-compatible endpoints work the same way: `firecrawl_llmstxt`, `jina_reader_post`, `jina_deep_search`.

### 값을 딕셔너리로, 파일 보내기 / Dict params and files

```python
client.call("ocr", {"image": open("card.jpg", "rb").read()})   # bytes → 파일 항목 / bytes become a file part
client.call("web_scrape", {"url": "https://example.com"}, idempotency_key="job-001")
```

`params` 딕셔너리에 `timeout`·`idempotency_key` 같은 이름의 REST 필드를 넣어도 충돌하지 않습니다(키워드 인자는 클라이언트 옵션입니다).
Put REST fields whose names clash with client options (`timeout`, `idempotency_key`) in the `params` dict.

### 파일 결과, 작업 경로 / Binary results and job paths

```python
pdf = client.court_auction_job_file(job_id="...")   # 파일을 돌려주는 메서드는 ApickBinaryResult 를 반환 / file methods return ApickBinaryResult
pdf.save("result.pdf")                              # content, content_type, filename, meta
```

### 경매 물건 권리분석 / Court auction rights analysis

```python
import time

# 비동기: 요청 → job_id → 결과(준비 중이면 HTTP 202·0P, 같은 작업 재조회 0P)
job = client.court_auction_total_ai_request(court="수원지방법원", case_no="2024타경50731", item_no=1, idempotency_key="my-order-0001")
res = client.court_auction_total_ai_result(job_id=job.data["job_id"])
while res.data.get("status") in ("waiting", "analyzing"):
    time.sleep(30)
    res = client.court_auction_total_ai_result(job_id=job.data["job_id"])

# 동기: 서버가 요청·결과를 이어 부르며 최대 9분 기다립니다(넘으면 202 와 job_id)
done = client.court_auction_total_ai(court="수원지방법원", case_no="2024타경50731", item_no=1)
```

등기부를 이미 받았다면 `court_auction_rights_ai_request` · `court_auction_rights_ai_result` · `court_auction_rights_ai` 에 `registry_job_ids` 또는 `documents` 를 넣습니다(등기 수수료 없음). 형식을 고르는 상품(`registry_realestate_ai` 등)은 PDF 를 고르면 `ApickBinaryResult`, JSON 이면 `ApickResult` 를 돌려줍니다.
If you already have the registry documents, use the `court_auction_rights_ai_*` methods. Products with a selectable format return `ApickBinaryResult` for files and `ApickResult` for JSON.

`request()` 는 `/rest/` 아래 경로만 허용합니다 / `request()` only accepts `/rest/...` paths.

## 오류 / Errors

실패하면 `ApickApiError` 를 던집니다 / Failures raise `ApickApiError`:

| 속성 / attribute | 뜻 / meaning |
| --- | --- |
| `status` | HTTP 상태 코드(네트워크 오류는 0) |
| `code` | `APICK_AUTH_ERROR`(401), `APICK_API_ERROR`, `APICK_TIMEOUT`, `APICK_NETWORK_ERROR`, `APICK_INVALID_RESPONSE`, `APICK_PDF_PREPARING` |
| `service_code` | 서비스가 돌려준 오류 코드 / service error code |
| `retry_after` | 다시 시도할 때까지의 초 / seconds before retrying |

```python
from apick_api import ApickApiError
try:
    client.business_details(biz_no="0000000000")
except ApickApiError as error:
    print(error.status, error.code, error.service_code, error)
```

## 보안 / Security

- 키는 인자 또는 `APICK_API_KEY` 환경변수로만 받고, 오류 메시지·`repr` 에 남기지 않습니다. / The key is never included in errors or `repr`.
- 리디렉션을 따라가지 않으며, `https` 만 허용합니다(시험용 루프백 제외). / Redirects are not followed; only `https` is allowed (loopback for tests).
- 취약점 제보: [SECURITY.md](SECURITY.md)

## FAQ

**키가 없으면? / No key?** 객체를 만들 때 `ValueError` 가 납니다. [apick.app](https://apick.app) 에서 발급받으세요.
**허용 IP 제한이 있나요? / IP allow-list?** 마이페이지의 허용 IP가 비어 있으면 제한 없이 호출됩니다.
**MCP 로 쓰려면? / Use it as MCP?** [apick-mcp](https://github.com/lead788/apick-mcp-python) (`uvx apick-mcp`).
**Node.js 는? / Node.js?** [apick-api (npm)](https://www.npmjs.com/package/apick-api).

## 라이선스 / License

MIT
