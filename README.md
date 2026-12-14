# SSH Log Analyzer

A Python tool that parses SSH authentication logs and detects brute-force login attempts.

## Status
Work in progress.

## Features (so far)
- Parses failed SSH login attempts using regex
- Extracts username, source IP, and port

## Usage
python3 analyzer.py

## Roadmap
- [x] Parse failed logins
- [ ] Count attempts per IP
- [ ] Flag suspicious IPs
- [ ] Export report (CSV/JSON)
- [ ] Run on real logs

## Note
The sample log uses reserved documentation IP addresses (RFC 5737). All testing is done on systems I own.
