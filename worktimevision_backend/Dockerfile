FROM python:3.12-slim-bookworm

RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    nodejs \
    npm \
    chromium \
    wget \
    ca-certificates \
    fonts-liberation \
    libasound2 \
    libatk-bridge2.0-0 \
    libatk1.0-0 \
    libcups2 \
    libdbus-1-3 \
    libdrm2 \
    libgbm1 \
    libnspr4 \
    libnss3 \
    libxcomposite1 \
    libxdamage1 \
    libxrandr2 \
    xdg-utils \
    libu2f-udev \
    libvulkan1 \
    libxss1 \
    libxtst6 \
    --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

# Установка mermaid-cli (mmdc)
RUN npm install -g @mermaid-js/mermaid-cli

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt 
# --extra-index-url https://download.pytorch.org/whl/cpu

ENV PUPPETEER_EXECUTABLE_PATH=/usr/bin/chromium 
ENV PUPPETEER_CONFIG='{"args": ["--no-sandbox"]}'
ENV PUPPETEER_ARGS="--no-sandbox"
WORKDIR /app
COPY . .
EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]