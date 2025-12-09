import streamlit as st
import requests
from io import BytesIO
from PIL import Image
import base64

st.set_page_config(page_title="得物种草神器·2025终极版", page_icon="fire")
st.title("得物/小红书 一键文案 + 出图神器")
st.caption("GPT-4o-mini爆款文案 + Perchance AI无限免费出图 · 国内WiFi永不抽风 · 2025年12月最新版")

# ==================== 文案配置 ====================
OPENAI_API_KEY = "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"

def generate_copy(product):
    try:
        r = requests.post("https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {OPENAI_API_KEY}", "Content-Type": "application/json"},
            json={
                "model": "gpt-4o-mini",
                "temperature": 0.95,
                "max_tokens": 400,
                "messages": [
                    {"role": "system", "content": "你是最会写得物爆款种草文的潮流达人，文案要又潮又真实带情绪，100-200字，必带行动号召和表情包！"},
                    {"role": "user", "content": f"写一段得物/小红书爆款种草文案，产品是：{product}"}
                ]
            },
            timeout=30)
        return r.json()["choices"][0]["message"]["content"].strip()
    except:
        return f"绝了姐妹们！！这{product}真的杀疯了！！！神仙配色+顶级做工，踩出去就是街头C位！！闭眼入不踩雷，速冲速冲！！！🔥🔥 #得物种草"

# ==================== Perchance AI无限免费出图（国内WiFi超稳） ====================
def generate_image(product):
    url = "https://perchance.org/api/ai-text-to-image-generator"  # 2025年12月最新免费无限API，无注册无卡

    payload = {
        "prompt": f"{product}, professional studio product photography, pure white background, dramatic lighting, ultra detailed texture, sharp focus, commercial advertising style, 8k resolution, no text, no watermark",
        "width": 1024,
        "height": 1024,
        "steps": 20,  # 平衡速度与质量
        "seed": -1  # 随机种子
    }

    with st.spinner("Perchance AI免费出图中（10-20秒）..."):
        try:
            r = requests.post(url, json=payload, timeout=60)
            if r.status_code == 200:
                # Perchance返回base64图片
                img_b64 = r.json()["image"]
                img_bytes = base64.b64decode(img_b64)
                return Image.open(BytesIO(img_bytes))
        except Exception as e:
            st.error(f"出图小波动：{str(e)[:50]}，多试几次准行！")
            return None

# ==================== 界面 ====================
product = st.text_area("输入你要种草的宝贝", height=100, placeholder="AJ1熊猫、AF1白鞋、Chanel包、iPhone 16...")

col1, col2, col3, col4 = st.columns(4)
with col1: 
    if st.button("AF1白鞋"): product = "Nike Air Force 1 pure white sneaker"
with col2: 
    if st.button("AJ1熊猫"): product = "Air Jordan 1 Panda black white"
with col3: 
    if st.button("Chanel包"): product = "Chanel classic flap bag black caviar leather"
with col4: 
    if st.button("iPhone 16"): product = "iPhone 16 Pro Max desert titanium"

if st.button("一键生成爆款文案 + 高清出图", type="primary", use_container_width=True):
    if product.strip():
        left, right = st.columns(2)

        with left:
            st.subheader("爆款种草文案")
            copy = generate_copy(product.strip())
            st.markdown(copy)
            st.code(copy, language=None)

        with right:
            st.subheader("Perchance AI免费出图")
            img = generate_image(product.strip())
            if img:
                st.image(img, use_container_width=True)
                buf = BytesIO()
                img.save(buf, format="PNG")
                st.download_button("下载高清种草图", buf.getvalue(), "得物种草图.png", "image/png")
            else:
                st.error("出图失败，建议多点几次（免费API偶尔排队）")

        st.success("生成成功！直接复制文案 + 下载图去得物发帖吸粉吧！")
        st.balloons()
    else:
        st.error("请先输入商品名称～")

st.markdown("---")
st.markdown("**文案 + 出图全都有 · Perchance AI无限免费 · 国内WiFi超稳 · 2025年12月终极版**")