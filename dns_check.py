#!/usr/bin/env python3
"""openvps-dns-check: verify that domains resolve to the IPs you expect. Pure Python 3.

Usage: python3 dns_check.py domain[=ip,ip] [domain[=ip,ip] ...]
Without "=ip" it only checks that the domain resolves.
Exit code 1 if any domain fails to resolve or does not match the expected IPs.
"""
import socket
import sys


def resolve(domain):
    infos = socket.getaddrinfo(domain, None, proto=socket.IPPROTO_TCP)
    return sorted({i[4][0] for i in infos})


def main(args):
    if not args:
        print(__doc__)
        return 2
    bad = 0
    for item in args:
        domain, _, expected = item.partition("=")
        try:
            ips = resolve(domain)
        except Exception as e:
            print("FAIL %s %s" % (domain, type(e).__name__))
            bad += 1
            continue
        if expected:
            want = {x.strip() for x in expected.split(",") if x.strip()}
            if want.issubset(set(ips)):
                print("OK   %s -> %s" % (domain, ", ".join(ips)))
            else:
                print("DIFF %s -> %s (expected %s)" % (domain, ", ".join(ips), ", ".join(sorted(want))))
                bad += 1
        else:
            print("OK   %s -> %s" % (domain, ", ".join(ips)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
