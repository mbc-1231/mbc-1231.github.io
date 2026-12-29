# backstage

수업 준비실 (비공개)

- `site/`: 학생용 웹페이지 원본. 여기서 수정한 뒤 `mbc-1231.github.io`에 완성본만 반영
- 강사용 메모, 초안, 정답지는 `site/` 밖에 보관
- 새 수업 추가 시 `site/index.html` 목록에 추가하고 `build.py`로 검색 목록과 PDF 갱신
- 외부 링크는 새 탭으로 열기 (`target="_blank" rel="noopener"`)
- 학생 이름, 연락처, 평가표, API 키는 올리지 않기
- `make_units.py`: 80일 흐름과 조각 내용. 실행하면 `site/units`와 강사용 점검표 `review`를 새로 만듦
- `capture/`: 실습 코드를 실제로 실행해 스크린샷을 찍는 프로그램

- 도구 실습: `make_tools.py`의 LS를 고치고 실행 → `site/tools/index.html`. 디자인은 `site/round.css`, 그다음 `build.py`
