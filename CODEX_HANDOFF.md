# Codex Handoff: Research Computing Workbench

## User Background

- User is an optical engineering graduate student, mainly focused on optical design.
- User is not a CS major, but has engineering training and has taken basic C++ courses.
- User can use Python and MATLAB, so they should not be treated as a programming beginner.
- The goal is not only to "use AI tools", but to build enough computer science and software engineering judgment to control AI-generated work.

## Core Goal

Build transferable computing ability that can improve both general engineering productivity and optical design research.

The user wants to:

1. Use vibe coding effectively with AI as a tool, while retaining independent engineering judgment.
2. Understand enough principles to review AI-generated code, architecture, tests, and tradeoffs.
3. Build tools that support optical design, scientific computing, automation, and later computational optics.
4. Eventually work with Zemax/ZOS-API, optical optimization, computational optics, freeform optics, metasurfaces, and frontier optical design workflows.

## Route Decision

The final agreed learning balance is:

- 70% general computer science / software engineering ability
- 30% optical engineering application

The plan should not become a pure Zemax automation course, and should not become a traditional full CS undergraduate curriculum either.

The main project is:

**Research Computing Workbench**

This is a general scientific computing workbench with optical design as a high-value plugin/application area.

## Default Technical Direction

- Primary language: Python
- Supporting skills: Git, command line, SQL, APIs, Docker, testing, logging, software architecture
- Later optional web stack: FastAPI + simple frontend if needed
- Optical software integration: Zemax/ZOS-API first, CODE V later only if needed
- Scientific stack: NumPy, SciPy, pandas, matplotlib, later prysm/POPPY/diffractio
- AI engineering: use AI for planning, implementation support, review, documentation, result explanation, but not as an unchecked authority

## Six-Month Roadmap

### Month 1: Engineering Python and AI Collaboration

Focus:

- Git, command line, virtual environments
- Python project structure
- logging, exceptions, tests, README, environment variables
- AI workflow: ask for requirements, plan, risk points, tests, then implementation

Project target:

- Build a clean Python package structure
- Add basic optical calculation helpers
- Add tests and runnable demos

### Month 2: Data Structures, Algorithms, and Scientific Data

Focus:

- arrays, dictionaries, queues, trees, graphs, complexity
- NumPy, pandas, SciPy basics
- judging inefficient or poor AI-generated code

Project target:

- Add data ingestion and cleaning modules
- Process optical/scientific exports such as spot, MTF, wavefront, Zernike, distortion data

### Month 3: Systems, Networking, and Automation

Focus:

- file system, processes, threads, memory, I/O
- HTTP, ports, APIs, external software control
- robust automation scripts with config, logs, and failure recovery

Project target:

- Improve CLI workflow
- Add small-scale Zemax ZOS-API automation boundary

### Month 4: Database, API, and Software Architecture

Focus:

- SQL, SQLite/PostgreSQL
- data modeling
- REST API and FastAPI
- module boundaries, error handling, maintainability

Project target:

- Store runs, parameters, artifacts, reports, and logs
- Add minimal API endpoints for run listing/querying

### Month 5: Scientific Computing, Optimization, and Computational Optics Entry

Focus:

- numerical optimization, least squares, global search
- FFT, Fourier optics, PSF, OTF, MTF, wavefront propagation
- sampling, units, normalization, numerical stability

Project target:

- Add configurable optimization loop
- Implement simplified pupil/wavefront -> PSF -> MTF workflow and compare with Zemax data where possible

### Month 6: AI Engineering, Tooling, and Frontier Expansion

Focus:

- LLM API, RAG basics, tool calling
- Docker and basic deployment
- automated report generation
- conceptual entry into freeform optics, metasurfaces, FDTD, adjoint optimization, computational imaging

Project target:

- Add AI-assisted code review prompts, result summaries, report drafts, and error explanation workflows

## Project Created So Far

The project folder is:

`C:\Users\Opticdesign_JX\Desktop\Research Computing Workbench`

Implemented v0.1:

- `README.md`
- `docs/learning-roadmap.md`
- `docs/ai-collaboration.md`
- `docs/optics-track.md`
- `docs/project-spec.md`
- `examples/demo_run.json`
- `src/rcw/` Python package
- CLI: `python -m rcw.cli run examples/demo_run.json`
- SQLite storage for run records
- Markdown and JSON report generation
- Basic optical geometry helpers:
  - F-number
  - paraxial NA
  - field height
  - Airy radius
  - RMS spot radius
- Zemax adapter placeholder
- FastAPI app placeholder
- unittest test suite

Verified commands:

```powershell
cd "C:\Users\Opticdesign_JX\Desktop\Research Computing Workbench"
$env:PYTHONPATH='src'
python -m unittest discover -s tests
python -m rcw.cli run examples/demo_run.json
```

The test suite passed with 10 tests.

## How Future Codex Sessions Should Work

At the start of a new Codex project conversation, ask Codex to read:

1. `CODEX_HANDOFF.md`
2. `README.md`
3. `docs/learning-roadmap.md`
4. `docs/project-spec.md`
5. current source and tests as needed

Then continue from the existing codebase rather than restarting the plan.

## AI Collaboration Rules

Before implementing any non-trivial feature, Codex should first output:

1. Requirement understanding
2. Existing-code constraints
3. File-level implementation plan
4. API/data/interface changes
5. Risks and edge cases
6. Test plan

After implementation, Codex should run tests and summarize:

1. What changed
2. What was verified
3. What remains incomplete
4. How this maps to the six-month learning route

## Near-Term Next Steps

Recommended next implementation task:

**Month 1 hardening task**

- Add a proper `runs` CLI command to list SQLite run history.
- Add input validation for optical config fields.
- Add a first reflection template under `docs/reflections/month-01.md`.
- Add one more optics helper module for common optical units and simple lens relations.
- Optionally initialize Git in this standalone folder if the user wants version control.

Do not over-focus on Zemax yet. Zemax integration should begin after the general Python engineering workflow is stable.

## Detailed Curriculum Added

The project now includes a concrete 24-week curriculum under `curriculum/`.

Future Codex sessions should read these files before proposing learning or implementation tasks:

1. `curriculum/README.md`
2. `curriculum/resources.md`
3. `curriculum/month-01-engineering-python.md`
4. `curriculum/month-02-data-algorithms-scientific-computing.md`
5. `curriculum/month-03-systems-networking-automation.md`
6. `curriculum/month-04-database-api-architecture.md`
7. `curriculum/month-05-optimization-computational-optics.md`
8. `curriculum/month-06-ai-engineering-frontier.md`
9. `curriculum/weekly-tracker.md`

The curriculum is intentionally more detailed than `docs/learning-roadmap.md`. The roadmap gives the high-level plan; the `curriculum/` files give weekly learning content, resource links, project tasks, optical migration tasks, and acceptance criteria.
