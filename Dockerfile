# Stage 1: Build the React frontend
FROM node:20-alpine AS frontend-builder

WORKDIR /app/frontend
# Copy package files and install dependencies
COPY frontend/package*.json ./
RUN npm install

# Copy frontend source code and build
COPY frontend/ ./
RUN npm run build

# Stage 2: Build the FastAPI backend and serve
FROM python:3.11-slim

WORKDIR /app

# Install backend dependencies
COPY backend/requirements.txt ./backend/
RUN pip install --no-cache-dir -r backend/requirements.txt

# Copy backend code
COPY backend/ ./backend/

# Copy built frontend from Stage 1
COPY --from=frontend-builder /app/frontend/dist ./frontend/dist

# Expose the port (Cloud Run sets PORT environment variable)
ENV PORT=8080
EXPOSE $PORT

# Set PYTHONPATH so absolute imports in main.py work correctly
ENV PYTHONPATH=/app/backend

# Start the application using Uvicorn
# We use the shell form to allow environment variable expansion
CMD uvicorn backend.main:app --host 0.0.0.0 --port $PORT
