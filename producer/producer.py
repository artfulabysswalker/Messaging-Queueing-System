import pika
import time
import os

host = os.getenv("RABBIT_HOST", "localhost")

connection = pika.BlockingConnection(
   pika.ConnectionParameters(host=host)
)

channel = connection.channel()
channel.queue_declare(queue='task_queue')

for i in range(10):
   message = f"Order ke-{i}"

   channel.basic_publish(
       exchange='',
       routing_key='task_queue',
       body=message
   )

   print(f"[x] Sent: {message}")
   time.sleep(1)

connection.close()
