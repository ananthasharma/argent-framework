# Argent Framework

![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-2F6690)
![License: MIT](https://img.shields.io/badge/license-MIT-52796F.svg)
![Status: alpha](https://img.shields.io/badge/status-alpha-B56576)

**Argent Framework** is a governance-first reference repository for composing, orchestrating, and auditing enterprise AI agents.

The framework extends process-oriented orchestration with explicit primitives for:

- agents and humans as peer participants,
- tool registries and team configuration as Infrastructure as Code,
- policy enforcement and approval gates,
- Agency Budget constraints for bounded exploration,
- hybrid operations that map unstructured requests into compliant flow execution,
- audit events and learning-oriented execution traces.

## Repository Contents

- `docs/`: metamodel, governance, compose specs, hybrid operations, evaluation, and policy sketches.
- `diagrams/`: Mermaid diagrams for the Argent metamodel, Agency Budget, and hybrid operations architecture.
- `examples/`: Tool-Compose, Agent-Compose, flow library, sample intent, and sample audit events.
- `src/argent/`: minimal reference implementation for compose loading, policy validation, Agency Budget checks, flow matching, and audit telemetry.
- `tests/`: unit tests for compose loading, budget logic, flow matching, and the CLI.

## Quick Start

```bash
python -m pip install -e .
python -m pytest
```

Validate the example Tool-Compose and Agent-Compose specifications:

```bash
PYTHONPATH=src python -m argent.cli validate examples/tool-compose.yaml examples/agent-compose.yaml --flow-library examples/flow-library.yaml --pretty
```

Match a user request to the example flow library:

```bash
PYTHONPATH=src python -m argent.cli match examples/sample-intent.json examples/flow-library.yaml --agent-compose examples/agent-compose.yaml --pretty
```

If the package is installed in editable or standard mode, the console entry point is also available:

```bash
argent validate examples/tool-compose.yaml examples/agent-compose.yaml --flow-library examples/flow-library.yaml --pretty
argent match examples/sample-intent.json examples/flow-library.yaml --pretty
```

## Core Concepts

Argent centers on eight primitives described in the paper:

- `Agents`: humans and AI systems represented uniformly.
- `Tools`: external capabilities with governance metadata.
- `Artifacts`: documents, data objects, and derived outputs.
- `Flows`: structured executable processes.
- `Policies`: role, approval, data-class, and audit constraints.
- `Budgets`: bounded exploration and resource controls.
- `Events`: immutable execution and audit records.
- `Approvals`: explicit human oversight gates.

The reference implementation here provides:

- YAML loaders for Tool-Compose, Agent-Compose, and flow libraries,
- cross-file validation for tool references, policies, roles, and approval gates,
- a minimal Agency Budget tracker,
- deterministic flow matching for hybrid operations,
- audit event generation suitable for telemetry and testing.

## Diagrams

- [diagrams/argent-metamodel.md](diagrams/argent-metamodel.png)
- [diagrams/agency-budget.md](diagrams/agency-budget.png)
- [diagrams/hybrid-operations.md](diagrams/hybrid-operations.png)

## Current Status

This repository is a reference scaffold and documentation companion for the Argent Framework.

The current implementation focuses on:

- compose specification loading,
- governance validation,
- Agency Budget mechanics,
- hybrid flow matching,
- audit event serialization.

Future work may include:

- engine-specific compilers for LangChain, CrewAI, or BPMN targets,
- stronger policy satisfiability checks,
- graph-backed budget enforcement,
- richer intent parsing and schema binding,
- execution replay and trace linting,
- benchmark reproduction scripts.

## Citation

If you use this work, please cite:

```bibtex
@misc{sharma2025argentframework,
  title={The Argent Framework: A Paradigm to Compose, Orchestrate, and Govern Enterprise AI Agents},
  author={Sharma, Anantha and Devabhaktuni, Swetha and Mohan, Eklove},
  year={2025}
}
```

## Author

Anantha Sharma  
AI Strategy, Enterprise Architecture, and Applied Research  
ORCID: https://orcid.org/0000-0002-9064-3362  
LinkedIn: https://www.linkedin.com/in/anantha-sharma
