
from pathlib import Path
import pandas as pd

# Diretórios
INPUT_DIR = Path("pl_stats")
OUTPUT_DIR = Path("pl_stats_seasons")

# Categorias de dados
CATEGORIES = [
    "events_stats",
    "players_match_stats",
    "players_stats",
    "squad",
]

# Percorre cada categoria
for category in CATEGORIES:

    print(f"\nProcessando: {category}")

    # Agrupa arquivos por temporada
    seasons = {}

    for csv_file in INPUT_DIR.glob(f"*/{category}/*.csv"):

        # Extrai a temporada do nome do arquivo
        # Exemplo: 2024-25_players_stats.csv
        season = csv_file.name.split("_")[0]

        seasons.setdefault(season, []).append(csv_file)

    # Concatena os arquivos de cada temporada
    for season, files in sorted(seasons.items()):

        dataframes = []

        for file in files:
            df = pd.read_csv(file)

            # Identifica o clube de origem pelo nome da pasta
            team = file.parent.parent.name

            df["team_folder"] = team

            dataframes.append(df)

        # Junta todos os clubes
        combined = pd.concat(
            dataframes,
            ignore_index=True
        )

        # Cria diretório de saída
        output_folder = OUTPUT_DIR / category
        output_folder.mkdir(parents=True, exist_ok=True)

        # Salva CSV consolidado
        output_file = output_folder / f"{season}_{category}.csv"

        combined.to_csv(output_file, index=False)

        print(
            f"{season}: {len(files)} arquivos "
            f"-> {len(combined)} registros"
        )

print("\nProcessamento concluído!")
