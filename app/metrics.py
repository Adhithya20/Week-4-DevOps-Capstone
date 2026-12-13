
import time

from flask import Response, g, request
from prometheus_client import (
    CONTENT_TYPE_LATEST,
    Counter,
    Histogram,
    generate_latest,
)

REQUEST_COUNT = Counter(
    "flask_http_requests_total",
    "Total number of HTTP requests",
    ["method", "endpoint", "status"],
)

REQUEST_DURATION = Histogram(
    "flask_http_request_duration_seconds",
    "HTTP request processing duration",
    ["method", "endpoint"],
)


def register_metrics(app):

    @app.before_request
    def start_timer():
        if request.path != "/metrics":
            g.start_time = time.perf_counter()

    @app.after_request
    def record_metrics(response):
        if request.path != "/metrics":
            endpoint = request.endpoint or "unknown"

            REQUEST_COUNT.labels(
                request.method,
                endpoint,
                str(response.status_code),
            ).inc()

            duration = time.perf_counter() - g.start_time

            REQUEST_DURATION.labels(
                request.method,
                endpoint,
            ).observe(duration)

        return response

    @app.route("/metrics")
    def metrics():
        return Response(
            generate_latest(),
            mimetype=CONTENT_TYPE_LATEST,
        )
