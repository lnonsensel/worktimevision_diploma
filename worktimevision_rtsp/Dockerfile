FROM python:3.12-slim

RUN apt-get update && apt-get install -y \
    libgstreamer1.0-dev \
    libgstrtspserver-1.0-dev \
    gstreamer1.0-plugins-base \
    gstreamer1.0-plugins-good \
    gstreamer1.0-plugins-bad \
    gstreamer1.0-plugins-ugly \
    gstreamer1.0-libav \
    libopencv-dev \
    libglib2.0-dev \
    libcairo2-dev \
    gir1.2-gst-rtsp-server-1.0 \
    && rm -rf /var/lib/apt/lists/*

RUN pip install opencv-python-headless numpy PyGObject

COPY rtsp_server.py /app/rtsp_server.py
WORKDIR /app

CMD ["python", "server.py"]