import subprocess


def run_command(command, timeout=30, cwd=None, max_output=10000):
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=timeout,
            cwd=cwd,
        )
        stdout, stderr = result.stdout, result.stderr
        return {
            "command": command,
            "returncode": result.returncode,
            "stdout": stdout[:max_output],
            "stderr": stderr[:max_output],
            "truncated": len(stdout) > max_output or len(stderr) > max_output,
        }
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"Command timed out after {timeout} seconds: {command}")
    except Exception as e:
        raise RuntimeError(f"Error running command '{command}': {e}")
