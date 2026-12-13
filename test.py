import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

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

st.header("Danh sách 10 sản phẩm bán chạy nhất")
st.dataframe(result)

# Biểu đồ thể hiện top sản phẩm
st.header("Biểu đổ thể hiện top 10 sản phẩm bán chạy nhất")
fig, ax = plt.subplots(figsize = (8, 4))
ax.barh(result["Product Name"], result["Sales"])
ax.set_title("Top 10 sản phẩm bán chạy nhất")
ax.set_xlabel("Doanh số")
ax.set_ylabel("Tên sp")
ax.invert_yaxis()
fig.tight_layout()

st.pyplot(fig)


# dữ liệu theo vùng
doanh_thu_theo_region = result.groupby("Region")["Sales"].sum()


# dữ liệu theo bang
doanh_thu_theo_state = result.groupby("State")["Sales"].sum()

# dữ liệu theo thành phố
doanh_thu_theo_city = result.groupby("City")["Sales"].sum()

# Vẽ biểu đồ so sánh
st.header("Biểu so sánh tổng doanh số của top 10 sản phẩm bán chạy nhất theo vị trí địa lý")
fig1, axes = plt.subplots(2, 2, figsize = (8, 5))

axes[0, 0].pie(doanh_thu_theo_region, labels = doanh_thu_theo_region.index)
axes[0, 0].set_title("Tỉ lệ doanh số top 10 theo vùng")

axes[0, 1].pie(doanh_thu_theo_state, labels = doanh_thu_theo_state.index)
axes[0, 1].set_title("Tỉ lệ doanh số top 10 theo bang")

axes[1, 0].pie(doanh_thu_theo_city, labels = doanh_thu_theo_city.index)
axes[1, 0].set_title("Tỉ lệ doanh số top 10 theo thành phố")

axes[1, 1].axis("off")

fig1.tight_layout()
st.pyplot(fig1)
