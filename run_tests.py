import subprocess
import sys
import os

def run_unit_tests():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/unit/", "-v", "--tb=short"],
        cwd=os.path.dirname(__file__)
    )
    return result.returncode


def run_integration_tests():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/integration/", "-v", "--tb=short"],
        cwd=os.path.dirname(__file__)
    )
    return result.returncode


def run_regression_tests():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/unit/", "-v", "--tb=short"],
        cwd=os.path.dirname(__file__)
    )
    return result.returncode


def run_all_tests():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/", "-v", "--tb=short"],
        cwd=os.path.dirname(__file__)
    )
    return result.returncode


if __name__ == "__main__":
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "unit":
            exit_code = run_unit_tests()
        elif command == "integration":
            exit_code = run_integration_tests()
        elif command == "regression":
            exit_code = run_regression_tests()
        elif command == "all":
            exit_code = run_all_tests()
        else:
            print("Usage: python run_tests.py [unit|integration|regression|all]")
            exit_code = 1
    else:
        # Default: run all tests
        exit_code = run_all_tests()
    
    sys.exit(exit_code)
