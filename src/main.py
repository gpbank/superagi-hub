"""SuperAGI Hub — starter scaffold."""

from datetime import datetime


def run_agent(task: str) -> str:
    return f"[SuperAGI Hub] task accepted: {task}"


if __name__ == '__main__':
    now = datetime.utcnow().isoformat()
    print(f"SuperAGI Hub started at {now}Z")
    print(run_agent('demo'))
