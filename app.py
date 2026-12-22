import pandas as pd
import streamlit as st

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

nguoi1 = ["Linh", 9.0, 7.5, 7.0]
nguoi2 = ["Hòa", 8.5, 8.0, 8.5]
nguoi3 = ["Long", 7.0, 6.5, 6.5]
nguoi4 = ["Nhi", 9.5, 9.0, 9.0]
nguoi5 = ["Hùng", 8.0, 7.5, 8.0]
nguoi6 = ["Lan", 6.5, 6.0, 6.5]
nguoi7 = ["Minh", 9.0, 8.5, 8.5]
nguoi8 = ["Nam", 7.5, 7.0, 7.5]
nguoi9 = ["Phát", 8.0, 7.5, 8.0]
nguoi10 = ["Trang", 9.0, 8.5, 9.0]

ds = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5, nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]
df = pd.DataFrame(ds, columns=["Họ và tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ"])

def tinh(nguoi):
    dtk = round(0.2 * nguoi[1] + 0.3 * nguoi[2] + 0.5 * nguoi[3], 2)
    if dtk >= 8.5:
        loai = "Giỏi"
    elif 7.0 <= dtk < 8.5:
        loai = "Khá"
    elif 5.0 <= dtk < 7.0:
        loai = "Trung bình"
    else:
        loai = "Yếu"
    return dtk, loai

ds_diem = []
ds_loai = []
for item in ds:
    diem, loai = tinh(item)
    ds_diem.append(diem)
    ds_loai.append(loai)

df["Tổng kết"] = ds_diem
df["Xếp loại"] = ds_loai

st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

diem_tb = round(df["Tổng kết"].mean(), 2)
sv_cao_nhat = df[df["Tổng kết"] == df["Tổng kết"].max()]
sv_thap_nhat = df[df["Tổng kết"] == df["Tổng kết"].min()]
so_sv_dat = int((df["Tổng kết"] >= 5).sum())

st.subheader("Thống kê lớp học")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình lớp", diem_tb)
col2.metric("Cao nhất", f"{sv_cao_nhat['Họ và tên'].values[0]} ({sv_cao_nhat['Tổng kết'].values[0]})")
col3.metric("Thấp nhất", f"{sv_thap_nhat['Họ và tên'].values[0]} ({sv_thap_nhat['Tổng kết'].values[0]})")
col4.metric("Số sinh viên đạt", so_sv_dat)

st.subheader("Tra cứu chi tiết sinh viên")
ten_chon = st.selectbox("Chọn một sinh viên:", df["Họ và tên"].tolist())
sv_chon = df[df["Họ và tên"] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv_chon["Chuyên cần"])
c2.metric("Giữa kỳ", sv_chon["Giữa kỳ"])
c3.metric("Cuối kỳ", sv_chon["Cuối kỳ"])
c4.metric("Điểm tổng kết", sv_chon["Tổng kết"])
c5.metric("Xếp loại", sv_chon["Xếp loại"])

st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
st.bar_chart(df.set_index("Họ và tên")["Tổng kết"])

st.markdown("---")
st.caption("Người tạo ứng dụng: Nguyễn Thị Ngọc Phượng - 082308013375")
