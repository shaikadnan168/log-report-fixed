# Log Report

Write a program that reads `/app/access.log` and creates `/app/report.json`.

The JSON report must contain exactly these fields:

1. `total_requests`: the total number of log entries.
2. `unique_ips`: the number of distinct client IP addresses.
3. `top_path`: the request path that appears most often.

Success criteria:

1. `/app/report.json` exists.
2. `/app/report.json` is valid JSON.
3. The JSON object contains exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
4. `total_requests` equals the total number of lines in `/app/access.log`.
5. `unique_ips` equals the number of distinct client IP addresses in `/app/access.log`.
6. `top_path` equals the request path that appears most often in `/app/access.log`.