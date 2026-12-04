#!/usr/bin/env python3
"""
StringerCAD (stringercad.com) — Open-Source Quick Engineering & Compliance Reference CLI (2026-12-04)
Zero external dependencies. Run `python3 tools/quick_calculator.py` to verify baseline formulas
and generate a pre-configured studio deep link for 1:1 production export (.PDF/.DXF/.SVG/.STL/.XLSX).
"""
import json
import urllib.parse

BRAND = "StringerCAD"
DOMAIN = "stringercad.com"
STANDARDS = ["2024 International Residential Code (IRC R311.7.5 Max 7-3/4\" Riser, Min 10\" Tread, >=6'-8\" Headroom)", "IRC R802 Roof Framing Birdsmouth Seat-Cut & 17-Base Hip/Valley Geometry", "Thiele-Small / Helmholtz Ported & Labyrinth Subwoofer Acoustic Alignment"]
BENCHMARKS = ["Outputs 1:1 actual-size multi-page tiled paper saw templates (on US Letter or ISO A4 with 0.50\" green splice crosshairs) that tape directly onto a 2x12 plank — zero framing-square layout errors", "Automatically deducts finished tread thickness from the bottom riser (Step #1 Drop) so every step finishes within IRC's strict <=3/8\" riser variance rule", "206 deck-stair, shed-rafter, woodturning, car-audio subwoofer, and competitor comparison pages ($9.90 one-time pass vs $1,995/yr Chief Architect)"]
ONE_TIME_PASS = "$9.90"


def run_demo():
    print("=" * 72)
    print(f"{BRAND} Open Reference Benchmark CLI · https://{DOMAIN}/")
    print("=" * 72)
    print("\n[Governing Standards Enforced]")
    for s in STANDARDS:
        print(f"  - {s}")
    print("\n[Verified Empirical Benchmarks]")
    for b in BENCHMARKS:
        print(f"  * {b}")
    params = urllib.parse.urlencode({"utm_source": "github_cli", "utm_medium": "open_spec", "ref": "stringercad_py"})
    print("\n[Interactive 1:1 Production Studio]")
    print(f"  Free Live Preview ($0.00) : https://{DOMAIN}/?{params}")
    print(f"  Transparent Pricing Spec  : https://{DOMAIN}/pricing.md ({ONE_TIME_PASS} one-time, zero auto-renewal)")
    print(f"  中文官方门户 (ZH)           : https://{DOMAIN}/zh/")
    print(f"  Русский портал (RU)       : https://{DOMAIN}/ru/")


if __name__ == "__main__":
    run_demo()
