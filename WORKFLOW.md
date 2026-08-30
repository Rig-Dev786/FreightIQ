# Hackathon Workflow

## Team Structure

- Pair A — Data & Forecasting
  - data cleaning, forecasting, validation, and model performance checks
- Pair B — Logic & Dashboard
  - recommender rules, app logic, and Streamlit integration
- Pair C — Visuals & Pitch
  - dashboard storytelling, slides, and demo narrative

## Day-by-Day Plan

### Day 1
- Setup project scaffold and environment
- Collect sample freight, port, and vessel data
- Define problem framing and success metrics

### Day 2
- Build core forecasting model
- Create vessel-type and port-constraint recommender logic
- Validate initial outputs with sample data

### Day 3
- Integrate forecast and recommender into the Streamlit app
- Add intermediate charts and summary tiles
- Test end-to-end dashboard flow

### Day 4
- Add standout features such as risk alerts, cost calculator, and scenario simulator
- Run full team testing and refine flow
- Prepare final demo narrative and feedback loop

### Day 5
- Rehearse the pitch and demo
- Final bug fixes and polish
- Submit the PoC and presentation package

## Git Workflow Rules

- Branch naming format:
  - `feature/forecast-model`
  - `feature/recommender-logic`
  - `feature/dashboard-ui`
  - `fix/data-cleaning`
- Commit message format:
  - `type(scope): short summary`
  - Example: `feat(forecast): add baseline Prophet model`
- Daily merge into `main` after standup, only after a quick sanity check
- Keep feature branches short-lived and focused on one task
- Do not merge untested or incomplete work to `main`

## Daily Standup Checklist

- What’s done since the last standup?
- What’s blocked or at risk?
- What’s next for the next 24 hours?
- Are there dependencies across pairs?
- Do we need any support or decision from the team lead?

## Definition of Done for Each Feature

Before merging to `main`, each feature should meet the following criteria:

- Functional on sample data or a realistic dummy scenario
- Code is reviewed and understandable to the team
- No major errors or broken dashboard flows
- Output is validated against the intended use case
- Documentation or notes are updated where needed
- Demo-ready with clear value to the hackathon problem
