FROM python:3.10

WORKDIR /app

# Install system packages
RUN apt-get update && apt-get install -y \
    git \
    gcc \
    g++ \
    cmake \
    make \
    build-essential \
    wget \
    libsndfile1 \
    portaudio19-dev \
    pulseaudio-utils \
    alsa-utils \
    ffmpeg \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Show compiler version for debugging
RUN g++ --version && cmake --version

# Install Python dependencies
COPY ./src/requirements.txt .
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY ./src /app/src

# Set PYTHONPATH
ENV PYTHONPATH=/app/src

CMD ["python3", "-m", "main.main"]