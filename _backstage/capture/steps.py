P="import pandas as pd\n\n표 = pd.read_csv('물가.csv')\n"
NB={
'pandas-load':[P+"표","표.shape","표.info()"],
'pandas-pick':[P+"표[['품목', '가격']].head()","표[표['품목'] == '사과']","표.sort_values('가격', ascending=False).head(3)"],
'pandas-null':[P+"표[표['품목'] == '배추']","표.isna().sum()","배추 = 표[표['품목'] == '배추']['가격']\n\nprint('빈칸 빼고 평균:', 배추.mean())\nprint('0으로 채운 평균:', 배추.fillna(0).mean())","표.dropna()"],
'chart':[P+"import matplotlib.pyplot as plt\n\n배추 = 표[표['품목'] == '배추'].groupby('날짜')['가격'].mean()\n배추.plot(marker='o', title='배추 평균 가격')\nplt.show()","import koreanize_matplotlib   # 한글 글꼴 설정\n\n배추.plot(marker='o', title='배추 평균 가격')\nplt.show()","ax = 배추.plot(marker='o', color='crimson', figsize=(7, 4))\nax.set_title('배추 한 포기, 사흘 새 16% 상승')\nax.set_ylabel('가격(원)')\nax.set_ylim(0, 6000)\nax.text(0, 300, '자료: 연습용 가상 데이터')\nplt.show()"],
'sql':[P+"import sqlite3\n\n연결 = sqlite3.connect(':memory:')          # 연습용 데이터베이스\n표.to_sql('물가', 연결, index=False)       # 표 넣기\npd.read_sql('SELECT * FROM 물가 LIMIT 3', 연결)","pd.read_sql('''\nSELECT 날짜, 시장, 가격\nFROM 물가\nWHERE 품목 = '배추'\nORDER BY 가격 DESC\n''', 연결)","pd.read_sql('''\nSELECT 품목, COUNT(가격) AS 조사수, AVG(가격) AS 평균\nFROM 물가\nGROUP BY 품목\n''', 연결)"]}
H='''<h1>우리 동네 물가 소식</h1>
<p>배추 한 포기 가격이 사흘 새 올랐습니다.</p>
<ul>
  <li>월요일 4,350원</li>
  <li>수요일 5,050원</li>
</ul>'''
HI=H+'\n<img src="market.svg" alt="시장 그림" width="260">\n<a href="https://www.data.go.kr">자료 출처 보기</a>'
C1='body { font-family: "맑은 고딕", sans-serif; }\nh1   { color: crimson; }'
C2=C1+'\nbody { max-width: 420px; margin: 30px auto; }\nli   { background: #fff3d6; margin: 8px; padding: 12px;\n       border-radius: 12px; }'
J='''<button id="btn">가격 보기</button>
<p id="answer"></p>

<script>
  btn.onclick = () => {
    answer.textContent = '배추 한 포기 5,050원'
  }
</script>'''
J2='''<input id="n" type="number" value="3"> 포기
<button id="btn">계산하기</button>
<p id="answer"></p>

<script>
  btn.onclick = () => {
    answer.textContent = '모두 ' + (n.value * 5050).toLocaleString() + '원'
  }
</script>'''
API='''from fastapi import FastAPI

app = FastAPI(title="물가 API")
물가 = {"배추": 5050, "사과": 2700}

@app.get("/price/{item}")
def price(item: str):
    return {"품목": item, "가격": 물가.get(item)}'''
ST='''import pandas as pd
import streamlit as st

표 = pd.read_csv('물가.csv')

st.title('우리 동네 물가 화면')
품목 = st.selectbox('품목 고르기', ['배추', '사과'])
고른표 = 표[표['품목'] == 품목].dropna()

st.metric('평균 가격', f"{고른표['가격'].mean():,.0f}원")
st.bar_chart(고른표.groupby('날짜')['가격'].mean())
st.dataframe(고른표, hide_index=True)'''
