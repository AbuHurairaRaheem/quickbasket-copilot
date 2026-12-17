# Feature 1 verification

## Tests before implementation

2026-12-17, project `.venv`, Python 3.13.7:

```
python -m pytest -q --basetemp=.venv/pytest-tmp
ERROR tests/test_setup.py: ModuleNotFoundError: No module named 'copilot'
ERROR tests/test_store.py: ModuleNotFoundError: No module named 'copilot'
2 errors during collection
```

Expected red stage: no application code existed. Spec and plan/tasks were already committed. The sandbox also prevented pytest cache creation; subsequent verification will use approved access for temporary/cache files rather than change test assertions.

## Final automated verification

2026-12-17, project `.venv`, Python 3.13.7:

```
.\.venv\Scripts\python.exe -m pytest -q
159 passed in 0.71s

.\.venv\Scripts\python.exe -m pip check
No broken requirements found.
```

152 store/privacy cases and seven data/date prerequisite cases pass. Tests disable `.env`, remove model-key variables, fix the store date and reject socket connections. No model or API call was made. All supplied data, policies, client/technical requirements, examples and templates compare unchanged with the starter baseline.

### Review findings and regression tests

After the initial 157 passing cases, review added two missing edge cases. `QB\n1001` incorrectly normalized, and a completely absent `delivered_on` key raised KeyError. A separate test commit recorded two failures and 13 passing focused cases before the fixes. The order separator now accepts only a space or dash, and missing dates produce an eligibility refusal. The final complete suite is green.

## Six guide examples, run by AI as automated demonstrations

These actual outputs do not substitute for the student's separate No AI manual checks.

| Guide call | Observed result |
|---|---|
| get_order("qb1001") | QB-1001, delivered, total 3020, delivery_fee 150, phone 0300-*****67; milk line 2 x 260 = 520 and rice line 1 x 2350 = 2350 |
| get_order("QB-1018") | Note: If I am not home, call my brother on [PHONE]. |
| check_refund("QB-1003", "E-401", "damaged") | eligible=True, amount=6500, message=Eligible for a refund. |
| check_refund("QB-1004", "H-301", "damaged") | eligible=False, amount=0, message=The refund time limit has passed. |
| check_refund("QB-1002", "F-104", "damaged") | eligible=False, amount=0, message=The refund time limit has passed. |
| mask_pii("Call 0300-1234567") | Call [PHONE] |

Reproduce from the repository with the venv interpreter and this Python snippet:

```python
from copilot.store import Store
from copilot.safety import mask_pii

store = Store(today="2026-12-21")
print(store.get_order("qb1001"))
print(store.get_order("QB-1018"))
print(store.check_refund("QB-1003", "E-401", "damaged"))
print(store.check_refund("QB-1004", "H-301", "damaged"))
print(store.check_refund("QB-1002", "F-104", "damaged"))
print(mask_pii("Call 0300-1234567"))
```

## Remaining checkpoints

Student independent spec review, six No AI manual examples, line-by-line self-review and PR merge remain pending. The spec remains Draft; it is not marked Done. Full AI setup (get_model, fake chat model, agent setup test and real-model check) is still pending. Feature 1 intentionally uses no LangChain/model dependency; its PR is based on setup/project under the student's instruction to start Feature 1 now.
