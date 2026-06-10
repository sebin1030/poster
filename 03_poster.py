import os
from openai import OpenAI
import base64
import streamlit as st

os.environ["OPENAI_API_KEY"] = st.secrets["OPENAI_API_KEY"]

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
)

st.title("🎁 제품 홍보 포스터 생성기")
keyword = st.text_input("키워드를 입력하세요.")

if st.button("🔥생성하기🔥"):
    with st.spinner('생성 중🔥'):
        response =  client.responses.create(
                    model="gpt-4.1-mini",
                    instructions="입력 받은 키워드에 대한 150자 이내의 솔깃한 제품 홍보 문구를 작성해 줘.",
                    input=keyword
                    )
        
        result = response.output_text
        st.write(result)

    with st.spinner("포스터 이미지 생성 중...🔥"):
        image_response = client.images.generate(
                model="gpt-image-2",
                prompt=keyword,
                quality="high",
                n=1
                )
        
        img_b64 = image_response.data[0].b64_json
        img_bytes = base64.b64decode(img_b64)
        
        st.image(img_bytes)
