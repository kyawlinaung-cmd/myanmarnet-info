import streamlit as st
import google.generativeai as genai

# ၁။ Website Header
st.set_page_config(page_title="Myanmar Net AI Assistant", page_icon="🌐")
st.title("🌐 Myanmar Net Info Center")

# ၂။ API Key ထည့်သွင်းခြင်း
API_KEY = "AIzaSyAJQD0SnjdCJrVO_d8PPhTPiIBIn81NKwY"
genai.configure(api_key=API_KEY)

# ၃။ 404 Error ကို ဖြေရှင်းရန် Model ကို အလိုအလျောက် ရှာဖွေခြင်း
@st.cache_resource
def get_working_model():
    available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
    # သင့် List ထဲတွင် အဆင်ပြေဆုံး Model ကို ဦးစားပေးရွေးချယ်ခြင်း
    if "models/gemini-1.5-flash" in available_models:
        return genai.GenerativeModel("gemini-1.5-flash")
    elif "models/gemini-flash-latest" in available_models:
        return genai.GenerativeModel("gemini-flash-latest")
    elif "models/gemini-2.0-flash" in available_models:
        return genai.GenerativeModel("gemini-2.0-flash")
    else:
        # စာရင်းထဲရှိ ပထမဆုံးရနိုင်သော model ကို ယူခြင်း
        return genai.GenerativeModel(available_models[0].replace("models/", ""))

try:
    model = get_working_model()
except Exception as e:
    st.error(f"Model ချိတ်ဆက်မှု အခက်အခဲရှိနေပါသည်: {e}")

# Chat History သိမ်းဆည်းရန်
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ၄။ မေးခွန်း လက်ခံခြင်း
if prompt := st.chat_input("မင်္ဂလာပါ၊ ဘာများ သိလိုပါသလဲ?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # ၅။ AI အဖြေ ထုတ်ပေးခြင်း
    try:
        context = (
            "မင်းက Myanmar Net ရဲ့ AI Assistant ဖြစ်ပါတယ်။ ယဉ်ကျေးစွာ ဖြေပေးပါ။ "
            "Call Center ဖုန်း: 09765338440"
        )
        response = model.generate_content(f"{context}\n\nUser: {prompt}")
        
        with st.chat_message("assistant"):
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})

    except Exception as e:
        st.error(f"Error: {str(e)}")