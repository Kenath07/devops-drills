# DevOps Drills

Linux, Bash and Python drills from Day 2 of my 30-Day DevOps Plan.
Practised: file permissions (chmod), processes (ps/kill), pipes
(awk/sort/uniq), and Python virtual environments.

## 1. Bash log parser — `log_parser.sh`

Takes a web-server access log as an argument, validates the input,
and reports total requests, status-code counts, top 3 IPs and
server-error count using awk/sort/uniq pipelines.

Run:
    chmod +x log_parser.sh
    ./log_parser.sh access.log

Real output:
    === Log Report: access.log ===
    Total requests: 8

    Status code counts:
          3 200
          2 403
          1 500
          1 404
          1 302

    Top 3 IPs:
          3 192.168.1.10
          2 192.168.1.11
          2 10.0.0.5

    Server errors (500): 1

## 2. Python health check — `health_check.py`

Checks a URL and exits 0 on HTTP 200, 1 otherwise. CI/CD pipelines
and rollback scripts read the exit code, not the printed text.

Run:
    python3 health_check.py http://127.0.0.1:8765/

Real output:
    OK 200 http://127.0.0.1:8765/ 43ms        (exit code 0)
    FAIL http://127.0.0.1:8765/nope HTTP Error 404: File not found   (exit code 1)
