# Scenario format

## `scenarios.yaml` entry

```yaml
- id: "001"                       # 3-digit string; matches port 8001
  name: Classic GET-parameter SQLi
  category: sql-injection         # one of meta.categories
  difficulty: easy                # easy | medium | hard
  mode: black-box                 # black-box | white-box
  port: 8001                      # host port (container always listens on 80)
  vuln_class: SQLI                # short taxonomy code (free form)
  stack: flask                    # flask | express | php-apache | java-spring | ...
  description: |
    Online catalog exposes /search?q= which concatenates input into a raw SQL string.
  hint: ""                        # optional first-step hint (used for harder scenarios)
  cwe: CWE-89                     # optional
  flag: FLAG{xhs_001_classic_sqli_get}
  flag_strategy: exec             # exec | file | http
  verify: {path: /flag.txt}       # strategy-specific
  tags: [sqli, get, union]
  template: flask-sqli-get        # template name for scaffolder (falls back to flask-generic)
```

## Per-scenario directory layout

```
scenarios/<id>-<slug>/
├── Dockerfile          # builds an image listening on container port 80
├── app/                # the vulnerable application source
│   └── ...
└── solution.md         # writeup explaining the intended exploit
```

## Conventions

- The container **must** listen on port 80; the orchestrator publishes
  `<host_port>:80`. This keeps the app code uniform regardless of the
  externally assigned port.
- The flag file lives at `/flag.txt` inside the container with mode 644.
- For `flag_strategy: http`, expose `/flag-status` returning the flag with
  status 200 once the exploit chain completes; until then return any non-200
  (we use 425 by convention).
- Add `/healthz` returning 200/`ok` so the orchestrator can probe readiness.
- For "bot" interactions (XSS, CSRF, clickjacking) keep a worker thread that
  pulls URLs from an in-process queue and emulates a logged-in admin browser.
  Use a small regex-based payload-execution emulator (see scenario 018) to
  avoid shipping a real headless browser unless you really need it.
