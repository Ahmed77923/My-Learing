# Docker Exercises

No solutions file — these are hands-on labs; check your work against [`../Docker/`](../Docker/README.md)'s relevant section.

## Beginner

1. Write a `.dockerignore` for this actual repository, excluding `mlruns/`, `data/`, `__pycache__/`, and `*.pt` files.
2. Build a minimal Dockerfile for `../Sourse/` (it already has its own `requirements.txt`) and run it with `docker run --rm`.
3. Run `docker ps`, `docker images`, and `docker logs` against a container you've started, and explain what each command showed you.

## Intermediate

4. Containerize `../fast/` following [`../Docker/04-containerizing-python-fastapi-and-ml.md`](../Docker/04-containerizing-python-fastapi-and-ml.md), run it with the correct `-p` mapping, and verify it with `curl` from your host machine (not from inside the container).
5. Deliberately bind to `127.0.0.1` instead of `0.0.0.0` inside the container and confirm the service becomes unreachable from the host, demonstrating that specific common mistake directly.
6. Write a multi-stage Dockerfile for `../fast/` reducing the final image size, and compare `docker images`' reported size before and after.

## Advanced

7. Write a `docker-compose.yml` running `../fast/`'s API alongside an MLflow server container, with `depends_on` correctly ordering their startup.
8. Containerize `../ResNet18/app.py`'s inference logic with the model checkpoint bind-mounted (not baked into the image) as `:ro`, and confirm a newly-trained checkpoint can be swapped in without rebuilding the image.
9. If you have a GPU, run your Project 1 ResNet18 training script inside a container with `--gpus all` and confirm `torch.cuda.is_available()` returns `True` inside the container.
