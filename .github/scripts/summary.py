"""Turns a JUnit XML report into a Markdown table for the GitHub Actions job summary."""
import sys
import xml.etree.ElementTree as ET


def main(path: str) -> None:
    root = ET.parse(path).getroot()
    suite = root if root.tag == "testsuite" else root.find("testsuite")
    total = int(suite.get("tests", 0))
    failures = int(suite.get("failures", 0)) + int(suite.get("errors", 0))
    skipped = int(suite.get("skipped", 0))
    passed = total - failures - skipped
    duration = float(suite.get("time", 0))

    status = "✅ All checks passed" if failures == 0 else f"❌ {failures} failed"
    print(f"## Test results — {status}\n")
    print("| Total | ✅ Passed | ❌ Failed | ⚠️ Skipped / xfail (known bugs) | ⏱ Time |")
    print("|---|---|---|---|---|")
    print(f"| {total} | {passed} | {failures} | {skipped} | {duration:.1f}s |\n")

    rows = []
    for case in suite.iter("testcase"):
        name = f"{case.get('classname', '').split('.')[-1]}::{case.get('name')}"
        if case.find("failure") is not None or case.find("error") is not None:
            rows.append(f"| ❌ | `{name}` |")
        elif case.find("skipped") is not None:
            reason = case.find("skipped").get("message", "")
            rows.append(f"| ⚠️ | `{name}` — {reason} |")
    if rows:
        print("| | Test |")
        print("|---|---|")
        print("\n".join(rows))


if __name__ == "__main__":
    main(sys.argv[1])
