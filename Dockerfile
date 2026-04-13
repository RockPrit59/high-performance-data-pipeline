# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set the working directory in the container
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Set the Python path so it can find the 'src' folder
ENV PYTHONPATH=/app

# Run the application
CMD ["python", "src/api/main.py"]