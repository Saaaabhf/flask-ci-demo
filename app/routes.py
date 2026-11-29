from flask import Blueprint, jsonify, request

bp = Blueprint("main", __name__)


@bp.get("/")
def index():
    return jsonify(message="Hello from Flask CI demo")


@bp.get("/health")
def health():
    return jsonify(status="ok")


@bp.get("/api/divide")
def divide():
    try:
        a = float(request.args["a"])
        b = float(request.args["b"])
    except (KeyError, ValueError):
        return jsonify(error="Параметри a і b мають бути числами"), 400

    if b == 0:
        return jsonify(error="Ділення на нуль"), 400

    return jsonify(result=a / b)
