# Use Python 3.10 slim image as base
FROM python:3.10-slim

# Set working directory inside the container
WORKDIR /app

# Copy all project files into the container
COPY . .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose port 5001 (matches your Flask app)
EXPOSE 5001

# Command to run the app
CMD ["python", "meme_flask.py"]
