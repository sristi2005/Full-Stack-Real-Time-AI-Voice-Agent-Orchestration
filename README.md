# AI Voice Orchestration Platform

## Overview

**AI Voice Orchestration Platform** is a professional-grade, real-time AI Voice Assistant system engineered to orchestrate intelligent voice interactions using VAPI.

Unlike traditional low-code AI voice builders, this project emphasizes a **custom engineering architecture** to demonstrate production-oriented software design, scalable API integration, and real-time communication workflows.

The platform combines a high-performance **FastAPI backend**, a modern **Next.js frontend**, and **VAPI voice orchestration** to deliver seamless conversational AI experiences with complete control over business logic, extensibility, and system architecture.

# Features

* Real-time AI voice orchestration powered by VAPI
* End-to-end full-stack architecture using FastAPI and Next.js
* Custom-engineered backend replacing low-code AI builders
* RESTful API design with FastAPI
* SQLAlchemy ORM integration for structured data management
* Responsive and modern frontend UI built with React + TypeScript
* Modular mono-repo architecture for scalability and maintainability
* Clean separation of frontend, backend, and external integrations
* Environment-based configuration management
* Extensible architecture for future integrations (CRM, analytics, logging, RAG pipelines, etc.)
* Professional project structure suitable for production-scale applications

---

# Tech Stack

## Frontend

* Next.js (App Router)
* React
* TypeScript
* Vanilla CSS
* Fetch API

## Backend

* Python 3
* FastAPI
* SQLAlchemy
* SQLite
* Pydantic
* Uvicorn

## External APIs & Services

* VAPI (AI Voice Orchestration)
* OpenAI-compatible LLM integrations
* Voice transcription and synthesis pipelines

---

# Project Architecture

The system follows a modular client-server architecture with real-time voice orchestration capabilities.

```text
┌──────────────────────┐
│      Frontend        │
│   Next.js + React    │
│  Responsive UI Layer │
└──────────┬───────────┘
           │ HTTP/API Calls
           ▼
┌──────────────────────┐
│      FastAPI API     │
│  Business Logic/API  │
│ SQLAlchemy + SQLite  │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│        VAPI          │
│ AI Voice Orchestration│
│  Real-Time Calls     │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│      AI Models       │
│   Voice + LLM Stack  │
└──────────────────────┘
```

### Workflow

1. The user interacts with the Next.js frontend.
2. The frontend communicates with the FastAPI backend via REST APIs.
3. The backend manages application logic, database operations, and VAPI integrations.
4. VAPI orchestrates real-time voice communication and AI interactions.
5. AI-generated responses are streamed back through the platform.

---

# Getting Started

## Prerequisites

Before running the project locally, ensure the following are installed:

### Backend Requirements

* Python 3.11+
* pip
* virtualenv (recommended)

### Frontend Requirements

* Node.js 18+
* npm or yarn

### External Services

* VAPI Account
* OpenAI-compatible API key (if required)

---

# Installation

## 1. Clone the Repository

```bash
git clone ttps://github.com/sristi2005/Full-Stack-Real-Time-AI-Voice-Agent-Orchestration.git

cd ai-voice-orchestration-platform
```

---

# Backend Setup

## Navigate to Backend Directory

```bash
cd backend
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Configure Environment Variables

Create a `.env` file inside the `backend` directory:

```env
VAPI_API_KEY=your_vapi_api_key
OPENAI_API_KEY=your_openai_api_key
DATABASE_URL=sqlite:///./voice_assistant.db
```

## Run FastAPI Server

```bash
uvicorn main:app --reload
```

Backend will run on:

```text
http://localhost:8000
```

---

# Frontend Setup

## Navigate to Frontend Directory

```bash
cd frontend
```

## Install Dependencies

```bash
npm install
```

## Configure Environment Variables

Create a `.env.local` file:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_VAPI_PUBLIC_KEY=your_vapi_public_key
```

## Run Development Server

```bash
npm run dev
```

Frontend will run on:

```text
http://localhost:3000
```

---

# Project Structure

```text
ai-voice-orchestration-platform/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── routes/
│   │   ├── voice.py
│   │   ├── assistant.py
│   │   └── analytics.py
│   │
│   ├── services/
│   │   ├── vapi_service.py
│   │   ├── llm_service.py
│   │   └── transcription_service.py
│   │
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── page.tsx
│   │   │   ├── layout.tsx
│   │   │   └── globals.css
│   │   │
│   │   ├── components/
│   │   │   ├── VoiceAssistant.tsx
│   │   │   ├── Dashboard.tsx
│   │   │   └── Navbar.tsx
│   │   │
│   │   ├── services/
│   │   │   └── api.ts
│   │   │
│   │   └── styles/
│   │       └── voice-assistant.css
│   │
│   ├── package.json
│   ├── next.config.js
│   └── tsconfig.json
│
├── README.md
└── .gitignore
```

---

# Acknowledgments

* [VAPI AI](https://vapi.ai?utm_source=chatgpt.com) for real-time AI voice orchestration
* [FastAPI](https://fastapi.tiangolo.com/?utm_source=chatgpt.com) for the backend framework
* [Next.js](https://nextjs.org/?utm_source=chatgpt.com) for the frontend framework
* [SQLAlchemy](https://www.sqlalchemy.org/?utm_source=chatgpt.com) for ORM support
* [OpenAI Platform](https://platform.openai.com/?utm_source=chatgpt.com) for LLM capabilities
