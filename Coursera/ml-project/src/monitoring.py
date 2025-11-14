from prometheus_client import Counter, Histogram, generate_latest

REQUEST_COUNT = Counter("api_request_count", "Total API requests")
REQUEST_LATENCY = Histogram("api_request_latency_seconds", "API request latency seconds")


def metrics_response():
    return generate_latest()
