# TPAAS QMS Implementation Tracker

**TPAAS:** Turner Project Automation & Services  
**Standard:** ISO 9001:2015  
**Goal:** Certification readiness

---

## Quick Start

```bash
cd /Users/g0atface/clawd/bots/tpaas

# View dashboard
python3 qms-tracker.py dash

# View gap analysis
python3 qms-tracker.py gaps

# Full report
python3 qms-tracker.py report

# Update requirement status
python3 qms-tracker.py update 1 complete
```

---

## Current Status

| Metric | Value |
|--------|-------|
| Readiness | 0% |
| Complete | 0/15 |
| High Priority Pending | 10 |

---

## Top 5 Gaps to Close

| Priority | Clause | Gap | Action |
|----------|--------|-----|--------|
| 1 | 6.1 | 40% | Complete Risk Register |
| 2 | 7.1 | 35% | Compile Competence Matrix |
| 3 | 5.1 | 20% | Get MD signature on Policy |
| 4 | 5.2 | 20% | Set Quality Objectives |
| 5 | 8.4 | 20% | Complete 3 Supplier Assessments |

---

## Implementation Timeline (8-Week Balanced)

| Week | Focus | Key Activities |
|------|-------|----------------|
| 1 | Leadership | Sign policy, set objectives, org chart |
| 2 | Competence | Training records, risk workshop |
| 3 | Operations | Contract reviews, supplier assessments |
| 4 | Internal Audit | Plan and conduct audit |
| 5 | Management Review | First formal review |
| 6 | Corrective Actions | Close NCs, implement improvements |
| 7 | Documentation | Consolidate evidence |
| 8 | Pre-Audit | Final readiness check |

---

## Commands Reference

| Command | Description |
|---------|-------------|
| `qms-tracker.py dash` | Quick status view |
| `qms-tracker.py gaps` | All gaps by score |
| `qms-tracker.py report` | Full implementation report |
| `qms-tracker.py update <id> <status>` | Update requirement |

---

## Files

| File | Location |
|------|---------|
| Tracker | `bots/tpaas/qms-tracker.py` |
| Database | `bots/tpaas/qms.db` |
| ISO Docs | `~/Documents/g0at/ISO9001/` |
| Gap Analysis | `ISO9001-Gap-Analysis-Implementation-Guide.md` |

---

*Last Updated: 2026-02-04*
