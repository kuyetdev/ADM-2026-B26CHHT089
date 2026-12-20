# ADM 2026 - B26CHHT089

Học viên: Nguyễn Hữu Quyết. Học phần Khai phá dữ liệu nâng cao.

## Lab 01 - Thiết lập Spark local và khảo sát Bike Sharing

- Windows 11 Pro x64, Intel Core i5-12400F (6 nhân, 12 luồng), RAM 31,8 GiB.
- Python 3.11.9, OpenJDK 17.0.20.1, PySpark 3.5.10. Spark chạy `local[2]`.
- Dữ liệu mô phỏng trong Starter (`data/raw/hour.csv`), seed 2026, 17.544 dòng và 17 cột. Thông tin nguồn và giấy phép tại [data/PROVENANCE.md](data/PROVENANCE.md).

## Cài đặt và chạy (PowerShell)

Cần Python 3.11 x64 và JDK 17. Đặt `JAVA_HOME` trỏ đến thư mục JDK, sau đó mở PowerShell mới tại thư mục gốc repo.

```powershell
py -3.11 --version
java -version
$env:JAVA_HOME
where.exe java
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -c "import pyspark; print(pyspark.__version__)"
.\.venv\Scripts\python.exe scripts\lab1_smoke.py
Get-Content reports\lab1_environment.json
.\.venv\Scripts\python.exe scripts\lab1_explore.py
.\.venv\Scripts\python.exe scripts\lab1_e1.py
.\.venv\Scripts\python.exe scripts\lab1_e2.py
```

## Kết quả và minh chứng

- Smoke test: 10.000 dòng, 5 nhóm × 2.000 dòng, 2 phân vùng. Thử modulo 10: 10 nhóm × 1.000 dòng, vẫn 2 phân vùng. Đã phục hồi mã mặc định.
- Bike Sharing: 17.544 dòng × 17 cột. Mục tiêu `cnt`; loại `casual` và `registered` của giờ cần dự báo khỏi tập đặc trưng.
- E1: so sánh 3 lần chạy đã khởi động trên mỗi cấu hình `local[1]` và `local[2]`. Kết quả tại `reports/lab1/e1_parallelism.json`.
- E2: tính lượt thuê trung bình theo giờ trong ngày làm việc, đối chiếu giờ 8 và 17 bằng Python. Kết quả tại `reports/lab1/e2_hourly.json`.
- Báo cáo, ảnh chụp, log, số liệu và biểu đồ tại [reports/lab1/](reports/lab1/). `.venv` nằm ngoài Git.

## Nguồn mã và giới hạn

- `scripts/common.py`, `lab1_smoke.py`, `generate_data.py` và CSV đi kèm gói Starter; `lab1_explore.py` theo mã mẫu trong đề Lab 1.
- Phần bổ sung gồm phép thử tham số, script E1/E2, tài liệu và báo cáo. AI hỗ trợ viết/chạy các script bổ sung, tổng hợp kết quả và soạn báo cáo.
- Dữ liệu mô phỏng chỉ phục vụ thực hành. Thời gian đo E1 phụ thuộc tải máy và cấu hình; không suy rộng kết quả thời gian hay nhu cầu thuê xe ra hệ thống sản xuất.
