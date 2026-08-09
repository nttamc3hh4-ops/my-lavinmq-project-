import json
import os

import pika
from dotenv import load_dotenv

# Tự động nạp cấu hình bảo mật từ file .env
load_dotenv()
url_cloudamqp = os.getenv("CLOUDAMQP_URL")

params = pika.URLParameters(url_cloudamqp)
connection = pika.BlockingConnection(params)
channel = connection.channel()
channel.queue_declare(queue="hang_doi_email")

du_lieu_dang_ky = {
    "user_id": 9999,
    "email": "test_lavinmq@gmail.com",
    "status": "Đăng ký thành công",
}
tin_nhan = json.dumps(du_lieu_dang_ky)

channel.basic_publish(exchange="", routing_key="hang_doi_email", body=tin_nhan)

print(" [MÁY CHỦ HTTP] Đã đẩy yêu cầu gửi email lên LavinMQ Cloud thành công!")
connection.close()
