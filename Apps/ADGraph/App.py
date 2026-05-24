import logging
import os
from flask import Blueprint, render_template
import posix_ipc
import json
import threading
import time

logger = logging.getLogger(f"app.Apps.{__name__}")

current_dir = os.path.dirname(os.path.abspath(__file__))
local_templates = os.path.join(current_dir, "templates")

my_routes = Blueprint(
    "ADGraph", 
    __name__, 
    template_folder=local_templates
)

QUEUE_MISO = "/ADGraph_MISO"
QUEUE_MOSI = "/ADGraph_MOSI"

state = {}

def BGLoop():
    while True:
        time.sleep(0.5)
        try:
            message_bytes, priority = mq_MISO.receive()
        except posix_ipc.BusyError:
            continue
        message = message_bytes.decode('utf-8')
        message = json.loads(message)
        logger.info(f"MISO: {message}")

def SH_DWN():
    global mq_MISO, mq_MOSI
    logger.info("Sent SH_DWN to bg proc")
    mq_MOSI.send(json.dumps({"C": "SH_DWN"}).encode('utf-8'), priority=10)

def init_app():
    global mq_MISO, mq_MOSI
    mq_MISO = posix_ipc.MessageQueue(QUEUE_MISO, flags=posix_ipc.O_CREAT | posix_ipc.O_NONBLOCK, mode=0o666)
    mq_MOSI = posix_ipc.MessageQueue(QUEUE_MOSI, flags=posix_ipc.O_CREAT | posix_ipc.O_NONBLOCK, mode=0o666)
    
    bg_thrd = threading.Thread(target=BGLoop)
    bg_thrd.start()
    
    logger.info("ADGraph Watcher inited")

@my_routes.route('/')
def ADGraphHome():
    global mq_MISO, mq_MOSI
    mq_MOSI.send(json.dumps({"C": "ST_UP"}).encode('utf-8'), priority=10)
    return render_template("ADGraph_index.html")