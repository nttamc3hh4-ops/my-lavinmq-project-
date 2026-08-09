import json
import os
import time

import pika
from dotenv import load_dotenv

# Tự động nạp cấu hình bảo mật từ file .env
load_dotenv()
url_cloudamqp = os.getenv("CLOUDAMQP_URL")

params = pika.URLParameters(url_cloudamqp)
connection = pika.BlockingConnection(params)
channel = connection.channel()
channel.queue_declare(queue="hang_doi_email")


def xu_ly_tin_nhan(ch, method, properties, body):
    du_lieu = json.loads(body)
    print(
        f" [WORKER EMAIL] Đã nhặt được yêu cầu! Đang gửi ngầm tới: {du_lieu['email']}..."
    )
    time.sleep(3)
    print(f" [WORKER EMAIL] Hoàn thành! Đã gửi xong email cho {du_lieu['email']}.")
    ch.basic_ack(delivery_tag=method.delivery_tag)


channel.basic_consume(queue="hang_doi_email", on_message_callback=xu_ly_tin_nhan)

print(
    " [WORKER EMAIL] Hệ thống đang bật và chờ tin nhắn từ đám mây đổ về... Bấm Ctrl+C để tắt."
)
channel.start_consuming()
