FROM ubuntu:24.04

RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc libc6-dev libgomp1 python3 vim-tiny \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /work
CMD ["bash"]
