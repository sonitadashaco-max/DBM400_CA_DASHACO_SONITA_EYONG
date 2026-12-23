#!/bin/bash

#Move to the project directory
PROJECT_DIR="(cd "(dirname "$0")/.." && pwd)"

cd "$PROJECT_DIR" || exit 1

#Activate the Linux virtual environment
source .venv/bin/activate

#Run all four monitoring collectors
python -c "
from app.collectors.runner import run_all_checks

results = run_all_checks()

for name, result in results.items():
    print(f'{name}: {result}')
"