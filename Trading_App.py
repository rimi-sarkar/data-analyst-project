import streamlit as st

st.set_page_config(
    page_title="Trading App",
    page_icon=":chart_with_downwards_trend:",
    layout="wide"
)

st.title("Trading Guide App :bar_chart:")

st.header("We provide the greatest platforms for you to collect all information in stocks.")

st.image("app.png")
# col1, col2, col3 = st.columns([1, 3, 1])

# with col2:
#     st.image("app.png")

st.markdown("## We provide the following services:")

st.markdown("#### :one: Stock Information")
st.write("Through this page, you can see all the information about stock.")

st.markdown("#### :two: Stock Prediction")
st.write("You can explore predicted closing prices for the next 30 days based on historical stock data and advanced forecasting moddels.Use this tool to gain valuable insights into market trends and make informed investment decisions.")

st.markdown("#### :three: CAMP Return")
st.write("Discover how the Capital Asset pricing Model (CAMP) calculates the expected return of different stocks asset based on its risk and market performance.")

st.markdown("#### :four: CAMP Beta")
st.write("Calculates Beta and Expected Return for Individual Stocks.")



    