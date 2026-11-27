"""HTTP routes for the local simulated-device API."""

from __future__ import annotations

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

from .domain import DeviceCommand, DeviceController, DeviceNotFound


def create_app(controller: DeviceController | None = None) -> Flask:
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 1024
    device_controller = controller or DeviceController()

    @app.errorhandler(HTTPException)
    def handle_http_error(error: HTTPException):
        status = error.code or 500
        messages = {
            400: "The request body is invalid.",
            404: "The requested resource was not found.",
            405: "This HTTP method is not supported for the resource.",
            413: "The request body is too large.",
            415: "Content-Type must be application/json for this operation.",
        }
        return jsonify(
            {
                "error": {
                    "status": status,
                    "message": messages.get(status, "The request could not be completed."),
                }
            }
        ), status

    @app.get("/health")
    def health():
        return jsonify({"status": "ok", "mode": "local-simulation"})

    @app.get("/devices")
    def list_devices():
        return jsonify({"devices": device_controller.list_devices()})

    @app.get("/devices/<device_id>")
    def get_device(device_id: str):
        try:
            device = device_controller.get_device(device_id)
        except DeviceNotFound:
            return jsonify({"error": {"status": 404, "message": "Device not found."}}), 404
        return jsonify({"device": device})

    @app.post("/devices/<device_id>/commands")
    def send_command(device_id: str):
        payload = request.get_json()
        if not isinstance(payload, dict) or set(payload) != {"command"}:
            return jsonify(
                {
                    "error": {
                        "status": 400,
                        "message": "Expected a JSON object containing only 'command'.",
                    }
                }
            ), 400

        raw_command = payload["command"]
        if not isinstance(raw_command, str):
            return jsonify(
                {"error": {"status": 400, "message": "Command must be a string."}}
            ), 400

        try:
            command = DeviceCommand(raw_command)
        except ValueError:
            allowed = [item.value for item in DeviceCommand]
            return jsonify(
                {
                    "error": {
                        "status": 400,
                        "message": "Command is not allowed.",
                        "allowed_commands": allowed,
                    }
                }
            ), 400

        try:
            device = device_controller.execute(device_id, command)
        except DeviceNotFound:
            return jsonify({"error": {"status": 404, "message": "Device not found."}}), 404

        return jsonify({"applied": command.value, "device": device})

    return app


app = create_app()
