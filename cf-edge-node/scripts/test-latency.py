#!/usr/bin/env python3
"""TCP connect latency tester for Cloudflare preferred-IP candidates.

Run this on YOUR OWN network (PC, or phone via Termux). Latency measured
from any other network is meaningless for picking your preferred IP.

Usage:
    python3 test-latency.py -f ips.txt -p 443,8443,2053
    python3 test-latency.py 104.16.132.229 172.64.32.1 -p 443 -n 5

ips.txt: one IP per line. Blank lines and lines starting with # are ignored.
"""
import argparse
import socket
import statistics
import sys
import time
from concurrent.futures import ThreadPoolExecutor


def tcp_ok(ip, port, timeout):
    try:
        s = socket.create_connection((ip, port), timeout=timeout)
        s.close()
        return True
    except OSError:
        return False


def probe(ip, port, timeout):
    start = time.monotonic()
    ok = tcp_ok(ip, port, timeout)
    ms = (time.monotonic() - start) * 1000
    return ms if ok else None


def test_ip(ip, ports, rounds, timeout):
    results = {}
    for port in ports:
        samples = []
        for _ in range(rounds):
            ms = probe(ip, port, timeout)
            if ms is not None:
                samples.append(ms)
        results[port] = samples
    return ip, results


def main():
    ap = argparse.ArgumentParser(description="Rank Cloudflare IP candidates by TCP latency.")
    ap.add_argument("ips", nargs="*", help="IP addresses to test")
    ap.add_argument("-f", "--file", help="file with one IP per line")
    ap.add_argument("-p", "--ports", default="443,8443,2053",
                    help="comma-separated ports (default: 443,8443,2053)")
    ap.add_argument("-n", "--rounds", type=int, default=3,
                    help="probes per ip:port (default: 3)")
    ap.add_argument("-t", "--timeout", type=float, default=2.0,
                    help="per-probe timeout in seconds (default: 2.0)")
    args = ap.parse_args()

    ips = list(args.ips)
    if args.file:
        try:
            with open(args.file, encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        ips.append(line)
        except OSError as e:
            print("cannot read %s: %s" % (args.file, e), file=sys.stderr)
            return 1
    # dedupe, keep order
    ips = list(dict.fromkeys(ips))
    if not ips:
        print("no IPs given. Pass IPs on the command line or with -f ips.txt.", file=sys.stderr)
        return 1

    ports = []
    for part in args.ports.split(","):
        part = part.strip()
        if part.isdigit():
            ports.append(int(part))
    if not ports:
        print("no valid ports.", file=sys.stderr)
        return 1

    print("testing %d ip(s) x %d port(s) x %d round(s) ..." % (len(ips), len(ports), args.rounds))
    rows = []
    with ThreadPoolExecutor(max_workers=32) as pool:
        futures = [pool.submit(test_ip, ip, ports, args.rounds, args.timeout) for ip in ips]
        for fut in futures:
            ip, results = fut.result()
            best = None
            for port, samples in results.items():
                if samples:
                    avg = statistics.mean(samples)
                    if best is None or avg < best[1]:
                        best = (port, avg, min(samples), max(samples), len(samples))
            if best:
                rows.append((ip,) + best)

    rows.sort(key=lambda r: r[2])
    if not rows:
        print("no reachable ip:port combinations. Check your network and try other ports.")
        return 0

    print("")
    print("%-4s %-18s %-6s %-8s %-8s %-8s %s" % ("rank", "ip", "port", "avg_ms", "min_ms", "max_ms", "ok/total"))
    for i, (ip, port, avg, mn, mx, ok) in enumerate(rows, 1):
        print("%-4d %-18s %-6d %-8.1f %-8.1f %-8.1f %d/%d" % (
            i, ip, port, avg, mn, mx, ok, args.rounds))
    return 0


if __name__ == "__main__":
    sys.exit(main())
