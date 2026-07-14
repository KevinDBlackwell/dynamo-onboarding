There is an Apache-style access log at `/app/access.log`. Analyze the traffic and
write a summary report to `/app/report.json` as a single JSON object with exactly
these three keys:

- `total_requests` (integer): how many requests there were (one per non-empty
  log line).
- `unique_ips` (integer): the number of distinct client IPs (the clients
  involved).
- `top_path` (string): the single most-requested request path (which page was
  most popular).
