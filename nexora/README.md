# NEXORA — Global Value Intelligence

NEXORA is the control center for the VISION IA PREMIUM daily application-building cycle.

## Mission
Turn one clearly described problem into one scoped, testable application prototype per day, then record evidence and prepare the next cycle. The 369 target is a tracking objective, not a promise of 369 production-ready products.

## Daily operating model
- **Morning:** review yesterday's evidence, select today's problem, define users and success criteria.
- **Day:** write the product brief, build the smallest useful prototype, run functional checks.
- **Evening:** audit what works, record defects and limitations, prepare tomorrow's candidate.

## System modules
1. **AI Core / Agent Orchestrator** — model routing and specialized agents; not connected in this local prototype.
2. **App Builder** — problem intake, scope, user journey, acceptance criteria, prototype generation.
3. **Automation OS** — Make / n8n workflows; integrations require explicit connection and module-level validation.
4. **Data Hub** — project records, schemas, synthetic demo data, export.
5. **Governance** — permission boundaries, human approval for sensitive actions, audit trail.
6. **Analytics** — portfolio count, status, daily progress, quality gates.

## Current implementation
- `index.html` is a responsive, browser-local project dashboard.
- It stores data in localStorage on the current browser only.
- It can create project records, track status, prepare tomorrow's mission, and export a CSV.
- It does **not** call a language model, deploy generated applications, connect to GitHub/Make/Airtable/Supabase, or synchronize data between devices.
- Use synthetic data only. Do not enter personal, confidential, customer, health, legal, or financial information.
- Payment, external messaging, public publishing, account changes, deletion, and other sensitive actions are outside the prototype and require a separate reviewed workflow and appropriate adult authorization.

## Quality gate for each daily application
A project is not marked validated until:
- the problem and intended user are explicit;
- the core user journey works;
- basic input validation and empty/error states are checked;
- tests and observed results are recorded;
- limitations, privacy implications, and next steps are documented.

## Roadmap
1. Connect the dashboard to a structured project database with access controls.
2. Add a human-reviewed specification generator using an approved model connection.
3. Add a prototype scaffold generator and automated tests in an isolated workspace.
4. Add read-only monitoring for Make and GitHub.
5. Add a proposal queue for changes; require explicit approval before external writes or publication.
6. Add a morning/day/evening scheduler and durable audit history.

## Objective 369
Track a cumulative goal of 369 application prototypes. Count only projects with a documented problem, a runnable prototype, and recorded test evidence. Avoid counting duplicate, empty, or purely generated concepts.
