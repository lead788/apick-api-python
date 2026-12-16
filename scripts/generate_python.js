// data/services.json → src/apick_api/_services.py 를 만든다.
'use strict';
const fs = require('fs');
const path = require('path');

const services = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'data', 'services.json'), 'utf8'));
const py = function (text) { return JSON.stringify(text); };

let out = '"""자동 생성 파일 — 직접 고치지 마세요. scripts/generate_python.js 가 data/services.json 에서 만듭니다.\n\nGenerated file; do not edit. Built from data/services.json by scripts/generate_python.js.\n"""\n\n';
out += 'from typing import Any, Dict, Mapping, Optional, Union\n\nfrom .results import ApickBinaryResult, ApickResult\n\n';
out += '# 호출 정의: 이름 → 경로·방식·출력 / call definitions: name -> endpoint, method, output\nSERVICES: Dict[str, Dict[str, Any]] = {\n';
services.forEach(function (s) {
	out += '    ' + py(s.name) + ': {"endpoint": ' + py(s.endpoint) + ', "method": ' + py(s.method) + ', "json": ' + (s.json ? 'True' : 'False') + ', "output": ' + py(s.output) + ', "timeout": ' + (s.timeoutMs / 1000) + ', "filename": ' + (s.filename ? py(s.filename) : 'None') + '},\n';
});
out += '}\n\n\nclass ServiceMethods:\n    """서비스별 메서드 모음 / One method per service. 각 메서드는 ``call`` 의 단축입니다."""\n\n';
out += '    def call(self, service: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> Any:  # pragma: no cover - 하위 클래스가 구현\n        raise NotImplementedError\n';
services.forEach(function (s) {
	const ret = s.output === 'binary' ? 'ApickBinaryResult' : (s.output === 'auto' ? 'Union[ApickResult, ApickBinaryResult]' : 'ApickResult');
	out += '\n    def ' + s.name + '(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, timeout: Optional[float] = None, **fields: Any) -> ' + ret + ':\n';
	out += '        """' + s.method + ' ' + s.endpoint + '"""\n';
	out += '        return self.call(' + py(s.name) + ', params, idempotency_key=idempotency_key, timeout=timeout, **fields)\n';
});
fs.writeFileSync(path.join(__dirname, '..', 'src', 'apick_api', '_services.py'), out);
console.log('methods', services.length);

// 호출 목록 문서(SERVICES.md)
let doc = '# 호출 목록 / Service list\n\n자동 생성 파일입니다(`scripts/generate_python.js`). 요청 값 이름과 응답은 [에이픽 개발가이드](https://apick.app/dev_guide)를 보세요.\nGenerated file. See the [APICK developer guide](https://apick.app/dev_guide) for parameters and responses.\n\n';
doc += '| Python 메서드 / method | 방식 / HTTP | 경로 / path | 출력 / output |\n| --- | --- | --- | --- |\n';
services.forEach(function (s) {
	doc += '| `' + s.name + '` | ' + s.method + (s.json ? ' (JSON)' : '') + ' | `' + s.endpoint + '` | ' + (s.output === 'binary' ? '파일 / file' : (s.output === 'auto' ? 'JSON 또는 파일 / JSON or file' : 'JSON')) + ' |\n';
});
fs.writeFileSync(path.join(__dirname, '..', 'SERVICES.md'), doc);
