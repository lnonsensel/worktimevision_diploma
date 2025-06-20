# Stage 1: Builder with Conda
FROM python:3.12-slim-bookworm AS builder

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    wget \
    && rm -rf /var/lib/apt/lists/*



# Install Miniconda
ENV CONDA_DIR=/opt/conda
RUN wget -q https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O miniconda.sh && \
    bash miniconda.sh -b -p $CONDA_DIR && \
    rm miniconda.sh
ENV PATH=$CONDA_DIR/bin:$PATH

# Create Conda environment
RUN conda create -n myenv python=3.12
SHELL ["conda", "run", "-n", "myenv", "/bin/bash", "-c"]

# Install PyTorch CPU with Conda
RUN conda install pytorch==2.5.1 torchvision==0.20.1 torchaudio==2.5.1 cpuonly -c pytorch

# Copy requirements and install Python dependencies
COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt && \
#     pip uninstall -y torch torchvision nvidia-* triton


RUN /bin/sh -c "pip install --no-cache-dir -r requirements.txt && \
    pip uninstall -y torch torchvision triton && \
    pip freeze | grep -E '^nvidia-' | xargs pip uninstall -y"

# Stage 2: Final image
FROM python:3.12-slim-bookworm

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Copy Conda environment from builder
COPY --from=builder /opt/conda /opt/conda
ENV PATH=/opt/conda/envs/myenv/bin:$PATH

# Set up application
WORKDIR /app
COPY . .
EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]