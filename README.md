**Projeto: Automação de Análise IMDB no BigQuery**

**🚀 Visão Geral**
Este projeto realiza a extração e carga (ETL) de dados do dataset público imdb do BigQuery. 
O script automatiza a consulta de gêneros e classificações, persistindo os resultados em uma tabela personalizada com registro de data/hora.

**🛠 Pré-requisitos**
Python 3.8+

**Bibliotecas: google-cloud-bigquery**

**⚙️ Configuração de Segurança (IAM)**
Para que o script interaja corretamente com o BigQuery, a Service Account associada ao seu credenciais.json deve possuir as seguintes permissões no console do Google Cloud:

**BigQuery Job User:** Necessária para executar consultas.

**BigQuery Data Editor:** Necessária para criar e gravar na tabela de destino.

**🚀 Como Executar**
Mantenha o arquivo credenciais.json na raiz da pasta do projeto.

Certifique-se de que a variável PROJETO_ID no código corresponde ao ID do seu projeto no console.

Execute o script no terminal:

Bash
python automacao_imdb.py
**⚠️ Monitoramento e Limites**
Conforme o requisito de segurança, a automação possui as seguintes travas:

**Limite de Execuções:** O script roda exatamente 5 vezes.

**Intervalo:** O script aguarda 60 segundos entre cada ciclo.

**Modo de Gravação:** O uso de WRITE_APPEND cria um histórico de 50 registros (10 linhas por execução), ideal para auditoria temporal.

**🔍 Auditoria de Dados**
Para validar os dados inseridos, utilize a seguinte query no BigQuery:

SQL
SELECT 
  data_execucao, 
  genres, 
  avg_rating 
FROM 
  `seu-projeto-id.Trello.top_generos`
ORDER BY 
  data_execucao DESC;
Projeto desenvolvido para fins de automação e análise de dados via Google Cloud Platform.