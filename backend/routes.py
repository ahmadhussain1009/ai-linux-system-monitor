from flask import Blueprint, jsonify, request
from ai_assistant import ask_ai
from system_metrics import (
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage,
    get_system_info,
    get_all_metrics
)

# Create Blueprint (modular routing system)
api = Blueprint('api', __name__)


# -------------------------
# HOME / TEST ROUTE
# -------------------------
@api.route('/')
def home():
    return jsonify({
        "status": "AI Linux System Monitor API is running",
        "version": "1.0"
    })


# -------------------------
# CPU ROUTE
# -------------------------
@api.route('/cpu')
def cpu():
    return jsonify(get_cpu_usage())


# -------------------------
# MEMORY ROUTE
# -------------------------
@api.route('/memory')
def memory():
    return jsonify(get_memory_usage())


# -------------------------
# DISK ROUTE
# -------------------------
@api.route('/disk')
def disk():
    return jsonify(get_disk_usage())


# -------------------------
# SYSTEM INFO ROUTE
# -------------------------
@api.route('/system')
def system():
    return jsonify(get_system_info())


# -------------------------
# FULL METRICS ROUTE
# -------------------------
@api.route('/all')
def all_metrics():
    return jsonify(get_all_metrics())




# -------------------------
# AI CHAT ROUTE
# -------------------------
@api.route('/chat', methods=['POST'])
def chat():

    data = request.get_json()

    question = data.get("question", "")

    answer = ask_ai(question)

    return jsonify({
        "question": question,
        "answer": answer
    })
