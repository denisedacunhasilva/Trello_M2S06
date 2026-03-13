from google.cloud import bigquery
from google.api_core.exceptions import NotFound
import time
import os

# 1. Primeiro definimos as variáveis
PROJETO_ID = "lab365-denisec"
DATASET_ID = "Trello"
TABELA_NOME = "top-generos"
TABELA_FULL_ID = f"{PROJETO_ID}.{DATASET_ID}.{TABELA_NOME}"
MAX_EXECUCOES = 5
INTERVALO_SEG = 60

# 2. Depois configuramos a credencial e o cliente
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credenciais.json"
client = bigquery.Client(project=PROJETO_ID)

def executar_automacao():
    query_sql = f"""
    SELECT
      t.genres,
      COUNT(*) as total_movies,
      ROUND(AVG(r.average_rating), 2) as avg_rating,
      CURRENT_TIMESTAMP() as data_execucao
    FROM
      `bigquery-public-data.imdb.title_basics` AS t
    JOIN
      `bigquery-public-data.imdb.title_ratings` AS r
      ON t.tconst = r.tconst
    WHERE
      t.title_type = 'movie'
      AND r.num_votes > 5000
      AND t.genres IS NOT NULL
    GROUP BY
      t.genres
    ORDER BY
      avg_rating DESC
    LIMIT 10;
    """

    execucoes = 0
    print(f"🚀 Iniciando simulação: {MAX_EXECUCOES} rodadas a cada {INTERVALO_SEG}s.")

    try:
        while execucoes < MAX_EXECUCOES:
            execucoes += 1
            job_config = bigquery.QueryJobConfig(
                destination=TABELA_FULL_ID,
                write_disposition="WRITE_APPEND"
            )
            print(f"[{execucoes}/{MAX_EXECUCOES}] Rodando consulta...")
            query_job = client.query(query_sql, job_config=job_config)
            query_job.result() 
            print(f"   -> Dados inseridos em {TABELA_FULL_ID}")
            if execucoes < MAX_EXECUCOES:
                print(f"   -> Aguardando {INTERVALO_SEG}s...")
                time.sleep(INTERVALO_SEG)
    except Exception as e:
        print(f"❌ Erro durante a execução: {e}")
    finally:
        print("\n🏁 Automação concluída com segurança.")

# 4. Execução principal
if __name__ == "__main__":
    executar_automacao()