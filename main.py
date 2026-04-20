from fastapi import FastAPI
import subprocess

app = FastAPI()


def run_playbook(playbook_name: str):
    result = subprocess.run(
        ["ansible-playbook", "-i", "inventory", playbook_name],
        capture_output=True,
        text=True
    )

    clean_output = ""
    for line in result.stdout.split("\n"):
        if '"msg":' in line:
            clean_output = line.replace('"msg":', '').strip().strip('"')

    if not clean_output:
        clean_output = result.stdout.strip()

    return {
        "returncode": result.returncode,
        "stdout": clean_output,
        "stderr": result.stderr
    }


@app.get("/actions")
def get_actions():
    return {
        "actions": [
            {"id": "ping", "label": "Ping localhost"},
            {"id": "status", "label": "Status serveur"},
            {"id": "disk", "label": "Espace disque"},
            {"id": "cpu", "label": "CPU / Charge"},
            {"id": "memory", "label": "Mémoire"}
        ]
    }


@app.post("/run/ping")
def run_ping():
    return run_playbook("ping.yml")


@app.post("/run/status")
def run_status():
    return run_playbook("status.yml")


@app.post("/run/disk")
def run_disk():
    return run_playbook("disk.yml")


@app.post("/run/cpu")
def run_cpu():
    return run_playbook("cpu.yml")


@app.post("/run/memory")
def run_memory():
    return run_playbook("memory.yml")

