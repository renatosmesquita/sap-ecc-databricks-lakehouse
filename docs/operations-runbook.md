# Runbook operacional

## Pré-requisitos

- workspace Databricks ativo;
- catálogo/schema/volume provisionados;
- permissões de leitura nos arquivos e escrita nas tabelas;
- arquivos CSV sintéticos copiados para o Volume;
- cluster ou SQL compute compatível com Spark/Delta.

## Preparação

1. Criar catálogo e schema, por exemplo `sap_demo.analytics`.
2. Criar Volume `sap_raw`.
3. Copiar os CSVs de `data/raw/` para `/Volumes/sap_demo/analytics/sap_raw/`.
4. Ajustar os parâmetros no início dos notebooks.

## Ordem de execução

| Ordem | Notebook | Resultado |
|---|---|---|
| 1 | 01_bronze_ingestion | tabelas Bronze |
| 2 | 02_silver_transformations | tabelas Silver |
| 3 | 03_gold_model | dimensões e fatos Gold |
| 4 | 04_data_quality_and_reconciliation | resultados de controles |

## Validação pós-execução

- conferir contagens Bronze/Silver;
- conferir duplicidades em VBAP e EKPO;
- conferir órfãos de cabeçalho;
- conferir valores agregados nas fatos;
- executar `gold_queries.sql`.

## Falhas comuns

| Sintoma | Causa provável | Ação |
|---|---|---|
| Path inexistente | Volume/caminho incorreto | Validar catálogo, schema e volume |
| Tabela não encontrada | Notebook anterior não executado | Executar na ordem |
| Erro de tipo | CSV com formato divergente | Revisar schema e dados |
| Duplicidade | Chave repetida no arquivo | Investigar origem; não deduplicar sem regra |
| Órfãos | Extração inconsistente ou amostra incompleta | Registrar exceção e validar extração |

## Reprocessamento

No laboratório, Silver e Gold são recriadas. Os notebooks sobrescrevem as tabelas do laboratório para tornar a execução reproduzível. Em produção, substituir essa estratégia por ingestão incremental com identificador de lote, watermark/CDC e `MERGE` idempotente, conforme a fonte permitir.

## Rollback

Em laboratório, recriar tabelas a partir dos arquivos sintéticos. Em produção, rollback deve seguir política de versionamento Delta, retenção, aprovação e plano de recuperação da organização.
