import streamlit as st
import requests

# 1. 设置网页标题 (必须放在第一行非注释代码)
st.set_page_config(page_title="我的专属AI助手", page_icon="🤖")

# --- 后端逻辑 (智谱AI) ---
class ZhipuClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.api_url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

    def ask(self, question):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "glm-4-flash",
            "messages": [{"role": "user", "content": question}],
            "stream": False
        }
        try:
            response = requests.post(self.api_url, headers=headers, json=payload)
            if response.status_code == 200:
                return response.json()['choices'][0]['message']['content']
            else:
                return f"❌ API 报错: {response.status_code} - {response.text}"
        except Exception as e:
            return f"❌ 网络错误: {e}"

# --- 前端界面 ---
st.title("🤖 你的专属 AI 助手")

# 侧边栏
with st.sidebar:
    st.header("⚙️ 设置")
    # 这里填入你的智谱 Key
    user_api_key = st.text_input("请输入智谱 API Key", type="password")
    st.markdown("[👉 去这里申请 Key](https://open.bigmodel.cn/)")

st.write("我是由 **Python + Streamlit** 构建的智能助手，问我任何问题吧！")

# 这里的 user_input 是输入框，定义了变量，就不会报错了！
prompt = st.text_area("你的问题：", height=100, placeholder="比如：帮我写一个请假条...")

if st.button("🚀 发送给 AI"):
    if not user_api_key:
        st.error("请先在左侧侧边栏填入 API Key 哦！")
    elif not prompt:
        st.warning("你好像还没写问题呢？")
    else:
        with st.spinner("AI 正在疯狂思考中..."):
            bot = ZhipuClient(user_api_key)
            reply = bot.ask(prompt)
            st.success("回答完成！")
            st.markdown("### 💬 AI 的回复：")
            st.write(reply)