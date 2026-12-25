# Use a small official Python base image
FROM python:3.12-slim

# Set the working directory inside the image
WORKDIR /app

# Copy the application source code into the image
COPY app/app.py .

# Document the port used by the application
EXPOSE 8000

# Start the web server when the container runs
CMD ["python", "app.py"]
