"""Back-of-the-envelope capacity estimator.

Turns "users and habits" into rough requests per second, storage and bandwidth.
The numbers are guesses on purpose. The goal is the right order of magnitude.
"""
from dataclasses import dataclass

SECONDS_PER_DAY = 86_400


@dataclass
class Estimate:
    avg_rps: float
    peak_rps: float
    storage_per_year_gb: float
    egress_mbps_at_peak: float


def estimate(daily_users: int, requests_per_user: int, write_share: float,
             bytes_per_write: int, bytes_per_response: int,
             peak_factor: float = 3.0) -> Estimate:
    """Estimate load from simple daily-usage guesses."""
    total_requests = daily_users * requests_per_user
    avg_rps = total_requests / SECONDS_PER_DAY
    peak_rps = avg_rps * peak_factor  # traffic is bursty: peak is often 2-5x the average
    writes_per_day = total_requests * write_share
    storage_per_year_gb = writes_per_day * bytes_per_write * 365 / 1e9
    egress_mbps = peak_rps * bytes_per_response * 8 / 1e6
    return Estimate(avg_rps, peak_rps, storage_per_year_gb, egress_mbps)


if __name__ == "__main__":
    # A small chat app: 1 million daily users, 40 requests each, 10% are new messages.
    e = estimate(1_000_000, 40, 0.10, 500, 2_000)
    print("Guess: 1M daily users, 40 requests each, 10% writes")
    print(f"Average load : {e.avg_rps:,.0f} requests/second")
    print(f"Peak load    : {e.peak_rps:,.0f} requests/second")
    print(f"Storage      : {e.storage_per_year_gb:,.0f} GB per year")
    print(f"Peak egress  : {e.egress_mbps_at_peak:,.0f} Mbit/s")
