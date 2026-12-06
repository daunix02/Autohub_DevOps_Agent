# AutoHub Infra Agent

**AI-Powered DevOps Incident Investigation and Response System**

## Overview

AutoHub Infra Agent is an AI-powered DevOps assistant designed to investigate infrastructure and application incidents in containerized environments.

The project integrates with an existing AutoHub Flask application running inside Docker on an Ubuntu virtual machine.

It collects infrastructure and application-level evidence, analyzes potential failures, identifies probable root causes, and generates structured incident reports with recommended remediation steps.

The initial implementation follows a **read-only investigation model**. The agent can inspect infrastructure and recommend corrective actions but cannot independently modify containers, deployments, or host configurations.

## Architecture

The system consists of five major components:

1. **AutoHub Application:** Existing Flask application deployed as a Docker container.
2. **MCP Infrastructure Server:** Exposes approved infrastructure inspection tools through the Model Context Protocol.
3. **FastAPI Service:** Provides HTTP endpoints for submitting incident investigation requests.
4. **LangGraph Agent:** Orchestrates the incident investigation workflow and manages its execution state.
5. **LLM Integration:** Analyzes collected evidence, identifies probable root causes, and generates incident reports.

## Technology Stack

- Python
- Docker SDK for Python
- Model Context Protocol (MCP)
- LangGraph
- FastAPI
- Large Language Model API
- Pytest
- Docker
- GitHub Actions (planned)

## Core Capabilities

- Docker container status inspection
- Container log collection
- Application health checks
- Infrastructure information gathering
- Evidence-based incident analysis
- Probable root-cause identification
- Incident severity classification
- Remediation recommendations
- Structured incident reporting

## Investigation Workflow

1. Receive an incident investigation request.
2. Inspect the target Docker container.
3. Collect recent application and container logs.
4. Perform application health checks.
5. Analyze collected evidence.
6. Identify probable root causes and incident severity.
7. Generate a structured incident report.
8. Return recommendations for human review.

## Security Design

The initial implementation follows these principles:

- Read-only infrastructure investigation.
- Approved and allowlisted Docker operations.
- No arbitrary shell execution.
- No unrestricted Docker socket access from the agent API.
- Secure handling of credentials and API keys.
- Human approval required before any future remediation action.

## Deployment Model

The AutoHub application remains independent and unchanged.

The incident response agent is developed as a separate service and deployed alongside the application infrastructure in the Ubuntu virtual machine.

The development environment is a MacBook, while the Ubuntu VM acts as the target Docker infrastructure environment.

## Development Roadmap

- [ ] Docker container inspection
- [ ] Container log collection
- [ ] Application health monitoring
- [ ] MCP infrastructure server
- [ ] LangGraph investigation workflow
- [ ] LLM-powered incident analysis
- [ ] FastAPI integration
- [ ] Incident report generation
- [ ] Automated testing
- [ ] Docker packaging
- [ ] Ubuntu VM deployment
- [ ] GitHub Actions CI/CD

## Project Objective

The objective is to demonstrate how AI agents, infrastructure observability, MCP, and workflow orchestration can work together to support practical DevOps incident investigation while maintaining human control over infrastructure operations.