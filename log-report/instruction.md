An Apache-style access log is at `/app/access.log`. Parse it and write a JSON summary report to `/app/report.json`.

Each log line has the client IP as the first field and the requested path inside the HTTP request in quotes (for example, `"GET /index.html HTTP/1.1"`).

Your report must be a JSON object with exactly these keys:

1. `total_requests` — integer count of non-empty log lines in `/app/access.log`.
2. `unique_ips` — integer count of distinct client IP addresses in the log.
3. `top_path` — string path that appears most often in the log (for example, `/index.html`).

Success criteria:

1. `/app/report.json` exists and contains valid JSON with `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` equals the number of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log.
