import pika
import os
import time

host = os.getenv("RABBIT_HOST", "localhost")

connection = pika.BlockingConnection(
   pika.ConnectionParameters(host=host)
)

channel = connection.channel()
channel.queue_declare(queue='task_queue')

def callback(ch, method, properties, body):
   print(f"[✓] Received: {body.decode()}")
   time.sleep(2)
   print("[✓] Done processing")

channel.basic_consume(
   queue='task_queue',
   on_message_callback=callback,
   auto_ack=True
)

print("[*] Waiting for messages...")
channel.start_consuming()
