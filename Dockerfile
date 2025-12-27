# loading the base slim image with version
FROM python:3.10-slim 

# making the working directory of image
WORKDIR /app

## copying dependencies file to present working directory '.'
COPY requirements.txt .
# installing the packages, --no-cache-dir → Don’t store temporary files
RUN pip install --no-cache-dir -r requirements.txt

# copying fast api app to present WD
COPY app.py .

#copying all contents
# COPY . /app

# copying the model
COPY "model.pkl" .

# exposing port for fast api: •	EXPOSE → Declare a port, •	FastAPI runs on port 8000 by default.
# •	This tells Docker: “My app listens here.”
EXPOSE 80

#entering command to run fast api
# “Start my FastAPI server when the container runs.”
# •	CMD → Command to run when container starts
# •	uvicorn → ASGI server
# •	app:app
# o	First app → app.py
# o	Second app → FastAPI instance
# •	--host 0.0.0.0 → Accept traffic from anywhere
# •	--port 80 → Run on port 80

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "80"]



