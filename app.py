
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quan ly diem sinh vien")

# Du lieu sinh vien
data = {
    "Ho_ten": ["An", "Binh", "Chi", "Dung", "Ha",
               "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen_can": [8, 9, 7, 10, 8, 7, 9, 8, 8, 10],
    "Giua_ky": [7, 8, 6, 9, 8, 6, 9, 7, 8, 9],
    "Cuoi_ky": [8, 8, 7, 9, 7, 6, 8, 8, 7, 9]
}

df = pd.DataFrame(data)

# Tinh diem tong ket
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# Xep loai
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7:
        return "Kha"
    elif diem >= 5:
        return "Trung binh"
    else:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Tieu de
st.title("QUAN LY DIEM SINH VIEN")

# Bang diem
st.subheader("Bang diem 10 sinh vien")
st.dataframe(df, use_container_width=True)

# Thong ke
st.subheader("Thong ke")

st.write("Diem trung binh lop:",
         round(df["Tong_ket"].mean(), 2))

sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]

st.write("Sinh vien cao nhat:",
         sv_max["Ho_ten"], sv_max["Tong_ket"])

st.write("Sinh vien thap nhat:",
         sv_min["Ho_ten"], sv_min["Tong_ket"])

st.write("So sinh vien dat:",
         (df["Tong_ket"] >= 5).sum())

# Chon sinh vien
st.subheader("Thong tin sinh vien")

chon = st.selectbox(
    "Chon sinh vien",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == chon].iloc[0]

st.write("Ho ten:", sv["Ho_ten"])
st.write("Diem chuyen can:", sv["Chuyen_can"])
st.write("Diem giua ky:", sv["Giua_ky"])
st.write("Diem cuoi ky:", sv["Cuoi_ky"])
st.write("Diem tong ket:", round(sv["Tong_ket"], 2))
st.write("Xep loai:", sv["Xep_loai"])

# Bieu do
st.subheader("Bieu do diem tong ket")

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_xlabel("Ten sinh vien")
ax.set_ylabel("Diem tong ket")
ax.set_title("Diem tong ket cua 10 sinh vien")
ax.set_ylim(0, 10)

st.pyplot(fig)

# Thong tin nguoi tao
st.markdown("---")
st.caption("Nguoi tao: Cao Kim Thuận - MSSV: 082308012428")
