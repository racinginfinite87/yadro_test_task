FROM ubuntu:22.04

# Устанавливаем зависимости: python3, pip, очищаем кэш после установки
RUN apt update && apt install -y \
    python3 \
    python3-pip \
    && rm -rf /var/lib/apt/lists/* 

# Устанавливаем requests
RUN pip3 install requests

WORKDIR /app

COPY script.py .

CMD ["python3", "script.py"]
