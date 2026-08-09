# Dự án Kiến trúc Bất đồng bộ với LavinMQ / RabbitMQ

Dự án mô phỏng quá trình xử lý ngầm (gửi Email) bằng hàng đợi tin nhắn sử dụng CloudAMQP.

## Hướng dẫn cài đặt và khởi chạy:

1. Cài đặt các thư viện cần thiết:
   ```bash
   pip install -r requirements.txt
   ```
2. Tạo file `.env` và điền chuỗi `CLOUDAMQP_URL` của bạn vào.
3. Chạy Worker nhận tin nhắn trước:
   ```bash
   python consumer.py
   ```
4. Mở cửa sổ mới và chạy file gửi tin nhắn:
   ```bash
   python publisher.py
   ```
# Dự án Kiến trúc Bất đồng bộ với LavinMQ / RabbitMQ

Dự án mô phỏng quá trình xử lý ngầm (gửi Email) bằng hàng đợi tin nhắn sử dụng CloudAMQP.

## Hướng dẫn cài đặt và khởi chạy:

1. Cài đặt các thư viện cần thiết:
   ```bash
   pip install -r requirements.txt
   ```
2. Tạo file `.env` và điền chuỗi `CLOUDAMQP_URL` của bạn vào.
3. Chạy Worker nhận tin nhắn trước:
   ```bash
   python consumer.py
   ```
4. Mở cửa sổ mới và chạy file gửi tin nhắn:
   ```bash
   python publisher.py
   ```
