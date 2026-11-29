import subprocess
import sys

def test_cli_runs_correctly():
    result = subprocess.run(
        [sys.executable, "main.py", "--n", "10", "--window", "3", "--benchmark"],
        capture_output=True, text=True
    )
    assert result.returncode == 0
    assert "ПРОВЕРКА: Обе реализации SMA" in result.stdout
    assert "Замер времени выполнения" in result.stdout