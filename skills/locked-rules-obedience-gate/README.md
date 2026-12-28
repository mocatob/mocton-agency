# Locked Rules Obedience Gate

A small agent skill: small or ambiguous commands never loosen locked rules. Only an explicit owner instruction naming the locked rules can change them. Conflicts resolve in favour of the locked rules, the rules hash is checked before work, and shortcuts are rejected.

Run the lab:

```bash
python3 lab/check.py
```

See `SKILL.md` for the full rule set. MIT licensed.
