# Linux Exercises (Terminal Labs)

Run these directly in your terminal — not in a notebook. No solutions file; check each result against [`../Linux/`](../Linux/README.md)'s relevant section.

## Beginner

1. Navigate to this repository's root, then to `ResNet18/`, using only relative paths — no absolute paths.
2. Use `find` to list every `.ipynb` file in this repository, then use `grep -r` to find every file containing the word "mlflow".
3. Use `du -sh */ | sort -rh | head -5` from the repository root and identify the 5 largest top-level folders.

## Intermediate

4. Write the archiving bash script from [`../Linux/04-bash-scripting-and-troubleshooting.md`](../Linux/04-bash-scripting-and-troubleshooting.md), run `../ResNet18/train.py` through it, and confirm the outputs were correctly archived with a timestamped folder name.
5. Start `../ResNet18/app.py` with `streamlit run`, use `ps aux | grep streamlit` to find its process ID, then stop it with a plain `kill` (not `kill -9`) and confirm it shut down.
6. Set an environment variable for an MLflow tracking URI, confirm it's visible with `echo`, then open a new terminal and confirm it's NOT visible there (demonstrating environment variables don't persist across sessions by default).

## Advanced

7. Deliberately remove `set -e` from your exercise-4 script, introduce a command that will fail, and observe how the script's behavior differs from the `set -e` version.
8. Use `curl` to manually test every endpoint of `../fast/main.py` while it's running via `uvicorn`, without using the `/docs` UI or any Python test code.
9. Use `journalctl` (if you have a relevant systemd service running, e.g. Docker) to find and read its recent logs, filtering to error-level messages only.
