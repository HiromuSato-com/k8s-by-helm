import os
from flask import Flask, jsonify


def get_pod_info():
    return {
        "pod_name": os.environ.get("POD_NAME", "local-dev"),
        "pod_namespace": os.environ.get("POD_NAMESPACE", "local"),
        "pod_ip": os.environ.get("POD_IP", "127.0.0.1"),
        "node_name": os.environ.get("NODE_NAME", "local-node"),
    }


def create_app():
    app = Flask(__name__)

    @app.route("/health")
    def health():
        return jsonify({"status": "ok", "service": "backend"})

    @app.route("/api/hello")
    def hello():
        pod_info = get_pod_info()
        return jsonify({
            "message": "Hello from Kubernetes!",
            **pod_info,
        })

    return app


if __name__ == "__main__":
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=debug)
