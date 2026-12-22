import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề theo đúng yêu cầu
st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")

# Dữ liệu 10 sinh viên
data = {
    "Họ tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.5, 9.0, 7.0, 9.5, 8.0, 6.5, 9.0, 7.5, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuối kỳ": [7.8, 8.2, 6.2, 9.2, 7.0, 5.8, 8.5, 7.0, 7.4, 9.5],
}
df = pd.DataFrame(data)

# Tính điểm tổng kết: 20% CC + 30% GK + 50% CK
df["Tổng kết"] = (
    0.20 * df["Chuyên cần"]
    + 0.30 * df["Giữa kỳ"]
    + 0.50 * df["Cuối kỳ"]
).round(2)

# Xếp loại
conditions = [
    df["Tổng kết"] >= 8.5,
    df["Tổng kết"] >= 7.0,
    df["Tổng kết"] >= 5.0,
]
df["Xếp loại"] = np.select(conditions, ["Giỏi", "Khá", "Trung bình"], default="Yếu")

# Bảng điểm
st.subheader("Bảng điểm lớp")
st.dataframe(
    df[["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ", "Tổng kết", "Xếp loại"]],
    use_container_width=True,
    hide_index=True,
)

# Thống kê
diem_tb = float(df["Tổng kết"].mean())
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_dat = int((df["Tổng kết"] >= 5.0).sum())

st.subheader("Thống kê")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
c2.metric("Điểm cao nhất", f"{sv_max['Họ tên']} ({float(sv_max['Tổng kết']):.2f})")
c3.metric("Điểm thấp nhất", f"{sv_min['Họ tên']} ({float(sv_min['Tổng kết']):.2f})")
c4.metric("Số sinh viên đạt", f"{so_dat}/{len(df)}")

# Danh sách xổ xuống chọn sinh viên
st.subheader("Chi tiết sinh viên")
ten_chon = st.selectbox("Chọn sinh viên", df["Họ tên"].tolist())
sv = df[df["Họ tên"] == ten_chon].iloc[0]

s1, s2, s3, s4, s5 = st.columns(5)
s1.metric("Chuyên cần", f"{float(sv['Chuyên cần']):.1f}")
s2.metric("Giữa kỳ", f"{float(sv['Giữa kỳ']):.1f}")
s3.metric("Cuối kỳ", f"{float(sv['Cuối kỳ']):.1f}")
s4.metric("Điểm tổng kết", f"{float(sv['Tổng kết']):.2f}")
s5.metric("Xếp loại", str(sv["Xếp loại"]))

# Biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df["Họ tên"], df["Tổng kết"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên")
ax.set_xlim(0, 10)
ax.invert_yaxis()
plt.tight_layout()
st.pyplot(fig)

# Họ tên và MSSV ở cuối trang, chữ nhỏ
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center; margin-top: 36px;'>"
    "Người tạo: Võ Phạm Trúc Linh — MSSV: 082308004296"
    "</p>",
    unsafe_allow_html=True,
)
