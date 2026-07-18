# Log Report

An Apache-style access log is at `/app/access.log`.

Parse it and write a JSON report to **`/app/report.json`**.

## Success criteria

1. `/app/report.json` exists and contains valid JSON.
2. The JSON object has a key `total_requests` (integer): the total number of log lines (blank lines excluded).
3. The JSON object has a key `unique_ips` (integer): the number of distinct client IP addresses (the first whitespace-delimited field on each line).
4. The JSON object has a key `top_path` (string): the URL path that appears most often across all requests (the path component from the quoted request field, e.g. `"GET /index.html HTTP/1.1"`).

## Output format

```json
{
  "total_requests": 42,
  "unique_ips": 7,
  "top_path": "/index.html"
}
```

The file must be written to exactly `/app/report.json`. No other output is required.
