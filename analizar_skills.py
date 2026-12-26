import re
import pandas as pd

ARCHIVO_CSV = "ofertas_cs_indeed_linkedin.csv"

# Using \b for word boundaries to avoid partial matches 
SKILLS = {
    "Lenguajes": {
        "Python": r"\bpython\b",
        "Java": r"\bjava\b",
        "C++": r"\bc\+\+\b|(?<!\w)cpp\b",
        "C#": r"\bc#\b|\bcsharp\b",
        "C": r"(?<![a-zA-Z0-9_+#])c(?![a-zA-Z0-9_+#])",
        "JavaScript": r"\bjavascript\b|\bjs\b",
        "TypeScript": r"\btypescript\b|\bts\b",
        "SQL": r"\bsql\b",
        "Go / Golang": r"\bgolang\b|\bgo\b",
        "Rust": r"\brust\b",
        "PHP": r"\bphp\b",
        "Swift": r"\bswift\b",
        "Kotlin": r"\bkotlin\b",
        "Bash / Shell": r"\bbash\b|\bshell\b",
    },
    "Frameworks & Librerías": {
        "React": r"\breact\b|\breactjs\b",
        "Next.js": r"\bnext\.?js\b",
        "Node.js": r"\bnode\.?js\b",
        "Angular": r"\bangular\b",
        "Vue.js": r"\bvue\b|\bvuejs\b",
        "Django": r"\bdjango\b",
        "Flask": r"\bflask\b",
        "FastAPI": r"\bfastapi\b",
        "Spring Boot": r"\bspring\s*boot\b|\bspring\b",
        ".NET": r"\.net\b|\bdotnet\b",
        "Pandas / NumPy": r"\bpandas\b|\bnumpy\b",
        "PyTorch / TensorFlow": r"\bpytorch\b|\btensorflow\b",
    },
    "Herramientas, Cloud & DB": {
        "Git / GitHub": r"\bgit\b|\bgithub\b|\bgitlab\b",
        "Docker": r"\bdocker\b",
        "Kubernetes": r"\bkubernetes\b|\bk8s\b",
        "AWS": r"\baws\b|\bamazon web services\b",
        "Azure": r"\bazure\b",
        "GCP": r"\bgcp\b|\bgoogle cloud\b",
        "Linux / Unix": r"\blinux\b|\bunix\b",
        "PostgreSQL": r"\bpostgres(?:ql)?\b",
        "MySQL": r"\bmysql\b",
        "MongoDB": r"\bmongodb\b|\bmongo\b",
        "REST API": r"\brest(?:ful)?\s*api\b|\brestful\b",
        "GraphQL": r"\bgraphql\b",
        "CI/CD": r"\bci/cd\b|\bci-cd\b|\bjenkins\b|\bgithub actions\b",
        "Agile / Scrum": r"\bagile\b|\bscrum\b",
        "Jira": r"\bjira\b",
        "Terraform": r"\bterraform\b",
    },
}

def main():
    try:
        df = pd.read_csv(ARCHIVO_CSV)
    except FileNotFoundError:
        print(f"No se encontró '{ARCHIVO_CSV}'. Asegúrate de correrlo en la misma carpeta.")
        return

    
    descripciones = df["description"].dropna().astype(str).tolist()
    total_vacantes = len(descripciones)

    if total_vacantes == 0:
        print("El CSV no tiene descripciones válidas para analizar.")
        return

    print(f"Analizando {total_vacantes} vacantes con descripción...\n")

    resumen_filas = []

    for categoria, items in SKILLS.items():
        resultados = []
        for skill, patron in items.items():
            regex = re.compile(patron, re.IGNORECASE)
            # count how many descriptions match the skill regex
            conteo = sum(1 for desc in descripciones if regex.search(desc))
            if conteo > 0:
                porcentaje = (conteo / total_vacantes) * 100
                resultados.append((skill, conteo, porcentaje))

       
        resultados.sort(key=lambda x: x[1], reverse=True)

        print(f"=== {categoria.upper()} ===")
        if not resultados:
            print("  (Sin coincidencias)")
        for skill, conteo, pct in resultados:
            print(f"  {skill:<22} {conteo:>3} vacantes  ({pct:>5.1f}%)")
            resumen_filas.append({
                "categoria": categoria,
                "skill": skill,
                "vacantes": conteo,
                "porcentaje": round(pct, 1),
            })
        print()

    # create data frame and save to CSV
    if resumen_filas:
        pd.DataFrame(resumen_filas).to_csv(
            "ranking_skills_cs.csv", index=False, encoding="utf-8-sig"
        )
        print("Listo papu: ranking guardado en 'ranking_skills_cs.csv'")

if __name__ == "__main__":
    main()