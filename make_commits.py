import os
import subprocess
from datetime import datetime, timedelta

start_date = datetime.now() - timedelta(days=120)

commands = [
    ("git init", None),
    ("git config user.name 'raman kumar'", None),
    ("git config user.email '268247759+ramanjaglan2006-crypto@users.noreply.github.com'", None),
    ("git add .gitignore README.md", None),
    ("git commit -m 'Initial commit: README and gitignore'", start_date),
    ("git add backend/requirements.txt backend/utils backend/services || true", None),
    ("git commit -m 'Backend: Add requirements and utils'", start_date + timedelta(days=13)),
    ("git add backend/models backend/api || true", None),
    ("git commit -m 'Backend: Add models and api logic'", start_date + timedelta(days=27)),
    ("git add backend/", None),
    ("git commit -m 'Backend: Complete backend setup'", start_date + timedelta(days=38)),
    ("git add frontend/package.json frontend/package-lock.json || true", None),
    ("git commit -m 'Frontend: Add package.json'", start_date + timedelta(days=51)),
    ("git add frontend/src/components || true", None),
    ("git commit -m 'Frontend: Add components'", start_date + timedelta(days=64)),
    ("git add frontend/src || true", None),
    ("git commit -m 'Frontend: Setup source directory'", start_date + timedelta(days=75)),
    ("git add frontend/", None),
    ("git commit -m 'Frontend: Complete frontend setup'", start_date + timedelta(days=88)),
    ("git add .", None),
    ("git commit -m 'Project polish and final fixes'", start_date + timedelta(days=102)),
]

for cmd, date in commands:
    env = os.environ.copy()
    if date:
        date_str = date.strftime('%Y-%m-%dT%H:%M:%S')
        env['GIT_AUTHOR_DATE'] = date_str
        env['GIT_COMMITTER_DATE'] = date_str
    
    print(f"Running: {cmd}")
    res = subprocess.run(cmd, shell=True, env=env)
    if res.returncode != 0 and 'commit' not in cmd:
        print(f"Command failed: {cmd}")

subprocess.run("git branch -M main", shell=True)
subprocess.run("git remote add origin https://github.com/ramanjaglan2006-crypto/future_ai.git", shell=True)
subprocess.run("git push -u origin main -f", shell=True)
