import sys
import os

def verify():
    print("Verifying Trafficano AI project structure...")

    expected_modules = [
        "src.data_collector",
        "src.analytics_engine",
        "src.creative_generator",
        "src.reporting_module",
        "src.database",
        "src.database.models"
    ]

    all_passed = True
    for module in expected_modules:
        try:
            __import__(module)
            print(f"[OK] Module {module} is importable.")
        except ImportError as e:
            print(f"[FAIL] Module {module} failed to import: {e}")
            all_passed = False

    if all_passed:
        print("\nProject structure and modules verified successfully.")
        sys.exit(0)
    else:
        print("\nVerification failed.")
        sys.exit(1)

if __name__ == "__main__":
    verify()
