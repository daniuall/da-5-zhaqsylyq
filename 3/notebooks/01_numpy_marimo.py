import marimo

app = marimo.App()


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import pandas as pd
    return mo, np, pd


@app.cell
def _(np):
    rng = np.random.default_rng(42)
    incidence = rng.normal(loc=1200, scale=450, size=1_000_000)
    return (incidence,)


@app.cell
def _(incidence, np, pd):
    stats = pd.DataFrame(
        {
            "Көрсеткіш": ["Орташа", "Медиана", "Std", "5%", "95%"],
            "Мәні": [
                incidence.mean(),
                np.median(incidence),
                incidence.std(),
                np.quantile(incidence, 0.05),
                np.quantile(incidence, 0.95),
            ],
        }
    )
    stats
    return


@app.cell
def _():
    limit = 2000  # РЕАКТИВТІЛІК: осы мәнді 1500-ге өзгертіп, ұяшықты іске қосыңыз
    return (limit,)


@app.cell
def _(incidence, limit, np):
    label = np.where(incidence > limit, "жоғары", "қалыпты")
    return (label,)


@app.cell
def _(label, limit, mo, np):
    mo.md(f"Шек: **{limit}** → жоғары мәндер үлесі: **{np.mean(label == 'жоғары'):.2%}**")
    return


@app.cell
def _(incidence, np):
    z = (incidence - incidence.mean()) / incidence.std()
    print(z.mean().round(6), z.std().round(6), np.mean(incidence < 0))
    return


@app.cell
def _(incidence, np, pd):
    counts, edges = np.histogram(incidence, bins=20)
    pd.DataFrame({"бастап": edges[:-1], "дейін": edges[1:], "жиілік": counts})
    return


if __name__ == "__main__":
    app.run()
