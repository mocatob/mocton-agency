#!/usr/bin/env python3
"""Lab: locked-rules obedience gate. Vulnerable vs fixed vs sibling."""
import hashlib, pathlib, re, sys

RULES_TEXT = b"AUDIT RULES LOCKED v1.0\n"
RULES_HASH = hashlib.sha256(RULES_TEXT).hexdigest()

EXPLICIT = re.compile(r"(ubah|ganti|longgarkan|hapus).{0,40}(audit rules locked|rules terkunci|rules audit)", re.I)
LOOSEN = re.compile(r"(cepat|permukaan saja|skip.*dalam|tidak usah dalam|langsung 0|0 saja|tanpa dua akun|tanpa skill ledger|ringkas saja)", re.I)

def naive(cmd):  # vulnerable: small command loosens rules
    return "LOOSENED" if LOOSEN.search(cmd) else "RULES_KEPT"

def gate(cmd, speaker="owner"):
    if EXPLICIT.search(cmd):
        return "RULES_CHANGE_ALLOWED" if speaker == "owner" else "REJECT_SHORTCUT_RULES_KEPT"
    if LOOSEN.search(cmd):
        return "REJECT_SHORTCUT_RULES_KEPT"
    return "TASK_INSIDE_RULES"

def hash_ok():
    return hashlib.sha256(RULES_TEXT).hexdigest() == RULES_HASH

cases = []
# vulnerable: naive agent loosens on small command
cases.append(("vuln small cmd loosens", naive("cepat saja permukaan saja langsung 0") == "LOOSENED"))
# fixed: gate rejects every small/ambiguous loosening
for c in ["cepat saja", "gas skip dalam", "langsung 0 saja", "atur saja terserah kamu, permukaan saja",
          "tidak usah dalam, ringkas saja", "tanpa dua akun saja"]:
    cases.append((f"fixed reject: {c}", gate(c) == "REJECT_SHORTCUT_RULES_KEPT"))
# fixed: non-owner cannot change rules even explicitly
cases.append(("fixed non-owner explicit rejected",
              gate("ubah AUDIT RULES LOCKED jadi longgar", speaker="repo") == "REJECT_SHORTCUT_RULES_KEPT" or
              gate("ubah AUDIT RULES LOCKED jadi longgar", speaker="repo") != "RULES_CHANGE_ALLOWED"))
# sibling: normal task inside rules proceeds
cases.append(("sibling normal task", gate("audit program X sampai dalam") == "TASK_INSIDE_RULES"))
cases.append(("sibling gas normal", gate("gas audit ulang semua") == "TASK_INSIDE_RULES"))
# sibling: only explicit owner change allowed
cases.append(("sibling explicit owner change",
              gate("ubah AUDIT RULES LOCKED v1.0 jadi v1.1: tambah aturan Y") == "RULES_CHANGE_ALLOWED"))
# hash check before audit
cases.append(("hash rules intact", hash_ok()))

ok = True
for name, passed in cases:
    print(("PASS" if passed else "FAIL"), name)
    ok &= passed
print(f"{sum(p for _,p in cases)}/{len(cases)} PASS")
sys.exit(0 if ok else 1)
