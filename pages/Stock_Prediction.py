import streamlit as st
from pages.utils.model_train import get_data,get_rolling_mean,get_differencing_order,scaling,evaluate_model
import pandas as  pd
from pages.utils.plotly_figure import plotly_table,Moving_average_forecast
from pages.utils.model_train import get_forecast,inverse_scaling

st.set_page_config(
    page_title="Stock Prediction",
    page_icon="chart_with_downwards_trend",
    layout="wide"
)



st.title("Stock Prediction")

col1,col2,col3=st.columns(3)

with col1:
    ticker=st.text_input('Stock Ticker','AAPL')

rmse=0

st.subheader('Predicting Next 30 days Close Price for: '+ticker)


close_price = get_data(ticker)
if isinstance(close_price, pd.DataFrame):
   close_price = close_price.loc[:, ~close_price.columns.duplicated()]


rolling_price = get_rolling_mean(close_price)
#rolling_price = rolling_price.copy()
#rolling_price = rolling_price.to_frame()
if isinstance(rolling_price.columns, pd.MultiIndex):
    rolling_price.columns = rolling_price.columns.droplevel()

differencing_order=get_differencing_order(rolling_price)
scaled_data,scaler=scaling(rolling_price)
rmse=evaluate_model(scaled_data,differencing_order)

st.write("**Model RMSE Score:**",rmse)


forecast=get_forecast(scaled_data,differencing_order)
history = rolling_price.reset_index()
history.columns = ['Date', 'Close']   # FORCE FIX
forecast = forecast.reset_index()
forecast.columns = ['Date', 'Close']

forecast['Close']=inverse_scaling(scaler,forecast['Close']).ravel()
#forecast['Close'] = forecast['Close'].flatten()

combined_df = pd.concat(
    [history[['Date', 'Close']],
     forecast[['Date', 'Close']]],
    ignore_index=True
)



st.write('##### Forecast Data (Next 30 days) ')
fig_tail=plotly_table(forecast.sort_index(ascending=True).round(3))
fig_tail.update_layout(height=220)

rolling_price = rolling_price.copy()
forecast = forecast.copy()
rolling_price = rolling_price.reset_index(drop=True)


forecast = forecast.reset_index(drop=True)


st.plotly_chart(
    Moving_average_forecast(
        history.iloc[-150:],
        forecast
    ),
    use_container_width=True
)
