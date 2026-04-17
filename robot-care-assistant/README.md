# Robot Care Assistant (Scaffold)

A starter application for building a **home-assistance robot system** for people who are sick, elderly, or disabled.

## What this scaffold includes

- A task model for robot actions (cleaning, sweeping, medicine support, conversation)
- A capability registry that can route commands to the right module
- A safety-first medication workflow (reminder + confirmation only)
- A simple conversation companion module for emotional support
- A minimal CLI entrypoint to simulate robot behavior
- Unit tests for key behaviors

> This scaffold is designed as a safe software foundation. Real-world robotics integration (motors, sensors, computer vision, medicine dispensing hardware) should be added behind the interfaces in `src/robot_assistant/services.py`.

## Quick start

```bash
cd robot-care-assistant
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
robot-assistant
```

## Example commands

At the prompt:

- `clean kitchen`
- `sweep hallway`
- `medicine aspirin 08:00`
- `talk i feel lonely today`
- `status`
- `quit`

## Safety notes

- Medication flow in this scaffold is a **reminder and confirmation assistant only**.
- Do not auto-dispense medication without clinical validation, caregiver approval, and regulatory compliance.
- Always keep a human override.

## Next steps for a full robot

1. Connect to hardware adapters (navigation, arm, sensors, speakers).
2. Add authentication and caregiver controls.
3. Add emergency escalation rules (fall detection, missed medication, no-response checks).
4. Add multilingual and accessibility-first UX.
5. Add logging/audit trails and privacy controls.
