# Use official Python 3.12 runtime as a parent image
FROM python:3.12-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

# Set work directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# Copy project files
COPY app.py .
COPY static/ ./static/
COPY templates/ ./templates/

# Expose Flask port
EXPOSE 5000

# Set Flask environment
ENV FLASK_APP=app.py \
    FLASK_ENV=production

# Run the Flask app
CMD ["python", "app.py"]
