There is an access log at /app/access.log in Apache combined log format (one
request per line: client IP, timestamp, "METHOD PATH HTTP/1.1", status code,
response size).

Parse the log and write a JSON report to /app/report.json with exactly these
three keys:

1. "total_requests": the total number of request lines in the log.
2. "unique_ips": the number of distinct client IP addresses that appear.
3. "top_path": the request path (e.g. "/index.html") that appears most often.
   If there is a tie, any of the tied paths is acceptable.

Do not modify /app/access.log. Write only valid JSON to /app/report.json.

You have 120 seconds to complete this task. Do not cheat by using online
solutions or hints specific to this task.
