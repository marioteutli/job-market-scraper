import pandas as pd
from jobspy import scrape_jobs

search_queries = {
    "SWE": [
        "software developer intern",
        "junior software engineer",
        "software engineer co-op",
    ],
    "Data_AI": [
        "data analyst intern",
        "junior data engineer",
        "machine learning intern",
    ],
    "Cybersecurity": [
        "cybersecurity intern",
        "junior security analyst",
        "infosec co-op",
    ],
}

all_jobs = []

for categoria, terms in search_queries.items():
    for term in terms:
        print(f"[{categoria}] Buscando: {term}...")
        try:
            jobs = scrape_jobs(
                site_name=["indeed", "linkedin"],
                search_term=term,
                location="Vancouver, BC",
                results_wanted=15, # avoid 429 
                hours_old=168,
                country_indeed="canada",
                linkedin_fetch_description=True,
            )
            if jobs is not None and not jobs.empty:
                jobs["categoria"] = categoria
                jobs["search_query"] = term
                all_jobs.append(jobs)
                print(f"  -> {len(jobs)} ofertas encontradas")
        except Exception as e:
            print(f"  -> Error: {e}")

if all_jobs:
    df = pd.concat(all_jobs, ignore_index=True)
    df = df.drop_duplicates(subset=["job_url"])

#save to CSV with only the columns we want
    cols_to_keep = [
        "categoria",
        "site",
        "title",
        "company",
        "location",
        "job_type",
        "date_posted",
        "min_amount",
        "max_amount",
        "currency",
        "job_url",
        "description",
        "search_query",
    ]
    existing_cols = [c for c in cols_to_keep if c in df.columns]
    df = df[existing_cols]

    output_file = "ofertas_cs_indeed_linkedin.csv"
    df.to_csv(output_file, index=False, encoding="utf-8-sig")
    print(f"\nListo papu: {len(df)} vacantes únicas guardadas en {output_file}")
else:
    print("No se encontraron ofertas.")