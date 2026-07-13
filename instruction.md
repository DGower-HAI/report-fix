There is an access log at /app/access.log. Parse it and write a JSON report to /app/report.json with these fields:

1. total_requests — the total number of log lines
2. unique_ips — the count of distinct client IP addresses
3. top_path — the most frequently requested path

Success requirements:
1. /app/report.json exists and is valid JSON
2. total_requests matches the actual count of log lines
3. unique_ips matches the actual count of distinct IPs
4. top_path matches the actual most-requested path