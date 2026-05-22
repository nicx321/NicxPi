import os
import sys
import importlib.util
import logging
from flask import Flask, render_template

console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.DEBUG)

file_handler = logging.FileHandler('app.log', mode='w', encoding='utf-8')
file_handler.setLevel(logging.INFO)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] (%(name)s) %(message)s',
    handlers=[console_handler, file_handler]
)


logger = logging.getLogger("app.main")

app = Flask(__name__)

loaded_apps = [
    d for d in os.listdir("Apps") 
    if os.path.isdir(os.path.join("Apps", d)) and not d.startswith("__")
]

for module_name in loaded_apps:
    file_path = f"Apps/{module_name}/App.py"

    if not os.path.exists(file_path):
        continue

    spec = importlib.util.spec_from_file_location(module_name, file_path)
    routes_module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = routes_module
    spec.loader.exec_module(routes_module)

    my_routes = routes_module.my_routes



    app.register_blueprint(my_routes, url_prefix=f'/{module_name}')

    if hasattr(routes_module, "init_app") and callable(routes_module.init_app):
        routes_module.init_app()
        logger.info(f"{module_name} Initialized with init_app()")
    else:
        logger.info(f"{module_name} Initialized without init_app()")

@app.route("/")
def hello_world():
    return render_template("index.html", buttons=loaded_apps)

if __name__ == "__main__":
    app.run(debug=True)
