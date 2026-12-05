# AI-Powered DevOps Incident Response Agent

An intelligent, read-only DevOps incident investigation platform designed to monitor, analyze, and troubleshoot containerized applications.

The initial integration target is **AutoHub**, an existing Python Flask application deployed using Docker and Gunicorn.

## 1. Project Overview

The AI-Powered Dev:Ops Incident Response Agent aims to automate the initial stages of DevOps incident investigation.

Instead of manually checking container status, inspecting logs, testing application endpoints, and correlating errors, the agent will collect operational evidence and use an AI-powered workflow to identify potential root causes and recommend corrective actions.

The platform will operate independently of the AutoHub application.

**Primary objective:** Build an intelligent incident investigation system that can collect operational signals, analyze failures, identify likely root causes, and generate structured incident reports.

## 2. Key Objectives

- Collect Docker container status and operational information.
- Retrieve application and container logs.
- Perform application-level HTTP health checks.
- Inspect container configuration and runtime information.
- Identify application errors and infrastructure-related symptoms.
- Correlate multiple operational signals.
- Generate AI-assisted root-cause analysis.
- Recommend corrective and preventive actions.
- Generate structured incident investigation reports.

## 3. Target Architecture

The platform will consist of the following components:

### AutoHub Application
- Existing Python Flask application.
- Runs using Gunicorn.
- Containerized using Docker.
- Exposes the application on port 5001.
- Serves as the initial monitoring and investigation target.

### DevOps MCP Server
Provides controlled operational tools to the incident investigation agent.

Planned MCP tools:

- `get_container_status`
- `get_container_logs`
- `check_application_health`
- `get_container_inspect`
- `get_recent_deployment_information`

### FastAPI Service
Provides REST APIs for:
- Starting incident investigations.
- Retrieving investigation results.
- Accessing structured incident reports.

### LangGraph Workflow
Coordinates the investigation process.

Planned workflow stages:

1. Incident initialization.
2. Operational evidence collection.
3. Log and error analysis.
4. Root-cause hypothesis generation.
5. Evidence-based recommendation generation.
6. Incident report creation.

### LLM Integration
An existing LLM API will be used to support:
- Log interpretation.
- Error correlation.
- Root-cause hypothesis generation.
- Remediation recommendations.
- Incident summarization.

No LLM model training is planned for the initial implementation.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Existing application | Flask |
| API framework | FastAPI |
| Workflow orchestration | LangGraph |
| Operational tool integration | Official MCP Python SDK |
| AI analysis | LLM API |
| Containerization | Docker |
| Deployment environment | Ubuntu VM |
| Source control | Git and GitHub |
| CI/CD | Planned: GitHub Actions |

CrewAI may be evaluated later if it provides a meaningful capability beyond the LangGraph workflow.

## 5. Security Principles

The initial implementation will follow a read-only operational model.

Security requirements:

- Restrict investigation to explicitly approved containers.
- Allowlist permitted operational tools and operations.
- Do not expose arbitrary shell execution.
- Do not provide unrestricted Docker socket access to the agent API.
- Use a narrowly privileged host-side helper or appropriately constrained Docker API proxy.
- Keep API keys and credentials outside source control.
- Require explicit human approval before any operational change.

The initial agent will generate recommendations only. It will not automatically restart containers, modify deployments, or delete resources.

## 6. Initial Investigation Target

**Application:** AutoHub

**Runtime:** Docker

**Container name:** `autohub-container`

**Docker image:** `daunix02/autohub:1.0_28112026`

**Application endpoint:** `http://localhost:5001/cars`

**Application framework:** Flask

**Application server:** Gunicorn

**Deployment environment:** Ubuntu VM running inside UTM on macOS.

The existing AutoHub application must remain functional throughout agent development.

## 7. Planned Repository Structure

```text
devops-agent/
│
├── src/
│   ├── api/
│   ├── graph/
│   ├── mcp_server/
│   │   └── tools/
│   ├── services/
│   ├── schemas/
│   └── config/
│
├── tests/
│   ├── unit/
│   └── integration/
│
├── reports/
├── docs/
│
├── requirements.txt
├── Dockerfile
├── .env.example
├── .gitignore
└── README.md
```

## 8. Development Roadmap

| Phase | Deliverable |
|---|---|
| Phase 1 | Project foundation and configuration |
| Phase 2 | Controlled Docker operational collector |
| Phase 3 | MCP server and read-only tools |
| Phase 4 | FastAPI incident investigation API |
| Phase 5 | LangGraph investigation workflow |
| Phase 6 | LLM-powered analysis and recommendations |
| Phase 7 | Structured incident reporting |
| Phase 8 | Docker packaging and Ubuntu deployment |
| Phase 9 | Integration testing and portfolio documentation |
| Phase 10 | CI/CD automation and future enhancements |

## 9. Development and Deployment Strategy

Development will primarily happen on macOS.

The workflow will be:

1. Develop Python components locally.
2. Perform unit and integration testing.
3. Package the agent as a Docker image.
4. Publish versioned images to Docker Hub.
5. Deploy the agent on the Ubuntu VM.
6. Integrate with the existing AutoHub container.
7. Validate incident investigation against real application behavior.

The agent will be deployed independently of AutoHub to maintain separation of responsibilities.

## 10. Expected Outcome

The completed project will demonstrate an AI-assisted DevOps incident investigation platform capable of:

- Observing application and container health.
- Collecting operational evidence.
- Detecting common failure patterns.
- Correlating errors across available signals.
- Generating evidence-based root-cause hypotheses.
- Recommending remediation actions.
- Producing structured incident reports.
- Maintaining human control over operational changes.

**Project status:** Initial development and architecture implementation.

**Guiding principle:** Observe → Hypothesis → Evidence → Test → Root Cause → Fix → Verify → Document.