# Kubernetes Multi-Agent System

A cloud-native multi-agent execution platform designed to dynamically provision, execute, coordinate, and terminate specialized AI agents using Kubernetes.

The project explores infrastructure-level agent orchestration, ephemeral compute, distributed task execution, inter-agent communication, and resource-efficient agent lifecycle management.

## Project Objectives

- Dynamic agent provisioning using Kubernetes Jobs.
- Independent, containerized specialized agents.
- Intelligent task routing and delegation.
- Sequential and parallel multi-agent execution.
- Structured inter-agent communication.
- Automatic worker lifecycle management.
- Fault tolerance, observability, and resource isolation.

## System Architecture

```mermaid
flowchart TD
    U[User / Client] --> O[Main Orchestrator API]
    O --> R[Task Planner and Router]
    R --> K[Kubernetes API]

    K --> J1[Calculator Job]
    K --> J2[News Job]

    J1 --> P1[Calculator Pod]
    J2 --> P2[News Pod]

    P1 --> RS[Result Collection]
    P2 --> RS

    RS --> O
    O --> U

    P1 -.-> C[Automatic Cleanup]
    P2 -.-> C
```

The diagram represents the target architecture. Dynamic routing, result collection, and automatic cleanup are currently under development.

## Agent Components

| Agent | Responsibility | Execution Model |
|---|---|---|
| Main Orchestrator | Task planning, routing, and coordination | Persistent service |
| Calculator Agent | Mathematical operations | Ephemeral Kubernetes Job |
| News Agent | News retrieval through RSS | Ephemeral Kubernetes Job |

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Agent implementation |
| FastAPI | Orchestrator API |
| Uvicorn | ASGI server |
| Docker | Agent containerization |
| Kubernetes | Workload orchestration |
| K3s | Local Kubernetes runtime |
| Floci | Local AWS EKS emulation |
| containerd | Kubernetes container runtime |
| Google News RSS | News retrieval |

## Repository Structure

```text
multi-agent-system/
├── agents/
│   ├── calculator/
│   │   ├── worker.py
│   │   ├── Dockerfile
│   │   └── calculator-job.yaml
│   └── news/
│       ├── worker.py
│       ├── Dockerfile
│       └── news-job.yaml
├── orchestrator/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.12
- Docker
- Kubernetes CLI (kubectl)
- A running Kubernetes cluster
- Floci for local EKS emulation (optional)

### Build Agent Images

```bash
docker build -t calculator-agent:v1 agents/calculator
docker build -t news-agent:v2 agents/news
docker build -t orchestrator:v1 orchestrator
```

### Test the Calculator Agent

```bash
docker run --rm \
  -e TASK_JSON='{"operation":"multiply","values":[5,5]}' \
  calculator-agent:v1
```

Expected response:

```json
{
  "agent": "calculator",
  "status": "completed",
  "result": 25
}
```

### Test the News Agent

```bash
docker run --rm \
  -e TASK_JSON='{"topic":"artificial intelligence","limit":5}' \
  news-agent:v2
```

### Deploy Workers to Kubernetes

Ensure the agent images are available in the Kubernetes node's container runtime before deployment.

```bash
kubectl apply -f agents/calculator/calculator-job.yaml
kubectl apply -f agents/news/news-job.yaml
```

Inspect execution:

```bash
kubectl get jobs
kubectl get pods
kubectl logs job/calculator-job
kubectl logs job/news-job
```

### Run the Orchestrator

```bash
docker run --rm \
  -p 127.0.0.1:8000:8000 \
  orchestrator:v1
```

Health check:

```bash
curl http://localhost:8000/health
```

API documentation: `http://localhost:8000/docs`

## Development Roadmap

### Phase 1 — Infrastructure Foundations

- [x] Local EKS environment using Floci
- [x] Kubernetes cluster configuration
- [x] Calculator worker
- [x] News retrieval worker
- [x] Independent Docker images
- [x] Kubernetes Job execution
- [x] FastAPI orchestrator scaffold

### Phase 2 — Dynamic Orchestration

- [ ] Kubernetes Python client integration
- [ ] Service accounts and RBAC
- [ ] Dynamic Job creation
- [ ] LLM-based task planning and routing
- [ ] Dynamic task injection
- [ ] Structured result collection
- [ ] Automatic Job and Pod cleanup

### Phase 3 — Distributed Agent Communication

- [ ] Apache Kafka integration
- [ ] Event-driven agent communication
- [ ] Task correlation and tracking
- [ ] Parallel agent execution
- [ ] Sequential agent dependencies
- [ ] Distributed state management
- [ ] Retry and timeout policies

### Phase 4 — Production Engineering

- [ ] Agent observability and distributed tracing
- [ ] Resource requests and limits
- [ ] Agent execution sandboxing
- [ ] Guardrails and tool authorization
- [ ] Multi-agent evaluation framework
- [ ] Cost-aware agent scheduling
- [ ] AWS EKS deployment
- [ ] CI/CD pipelines

## Design Principles

- **Ephemeral execution:** Workers exist only for the duration of their assigned tasks.
- **Loose coupling:** Agents operate independently through structured interfaces.
- **Resource efficiency:** Compute resources are allocated on demand.
- **Separation of concerns:** Agent reasoning, tool execution, and infrastructure orchestration remain independent.
- **Security by design:** Agents receive only the permissions and tools necessary for their tasks.

## Project Status

Active development — infrastructure foundation stage.

The current implementation validates independent containerized workers and Kubernetes Job execution. Intelligent orchestration and distributed communication are planned for subsequent phases.
