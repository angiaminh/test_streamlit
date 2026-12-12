import pandas as pd
import streamlit as st

st.set_page_config(layout="wide")

data = pd.read_csv("Sample-Superstore.csv")

# Sidebar
# Region
st.sidebar.header("Bộ lọc")
region = st.sidebar.multiselect("Region",data["Region"].unique())

if not region:
    data1 = data.copy()
else:
    data1 = data[data["Region"].isin(region)]

# State
state = st.sidebar.multiselect("State", data1["State"].unique())

if not state:
    data2 = data1
else:
    data2 = data1[data1["State"].isin(state)]

# City
city = st.sidebar.multiselect("City", data2["City"].unique())

if not city:
    data3 = data2
else:
    data3 = data2[data2["City"].isin(city)]

result = data3[["Region", "State", "City", "Product Name", "Sales"]].sort_values("Sales", ascending=False).head(10)
st.dataframe(result)
