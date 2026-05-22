import os
from flask import Blueprint, render_template

current_dir = os.path.dirname(os.path.abspath(__file__))
local_templates = os.path.join(current_dir, "templates")

my_routes = Blueprint(
    "ADGraph", 
    __name__, 
    template_folder=local_templates
)

@my_routes.route('/')
def ADGraphHome():
    return render_template("ADGraph_index.html")