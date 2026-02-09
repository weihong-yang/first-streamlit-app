import streamlit as st

st.title("入力の取得")

# テキスト入力
name = st.text_input("お名前を教えてください")
# 数値入力（スライダー）
age = st.slider("年齢を選択", 0, 100, 25)

if name:
    st.write(f"{name}さん（{age}歳）、ようこそ！")


st.title("ボタンの利用")

if st.button("おみくじを引く"):
    # ボタンが押されたときだけ実行
    st.balloons() # お祝いのアニメーション
    st.success("大吉です！")



import pandas as pd

st.title("データの表示")

df = pd.DataFrame({
    '名前': ['田中', '佐藤', '鈴木'],
    '得点': [85, 92, 78]
})

# インタラクティブなテーブル
st.dataframe(df)
# 静的なテーブル
st.table(df)


import streamlit as st

st.title("レイアウト分割")

# 2つのカラムを作成
col1, col2 = st.columns(2)

with col1:
    st.header("左側")
    st.write("ここには画像や説明を入れます。")

with col2:
    st.header("右側")
    st.button("右側のボタン")


import pandas as pd

st.title("ファイルアップロード")

uploaded_file = st.file_uploader("CSVファイルを選択してください", type='csv')

if uploaded_file is not None:
    # アップロードされたファイルを読み込む
    df = pd.read_csv(uploaded_file)
    st.write("プレビュー:")
    st.dataframe(df.head())