import json
import time
from pathlib import Path
from datetime import datetime, timezone


BASE_DIR = Path(__file__).resolve().parent.parent
METRICS_FILE = BASE_DIR / "reports" / "metrics.json"


class MetricsMonitor:
    """Track API usage and performance metrics."""

    def __init__(self):
        self.metrics = {
            "total_requests": 0,
            "total_input_tokens": 0,
            "total_output_tokens": 0,
            "total_tokens": 0,
            "total_tool_calls": 0,
            "total_errors": 0,
            "total_estimated_cost_usd": 0.0,
            "request_history": []
        }

    def record_request(
        self,
        input_tokens,
        output_tokens,
        latency,
        tool_calls=0,
        estimated_cost=0.0,
        error=False,
        cached_tokens=0
    ):
        """Record metrics for one model request."""

        total_tokens = input_tokens + output_tokens

        self.metrics["total_requests"] += 1
        self.metrics["total_input_tokens"] += input_tokens
        self.metrics["total_output_tokens"] += output_tokens
        self.metrics["total_tokens"] += total_tokens
        self.metrics["total_tool_calls"] += tool_calls
        self.metrics["total_estimated_cost_usd"] += estimated_cost

        if error:
            self.metrics["total_errors"] += 1

        self.metrics["request_history"].append({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,
            "latency_seconds": round(latency, 4),
            "tool_calls": tool_calls,
            "cached_tokens": cached_tokens,
            "estimated_cost_usd": round(estimated_cost, 8),
            "error": error
        })

        self.save()

    def record_tool_call(self):
        """Record a tool execution."""
        self.metrics["total_tool_calls"] += 1
        self.save()

    def get_summary(self):
        """Return a summary of recorded metrics."""

        total_requests = self.metrics["total_requests"]
        total_errors = self.metrics["total_errors"]

        error_rate = (
            total_errors / total_requests * 100
            if total_requests else 0
        )

        return {
            **self.metrics,
            "error_rate_percent": round(error_rate, 2),
            "average_latency_seconds": round(
                sum(
                    item["latency_seconds"]
                    for item in self.metrics["request_history"]
                ) / total_requests,
                4
            ) if total_requests else 0
        }

    def save(self):
        """Save metrics to a JSON report."""

        METRICS_FILE.parent.mkdir(parents=True, exist_ok=True)

        with open(METRICS_FILE, "w", encoding="utf-8") as file:
            json.dump(self.metrics, file, indent=4)


if __name__ == "__main__":
    print("Testing Enterprise Metrics Monitor")
    print("=" * 45)

    monitor = MetricsMonitor()

    start_time = time.perf_counter()

    # Simulated example request for testing
    time.sleep(0.1)

    latency = time.perf_counter() - start_time

    monitor.record_request(
        input_tokens=1000,
        output_tokens=500,
        latency=latency,
        tool_calls=2,
        estimated_cost=0.0003,
        cached_tokens=0
    )

    print(json.dumps(monitor.get_summary(), indent=4))
    print("\nMetrics saved to reports/metrics.json")