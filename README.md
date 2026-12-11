# Modern Data Stack com Python, dbt e Google Cloud Platform

Projeto de Engenharia de Dados que simula um ambiente de e-commerce e implementa um pipeline de dados utilizando Python, dbt e serviços do Google Cloud Platform (GCP).

A solução contempla a carga inicial de dados, armazenamento no BigQuery, transformação e modelagem com dbt e distribuição automatizada de relatórios de vendas por meio do Slack.

## Arquitetura do projeto

O projeto está dividido em três módulos principais:

### 1. Carga inicial de dados (`carga_inicial/`)

Responsável pela preparação e ingestão dos dados iniciais do e-commerce no Google BigQuery.

Principais atividades:
- Armazenamento dos arquivos com os dados de origem.
- Utilização de scripts Python para inserção dos registros no BigQuery.
- Alimentação das tabelas da camada Raw.

### 2. Transformação e modelagem (`projeto_dbt/`)

Contém o projeto dbt responsável pela transformação e organização dos dados armazenados no BigQuery.

O processo segue uma arquitetura em camadas:

- **Raw:** dados brutos provenientes da carga inicial.
- **Staging:** padronização, limpeza e organização dos dados de origem.
- **Intermediate:** aplicação de regras de negócio e preparação dos dados.
- **Marts:** construção de modelos analíticos e tabelas dimensionais.
- **Reports:** disponibilização de informações para análise e acompanhamento do negócio.

As transformações são executadas com dbt e armazenadas no BigQuery.

### 3. Automação de mensagens (`mensagens/`)

Aplicação Python responsável pela distribuição automatizada de indicadores de vendas para um canal do Slack.

A aplicação consulta tabelas do dataset `relatorios` no BigQuery e identifica o registro mais recente para compor as mensagens.

Atualmente, contempla:
- Envio de resumo diário de vendas.
- Envio de resumo semanal de vendas.
- Consulta de dados utilizando arquivos SQL.
- Integração com Slack Incoming Webhooks.
- Execução automatizada por meio do Google Cloud Run Jobs e Google Cloud Scheduler.

O Cloud Scheduler realiza o agendamento das execuções, enquanto o Cloud Run executa os scripts Python responsáveis pelo envio das mensagens.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python 3.11 | Ingestão e automação |
| SQL | Consultas e transformações |
| dbt Core | Transformação e modelagem de dados |
| dbt-bigquery | Integração do dbt com BigQuery |
| Google BigQuery | Armazenamento e processamento analítico |
| Google Cloud Run Jobs | Execução dos processos Python |
| Google Cloud Scheduler | Agendamento das execuções |
| Slack Incoming Webhooks | Distribuição de relatórios |
| Docker | Containerização das aplicações |
| Git e GitHub | Versionamento do projeto |


*Observação: a estrutura acima representa a organização geral do projeto. Ajuste os nomes das subpastas conforme a estrutura real dos seus diretórios.*

## Fluxo de processamento

1. Os dados iniciais do e-commerce são preparados e inseridos no BigQuery por scripts Python.
2. Os dados são armazenados na camada Raw.
3. O dbt executa as transformações e organiza os dados nas camadas analíticas.
4. Os modelos finais alimentam as tabelas do dataset `relatorios`.
5. A aplicação Python consulta os relatórios no BigQuery.
6. O Cloud Scheduler aciona os Cloud Run Jobs conforme os horários configurados.
7. Os resultados são enviados automaticamente para um canal do Slack.

## Google Cloud Platform

O projeto utiliza os seguintes serviços:

- **BigQuery:** armazenamento, consulta e transformação dos dados.
- **Cloud Run Jobs:** execução das aplicações de envio de mensagens.
- **Cloud Scheduler:** agendamento das execuções automatizadas.
- **Artifact Registry:** armazenamento das imagens Docker utilizadas pelos Cloud Run Jobs.

## Segurança e credenciais

Os arquivos de credenciais e informações sensíveis não são disponibilizados no repositório.

A pasta `mensagens/chave/` contém apenas um README de documentação no GitHub. Os arquivos de autenticação do Google Cloud e a URL do Slack Incoming Webhook devem ser configurados localmente ou no ambiente de execução.

## Objetivo do projeto

Desenvolver uma solução prática de Engenharia de Dados utilizando ferramentas modernas, integrando ingestão, transformação, modelagem analítica e automação de relatórios.

O projeto demonstra a aplicação de conceitos de Modern Data Stack em um cenário simulado de comércio eletrônico, desde a entrada dos dados até a disponibilização automatizada de indicadores de negócio.
