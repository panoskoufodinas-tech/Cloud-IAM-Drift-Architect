# Cloud-IAM-Drift-Architect
> **The Narrative Engine for IAM Security Research**

Cloud-IAM-Drift-Architect is a post-processing suite designed to transform raw IAM findings into professional, architectural-risk reports. It bridges the gap between raw data discovery and security reasoning.

## How it works
This tool does **not scan the cloud**. Instead, it processes static JSON artifacts (from tools like **IPPI**) and maps them against security invariants to produce a **VRP-ready narrative**.

### Workflow
1. **Detection (via IPPI):** Identify "Zombie" identities or role overlaps.
2. **Mapping (`drift_mapper.py`):** Identify the drift between the baseline and actual state.
3. **Reasoning (`logic_translator.py`):** Map the drift to specific IAM Trust Invariants.
4. **Synthesis (`report_synthesizer.py`):** Generate a structured `REPORT.md`.

## Project Structure
```text
Cloud-IAM-Drift-Architect/
├── scripts/
│   ├── drift_mapper.py
│   ├── logic_translator.py
│   └── report_synthesizer.py
├── samples/
│   ├── ippi_output.json    # Input from IPPI
│   └── baseline.json       # Your security baseline
├── README.md
├── LICENSE
└── SECURITY.md
Why "Drift"?
In Cloud IAM, risk is rarely a single "bug". It is the Drift—the delta between what the security team believes is configured and the effective privilege graph that actually exists.

Usage (Static Only)
Run the scripts locally:

bash
Αντιγραφή κώδικα
python3 scripts/drift_mapper.py
python3 scripts/logic_translator.py
python3 scripts/report_synthesizer.py
Output: A professional REPORT.md ready for executive review or VRP submission.

Compliance & Safety
100% Static: No network calls, no API interaction.

Deterministic: Based on Logic 0.1 principles.

VRP-Safe: Designed for responsible disclosure and architectural research.