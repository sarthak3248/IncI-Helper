# IncidentIQ

Agentic AI Incident Investigation and Resolution Copilot.

## Overview

IncidentIQ is an AI-powered incident investigation platform
designed to analyze application logs, infrastructure metrics,
deployment history and technical knowledge bases to identify
likely root causes with supporting evidence.

## Project Status

Under active development.

Current version: 0.1.0

## Technology Stack

- Python
- FastAPI
- Pydantic
- Pytest
- uv

## Getting Started

### Install dependencies

    uv sync

### Configure environment

Create a .env file using .env.example.

### Start the application

    uv run uvicorn incidentiq.main:app --reload

### Run tests

    uv run pytest -v

## API Documentation

Available at localhost:8000/docs when running locally.

## Roadmap

- [x] Project foundation
- [x] Incident management API
- [ ] Hybrid RAG pipeline
- [ ] Agentic investigation workflow
- [ ] MCP integration
- [ ] Evidence verification
- [ ] Human approval
- [ ] Evaluation and observability
- [ ] Cloud deployment

## Dataset

The current implementation uses simulated incident data.