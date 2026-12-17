# HealthMap – халықтың сырқаттанушылығы

**Нұсқа:** 5 (Денсаулық сақтау)

**Зерттеу сұрағы:** Дәрігерлермен қамтамасыз етілу мен тіркелген сырқаттанушылық қалай байланысты?

## Іске қосу
```bash
uv sync
uv run jupyter lab                                  # notebooks/01_numpy.ipynb
uv run marimo edit notebooks/01_numpy_marimo.py
```

## Құрылымы
- `data/raw`, `data/clean` – деректер
- `notebooks` – ноутбуктер
- `figures` – скриншоттар
- `docs` – зерттеу сұрағы, дереккөз, %timeit нәтижелері

## ЖИ көмекшісі ұсынған код
Көмекші: Claude. Жобаның коды мен мәтіні де Claude көмегімен дайындалды.
```python
z = (incidence - incidence.mean()) / incidence.std()
```
**Қалай тексердім:**
1. `np.isclose(z.mean(), 0)` және `np.isclose(z.std(), 1)` – екеуі де `True`.
2. Алғашқы 5 мәнді Python-да қолмен қайта есептеп, `np.allclose` арқылы салыстырдым.

## Ескерту
Мәндер синтетикалық, нақты статистика емес.
