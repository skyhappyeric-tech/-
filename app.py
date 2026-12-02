import streamlit as st

st.set_page_config(page_title="B 同學訂單追蹤與售後系統", page_icon="📦")

st.title("📦 B 同學訂單追蹤與售後系統")
st.divider()

# 1. 會員登入區
user_id = st.text_input("請輸入會員帳號 (預設測試帳號 user01)", value="user01")
if user_id == "user01":
    st.success(f"登入成功！歡迎回來，{user_id}")
elif user_id:
    st.info("以訪客身分繼續查詢...")

# 2. 訂單查詢區
st.subheader("🔍 訂單物流查詢")
st.caption("目前可查詢的訂單編號：A101、A102、A103")
order_id = st.text_input("請輸入您要追蹤的訂單編號", placeholder="例如：A101").strip().upper()

if order_id:
    if order_id == "A101":
        item_name = "藍牙降噪耳機"
        pickup_type = "超商取貨（7-11 霧峰門市）"
        status = "已送達指定超商，請於 7 日內憑證件取貨"
        recommend = "耳機保護套、Type-C 快充線"
    elif order_id == "A102":
        item_name = "人體工學辦公椅"
        pickup_type = "宅配到府（台中市霧峰區柳豐路）"
        status = "快速到貨物流車配送中，預計今日 18:00 前送達"
        recommend = "記憶棉腰靠墊、防滑地墊"
    elif order_id == "A103":
        item_name = "膠原蛋白美妍飲"
        pickup_type = "超商取貨（全家 亞大店）"
        status = "賣家已出貨，商品正送往物流中心"
        recommend = "玻尿酸保濕面膜、葉黃素膠囊"
    else:
        item_name = "查無資料"
        pickup_type = "無"
        status = "查無此訂單編號，請確認後重新查詢"
        recommend = "全站熱銷排行榜商品"

    # 顯示物流資訊卡片
    st.markdown("### 📋 訂單物流資訊")
    if item_name != "查無資料":
        st.write(f"**訂單編號：** {order_id}")
        st.write(f"**購買商品：** {item_name}")
        st.write(f"**取貨分類：** {pickup_type}")
        st.info(f"**目前狀態：** {status}")

        st.success(f"💡 **【個人化推薦】** 買過此商品的人也喜歡：{recommend}")
        st.warning("🔥 **【限時優惠通知】** 今晚 20:00~22:00 全站快速到貨滿千折百！")

        st.divider()

        # 3. 第三方支付保障確認
        st.subheader("💳 第三方支付保障確認")
        confirm = st.radio(
            "您是否已收到商品並確認外觀功能無誤？",
            ("1. 確認無誤，同意撥款", "2. 尚未收到或有問題")
        )
        if st.button("送出驗收狀態"):
            if confirm.startswith("1"):
                st.success("系統已通知第三方支付平台，將款項正式撥付給賣家！")
            else:
                st.warning("款項將繼續由第三方支付平台暫時保管，保障您的消費權益。")

        st.divider()

        # 4. 售後服務與評價中心
        st.subheader("🛠️ 售後服務與評價中心")
        service = st.selectbox(
            "請選擇您需要的服務項目",
            [
                "1. 申請退換貨機制",
                "2. 聯絡線上客服人員",
                "3. 填寫買家星等評價",
                "4. 結束離開"
            ]
        )

        if service.startswith("1"):
            reason = st.text_input("請輸入退換貨原因 (例如：尺寸不合 / 商品破損)")
            if st.button("送出退換貨申請") and reason:
                st.success(f"已受理您的退換貨申請（原因：{reason}），物流將於明日到府收件。")
        elif service.startswith("2"):
            question = st.text_area("請簡述您的問題，將為您轉接專人")
            if st.button("送出客服問題") and question:
                st.info(f"已收到您的問題『{question}』，正在為您轉接線上客服人員...")
        elif service.startswith("3"):
            stars = st.slider("請給予本次快速到貨服務評價 (1~5 顆星)", 1, 5, 5)
            if st.button("送出評價"):
                st.success(f"感謝您的回饋！您已成功送出 {stars} 顆星的買家評價。")
        else:
            st.write("感謝使用 B 同學訂單系統，祝您順心！")
    else:
        st.error(f"❌ {status}")