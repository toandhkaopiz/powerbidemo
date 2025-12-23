import pandas as pd

# Load the dataset
df = pd.read_csv('date_key4_final_clean.csv', low_memory=False)

# Data Cleaning and Feature Engineering
df['DATE'] = pd.to_datetime(df['DATE'])
df['PASSENGER_COUNT'] = df['PASSENGER_COUNT'].fillna(0)
df['SEATING_CAPACITY'] = df['SEATING_CAPACITY'].fillna(0)
df['LOAD_FACTOR'] = df['LOAD_FACTOR'].fillna(0)

# Revenue, Cost, Profit
# Assuming fuel price 1.2
fuel_price = 1.2
df['REVENUE'] = df['PASSENGER_COUNT'] * df['PRICE_TICKET']
df['COST'] = df['FUEL_CONSUMPTION'] * fuel_price
df['PROFIT'] = df['REVENUE'] - df['COST']

# Route
df['ROUTE'] = df['AIRPORT_DEPARTURE'] + " -> " + df['AIRPORT_DESTINATION']

# Aircraft Usage Status
def categorize_usage(row):
    if row['SEATING_CAPACITY'] == 0:
        return 'Unknown'
    lf = row['LOAD_FACTOR']
    if lf < 0.5:
        return 'Under-utilized (Plane too big)'
    elif lf > 0.95:
        return 'Over-capacity (Plane too small)'
    else:
        return 'Optimal'

df['AIRCRAFT_USAGE_STATUS'] = df.apply(categorize_usage, axis=1)

# Save the processed data
output_filename = 'processed_flight_data.csv'
df.to_csv(output_filename, index=False)

print(f"File saved as {output_filename}")

# Power BI Dashboard Instructions
# Sau khi chạy lệnh python main.py thì sẽ ra được data sạch và có các cột mới cần thiết để làm dashboard trong Power BI. file name có tên là processed_flight_data.csv

# Bước tiếp theo vào power BI import data dạng file csv
# Nhán vào tạo report
# Dưới đây là các chỉ dẫn để tạo dashboard với 5 biểu đồ chính, kéo thả biểu đồ và các trường dữ liệu tương ứng vào Power BI:

# ### 1. Chuyến bay delay nhiều nhất theo khung giờ (Thứ)
#
# * **Biểu đồ:** Clustered Column Chart (Biểu đồ cột).
# * **Trục X:** `DAY_OF_WEEK` (Thứ trong tuần).
# * **Trục Y:** `DEPARTURE_DELAY` (Chuyển sang hàm **Average**).
# * **Ghi chú:** Kéo `FLIGHT_NUMBER` vào ô *Tooltip* để biết số hiệu chuyến bay nào tệ nhất tại cột cao nhất.
#
# ### 2. Phân phối slot bay đã tối ưu chưa?
#
# * **Biểu đồ:** Matrix (Bảng ma trận).
# * **Rows (Dòng):** `ROUTE` | **Columns (Cột):** `DAY_OF_WEEK`.
# * **Values (Giá trị):** `LOAD_FACTOR` (Average).
# * **Mẹo:** Vào *Format -> Cell elements*, bật **Background color**. Màu đỏ (thấp) = Slot chưa hiệu quả; Màu xanh (cao) = Slot tốt.
#
# ### 3. Load factor theo tuyến / giờ cao điểm
#
# * **Biểu đồ:** Map (Bản đồ) hoặc Line Chart (Biểu đồ đường).
# * **Location:** `AIRPORT_DEPARTURE`.
# * **Bubble Size:** `LOAD_FACTOR` (Average).
# * **Phân tích:** Tuyến có bong bóng to/đường đồ thị đỉnh cao chính là nơi có nhu cầu lớn nhất.
#
# ### 4. Có đang dùng sai loại máy bay không?
#
# * **Biểu đồ:** Donut Chart (Biểu đồ tròn khuyết).
# * **Legend:** `AIRCRAFT_USAGE_STATUS` (Cột đã tạo bằng Python).
# * **Values:** `Count of FLIGHT_ID`.
# * **Cách đọc:** Nếu phần **"Under-utilized"** lớn  Đang lãng phí máy bay to cho ít khách. Nếu **"Over-capacity"** lớn  Cần đổi máy bay to hơn.
#
# ### 5. Doanh thu & Chi phí theo chuyến / tuyến / thời gian
#
# * **Biểu đồ:** Combo Chart (Cột chồng và Đường).
# * **Shared Axis:** `DATE` (Tháng) hoặc `ROUTE`.
# * **Column Values:** `REVENUE` và `COST`.
# * **Line Values:** `PROFIT`.
# * **KPI Cards:** Tạo 3 thẻ Card hiển thị tổng `REVENUE`, `COST` và `PROFIT` ở góc trên cùng dashboard.
