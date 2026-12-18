
import json
import hashlib
import sys
from pathlib import Path
from datetime import datetime

college_folder = Path("college_fest")
minigit_folder = college_folder / ".minigit"

minigit_folder.mkdir(parents=True, exist_ok=True)

commits_file = minigit_folder / "commits.json"
staged_file = minigit_folder / "staged.json"

if not commits_file.exists():
    commits_file.write_text("[]")

if not staged_file.exists():
    staged_file.write_text("{}")


def load_commits():
    return json.loads(commits_file.read_text())


def save_commits(data):
    commits_file.write_text(json.dumps(data, indent=4))


def add(filename):
    file_path = college_folder / filename

    if not file_path.exists():
        print("File not found!")
        return

    staged = json.loads(staged_file.read_text())
    staged[filename] = file_path.read_text()
    staged_file.write_text(json.dumps(staged, indent=4))

    print("File added successfully!")


def commit(message):
    staged = json.loads(staged_file.read_text())

    if not staged:
        print("Nothing to commit!")
        return

    commits = load_commits()
    date = datetime.now().isoformat()

    content = json.dumps({
        "date": date,
        "message": message,
        "files": staged
    }, sort_keys=True)

    commit_id = hashlib.sha1(content.encode()).hexdigest()[:7]

    new_commit = {
        "id": commit_id,
        "date": date,
        "message": message,
        "files": staged
    }

    commits.append(new_commit)
    save_commits(commits)
    staged_file.write_text("{}")

    print("Commit created successfully!")
    print("Commit ID:", commit_id)


def log():
    for item in reversed(load_commits()):
        print("commit", item["id"])
        print("Date:", item["date"])
        print("Message:", item["message"])
        print("--------------------")


def push(remote_folder):
    remote = Path(remote_folder)
    remote.mkdir(parents=True, exist_ok=True)

    for item in load_commits():
        path = remote / (item["id"] + ".json")
        path.write_text(json.dumps(item, indent=4))

    print("Push successful!")


def pull(remote_folder):
    remote = Path(remote_folder)

    if not remote.exists():
        print("Remote folder not found!")
        return

    commits = load_commits()

    for file in remote.glob("*.json"):
        item = json.loads(file.read_text())

        if not any(c["id"] == item["id"] for c in commits):
            commits.append(item)

    save_commits(commits)

    if commits:
        latest = max(commits, key=lambda x: x["date"])

        for filename, content in latest["files"].items():
            (college_folder / filename).write_text(content)

    print("Pull successful!")


if __name__ == "__main__":
    command = sys.argv[1]

    if command == "add":
        add(sys.argv[2])
    elif command == "commit":
        commit(" ".join(sys.argv[2:]))
    elif command == "log":
        log()
    elif command == "push":
        push(sys.argv[2])
    elif command == "pull":
        pull(sys.argv[2])
