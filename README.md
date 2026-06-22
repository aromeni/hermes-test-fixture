# Hermes Test Fixture

A minimal broken Python repo. `add()` in `buggy_math.py` subtracts instead of adding — two tests fail, three pass.

## Run Hermes against this fixture

```bash
# 1. Init as a local git repo
cd test_fixture
git init
git config user.email "dev@test.com"
git config user.name "Dev"
git add .
git commit -m "feat: add math utilities"
cd ..

# 2. Trigger Hermes
hermes fix \
  --error 'File "buggy_math.py", line 2, in add
AssertionError: assert -1 == 5' \
  --repo "file://$(pwd)/test_fixture" \
  --test-command "pytest"
```

Expected: Hermes runs Claude Code, which changes `a - b` → `a + b`, confirms tests pass, and opens a PR.
