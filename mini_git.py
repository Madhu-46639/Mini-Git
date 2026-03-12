import os
import hashlib
import datetime

REPO_DIR = ".minigit"
COMMITS_DIR = os.path.join(REPO_DIR, "commits")
STAGE_FILE = os.path.join(REPO_DIR, "stage.txt")
LOG_FILE = os.path.join(REPO_DIR, "log.txt")


def init():
    if not os.path.exists(REPO_DIR):
        os.makedirs(COMMITS_DIR)

        with open(STAGE_FILE, "w") as f:
            pass

        with open(LOG_FILE, "w") as f:
            pass

        print("Initialized empty MiniGit repository")
    else:
        print("Repository already exists")


def add(filename):

    if not os.path.exists(filename):
        print("File not found")
        return

    with open(STAGE_FILE, "a") as f:
        f.write(filename + "\n")

    print(filename, "added to staging area")


def commit(message):

    if not os.path.exists(STAGE_FILE):
        print("Repository not initialized")
        return

    with open(STAGE_FILE, "r") as f:
        files = f.read().splitlines()

    if not files:
        print("Nothing to commit")
        return

    commit_id = hashlib.md5(str(datetime.datetime.now()).encode()).hexdigest()

    commit_path = os.path.join(COMMITS_DIR, commit_id)
    os.makedirs(commit_path)

    for file in files:
        if os.path.exists(file):
            with open(file, "r") as src:
                content = src.read()

            with open(os.path.join(commit_path, file), "w") as dest:
                dest.write(content)

    with open(LOG_FILE, "a") as log:
        log.write(commit_id + " : " + message + "\n")

    open(STAGE_FILE, "w").close()

    print("Committed:", message)


def log():

    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            print("\nCommit History\n")
            print(f.read())


while True:

    command = input("minigit> ").split()

    if not command:
        continue

    if command[0] == "init":
        init()

    elif command[0] == "add":
        add(command[1])

    elif command[0] == "commit":
        message = " ".join(command[1:])
        commit(message)

    elif command[0] == "log":
        log()

    elif command[0] == "exit":
        break

    else:
        print("Unknown command")
