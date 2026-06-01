import streamlit as st
from openai import OpenAI

# 페이지 기본 설정
st.set_page_config(page_title="LLM Q&A App", page_icon="💡")

st.title("💡 LLM 질문 답변 웹 앱")

# 1. API Key를 입력받고 session_state에 저장
if 'api_key' not in st.session_state:
    st.session_state['api_key'] = ""

# st.text_input에 type="password"를 적용하여 안전하게 입력받음
api_key_input = st.text_input(
    "OpenAI API Key를 입력하세요:", 
    type="password", 
    value=st.session_state['api_key']
)

# 입력값이 변경되면 session_state 업데이트
if api_key_input:
    st.session_state['api_key'] = api_key_input

st.markdown("---")

# 2. @st.cache_data를 이용한 결과 캐싱
# 입력된 질문(question)과 API Key가 변하지 않으면 재실행 시 저장된 결과를 반환합니다.
@st.cache_data(show_spinner=False)
def get_llm_response(question, api_key):
    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo", # 필요에 따라 gpt-4 등으로 변경 가능
            messages=[
                {"role": "user", "content": question}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"API 호출 중 오류가 발생했습니다: {e}"

# 3. 사용자 질문 입력 및 LLM 응답 출력
question = st.text_area("LLM에게 물어볼 질문을 입력하세요:")

if st.button("답변 생성"):
    if not st.session_state['api_key']:
        st.warning("⚠️ 상단에 OpenAI API Key를 먼저 입력해 주세요.")
    elif not question.strip():
        st.warning("⚠️ 질문을 입력해 주세요.")
    else:
        with st.spinner("LLM이 답변을 생성하고 있습니다..."):
            # 캐싱된 함수 호출
            answer = get_llm_response(question, st.session_state['api_key'])
            st.success("답변 생성 완료!")
            st.write(answer)