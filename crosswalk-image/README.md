# 그림 인형이 건너는 건널목

보행속도를 숫자로 넣으면 그 속도의 걸음으로 건널목을 건너는 화면

**배포 링크: https://mbc-1231.github.io/crosswalk-image/**

[![건널목 화면](images/preview.png)](https://mbc-1231.github.io/crosswalk-image/)

## 할 수 있는 것

- 보행속도(m/s), 보행자, 녹색 신호 시간, 건널목 길이 변경
- 건너는 시간과 신호 시간 비교, 못 건넌 거리 표시
- 지금 장면을 그림으로 저장, [PDF 자료](crosswalk-image.pdf) 받기

## 이미지 파일

| 파일 | 내용 |
|---|---|
| [background.png](images/background.png) | 배경 원본 |
| [elder.png](images/elder.png) | 고령 보행자 걷는 동작 4장 원본 |
| [walker-user.png](images/walker-user.png) | 보행보조기 이용자 걷는 동작 4장 원본 |
| [parts](images/parts) | 화면에서 움직이도록 나눈 몸, 팔, 다리, 신발 조각과 빨간불 그림 |

일반 보행자는 그림 파일 없이 코드로 만든 3D 인형

## 만든 도구

- 코드와 일반 보행자: Claude
- 3D 라이브러리: Three.js (MIT 라이선스)
- 배경, 고령 보행자, 보행보조기 이용자: 제공받은 이미지

## 다른 버전

- [보행속도로 건너는 건널목](https://mbc-1231.github.io/crosswalk/): 사람과 거리까지 모두 코드로 만든 3D 버전
