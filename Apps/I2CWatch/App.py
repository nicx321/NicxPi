import logging
import os
from flask import Blueprint, render_template

logger = logging.getLogger(f"app.Apps.{__name__}")

current_dir = os.path.dirname(os.path.abspath(__file__))
local_templates = os.path.join(current_dir, "templates")

my_routes = Blueprint(
    "I2CWatch", 
    __name__, 
    template_folder=local_templates
)

def init_app():
    logger.info("I2C Watcher inited")

@my_routes.route('/')
def I2CWatchHome():
    return render_template("I2CWatch_index.html")
