# SAP ECC + Databricks Lakehouse
### Engenharia de Dados para Analytics de Compras e Vendas

> Projeto demonstrativo de portfólio. Não é uma ferramenta de conversão ECC → S/4HANA e não implementa escrita em tabelas internas do SAP.

## 1. Objetivo

Construir uma plataforma analítica no Databricks a partir de extratos sintéticos de SAP ECC (cenário de origem Oracle), cobrindo os processos de **compras (MM)** e **vendas (SD)**.

O projeto demonstra:
- ingestão batch de arquivos extraídos do ERP;
- arquitetura Medallion com Delta Lake (Bronze, Silver e Gold);
- tratamento de chaves SAP com zeros à esquerda;
- junções por chaves compostas e validação de granularidade;
- qualidade, auditoria e reconciliação;
- processamento incremental com `MERGE`;
- indicadores operacionais e insights acionáveis;
- consumo SQL por ferramentas analíticas.

## 2. O que este projeto não pretende fazer

- Não converte ECC para S/4HANA.
- Não substitui SAP Migration Cockpit, SAP DMLT ou ferramentas de migração especializadas.
- Não acessa diretamente o banco Oracle produtivo.
- Não escreve em tabelas standard do SAP.
- Não afirma que os dados sintéticos representam integralmente o dicionário SAP de uma instalação real.

A extração de um ambiente SAP real dependeria de autorização, conectividade, estratégia de extração e mecanismos aprovados pela equipe SAP (por exemplo, extrações controladas, APIs, CDS views, ODP ou ferramentas corporativas).

## 3. Cenário de negócio

Uma companhia quer consolidar compras e vendas do ECC para responder:
1. Qual o valor de pedidos de venda por organização comercial, cliente e material?
2. Quais pedidos de compra estão em aberto ou apresentam atraso?
3. Quais materiais concentram maior volume comprado e vendido?
4. Existem inconsistências entre cabeçalhos e itens?
5. Quais exceções devem gerar uma ação operacional?

## 4. Arquitetura

```text
SAP ECC (MM / SD) - origem conceitual
          |
          | Extração autorizada / arquivos CSV do projeto
          v
     Landing / Volumes
          |
          v
   BRONZE - Delta
   cópia técnica + metadados de ingestão
          |
          v
   SILVER - Delta
   padronização, chaves, deduplicação,
   integridade e regras de qualidade
          |
          v
   GOLD - Delta
   fatos e dimensões para analytics
          |
          +--> Databricks SQL
          +--> Power BI / Excel (conector apropriado)
          +--> alertas / workflow operacional
```

## 5. Escopo de dados

| Processo | Tabelas de referência | Granularidade principal |
|---|---|---|
| Cadastro de materiais | MARA | 1 linha por MATNR |
| Texto de materiais | MAKT | MATNR + SPRAS |
| Clientes | KNA1 | 1 linha por KUNNR |
| Vendas - cabeçalho | VBAK | 1 linha por VBELN |
| Vendas - itens | VBAP | VBELN + POSNR |
| Compras - cabeçalho | EKKO | 1 linha por EBELN |
| Compras - itens | EKPO | EBELN + EBELP |

Os campos são um subconjunto didático. Em projetos reais, o mapeamento deve ser validado contra a versão ECC, módulos ativos, customizing, extensões Z e regras funcionais.

## 6. Estrutura do repositório

```text
sap-ecc-databricks-lakehouse/
├── README.md
├── docs/
│   ├── architecture.md
│   ├── data-dictionary.md
│   ├── data-quality.md
│   ├── operations-runbook.md
│   ├── business-rules.md
│   └── limitations-and-decisions.md
├── data/raw/                 # CSVs sintéticos
├── databricks/
│   ├── notebooks/            # notebooks em formato fonte Python
│   └── sql/                  # DDL e consultas Gold
├── src/
│   └── data_contracts.py
├── tests/
│   └── test_data_contracts.py
└── .github/workflows/
    └── python-tests.yml
```

## 7. Como executar no Databricks

1. Crie um workspace ou use um workspace de laboratório.
2. Crie um catálogo e schema, por exemplo `sap_demo.analytics`.
3. Faça upload da pasta `data/raw` para um Volume ou ajuste o caminho de entrada nos notebooks.
4. Importe os arquivos de `databricks/notebooks` como notebooks Python.
5. Execute na ordem:
   - `01_bronze_ingestion`
   - `02_silver_transformations`
   - `03_gold_model`
   - `04_data_quality_and_reconciliation`
6. Execute as consultas de `databricks/sql/gold_queries.sql`.

Os notebooks usam `/Volumes/<catalog>/<schema>/<volume>/sap_raw/` como caminho de entrada. Ajuste `CATALOG`, `SCHEMA` e `VOLUME` no início do primeiro notebook e mantenha os mesmos valores nos demais.

## 8. Modelo analítico proposto

- `dim_material`
- `dim_customer`
- `dim_date` (opcional para evolução)
- `fact_sales_order_item` — granularidade: pedido de venda + item (`VBELN`, `POSNR`)
- `fact_purchase_order_item` — granularidade: pedido de compra + item (`EBELN`, `EBELP`)

**Importante:** não some valores de cabeçalho repetidos após juntar cabeçalho e itens. As medidas de item devem ser agregadas na granularidade do item. Valores de cabeçalho, como `VBAK-NETWR`, não devem ser somados por item sem uma regra explícita.

## 9. Regras de qualidade demonstradas

- chaves obrigatórias não nulas;
- unicidade de chaves simples e compostas;
- preservação de zeros à esquerda;
- integridade referencial entre cabeçalho e item;
- quantidades e valores não negativos no conjunto demonstrativo;
- reconciliação da contagem de registros entre camadas;
- rastreabilidade por `source_file`, `ingestion_timestamp` e `record_hash`.

## 10. Evoluções sugeridas

- substituir CSV por extração real aprovada via SAP ODP/CDS/API ou ferramenta corporativa;
- implementar Auto Loader para arquivos contínuos;
- parametrizar execução com Lakeflow Jobs;
- aplicar Unity Catalog, grants e lineage;
- adicionar CDC somente se houver fonte e mecanismo de captura adequados;
- adicionar histórico SCD Tipo 2 para dimensões quando houver requisito temporal;
- integrar alertas com ITSM após aprovação de regras e responsáveis.

## 11. Aviso de portfólio

Os arquivos deste repositório são sintéticos e destinados a demonstrar engenharia de dados. Não contêm dados de clientes reais, credenciais ou conexões com SAP.
