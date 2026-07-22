Read the access log located at /app/access.log and generate a JSON summary report.

Write the report to:

/app/report.json

Success criteria:

1. The output file must be valid JSON.
2. The report must contain the keys total_requests, unique_ips, and top_path.
3. total_requests must equal the total number of log entries in the access log.
4. unique_ips must equal the number of distinct client IP addresses in the access log.
5. top_path must equal the most frequently requested request path.