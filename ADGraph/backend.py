import posix_ipc
import json
import time 

QUEUE_MISO = "/ADGraph_MISO"
QUEUE_MOSI = "/ADGraph_MOSI"

mq_MISO = posix_ipc.MessageQueue(QUEUE_MISO, flags=posix_ipc.O_CREAT | posix_ipc.O_NONBLOCK, mode=0o666)
mq_MOSI = posix_ipc.MessageQueue(QUEUE_MOSI, flags=posix_ipc.O_CREAT | posix_ipc.O_NONBLOCK, mode=0o666)

while True:
    time.sleep(0.5)
    try:
        message_bytes, priority = mq_MOSI.receive()
    except posix_ipc.BusyError:
        continue
    message = message_bytes.decode('utf-8')
    message = json.loads(message)
    print(message)
    mq_MISO.send(json.dumps(message).encode('utf-8'), priority=10)
