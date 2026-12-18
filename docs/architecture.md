# Arquitetura e decisões técnicas

## Contexto

O SAP ECC é tratado como sistema transacional de origem. O Databricks é a plataforma analítica downstream; não é o mecanismo de conversão do ERP.

## Fluxo lógico

1. **Extração:** processo externo autorizado gera arquivos consistentes por tabela/objeto.
2. **Landing:** arquivos imutáveis são disponibilizados em armazenamento acessível ao workspace.
3. **Bronze:** cópia fiel dos dados de origem, com metadados técnicos.
4. **Silver:** padronização de tipos, limpeza controlada, deduplicação e validações.
5. **Gold:** fatos em granularidade definida e dimensões conformadas.
6. **Consumo:** SQL Warehouse, Power BI ou Excel por conectores suportados.

## Por que não conectar diretamente ao Oracle?

O projeto não presume acesso direto ao banco subjacente do SAP. A estratégia de extração deve considerar consistência transacional, impacto de carga, autorização, suporte SAP, semântica de aplicação e mecanismos de extração adequados. Ler tabelas diretamente pode ignorar regras de aplicação e não é uma recomendação universal.

## Chaves e granularidade

| Objeto | Chave |
|---|---|
| MARA | MATNR |
| MAKT | MATNR, SPRAS |
| KNA1 | KUNNR |
| VBAK | VBELN |
| VBAP | VBELN, POSNR |
| EKKO | EBELN |
| EKPO | EBELN, EBELP |

Chaves SAP frequentemente são representadas como CHAR com preenchimento à esquerda. Não remover zeros de identificadores sem uma regra de negócio documentada.

## Estratégia incremental

Para simplificar e permitir reexecução reproduzível, os notebooks do laboratório sobrescrevem as tabelas Bronze, Silver e Gold a cada execução. Em produção, a estratégia dependeria de watermark confiável, CDC/ODP, janela de extração, política de reprocessamento e `MERGE` idempotente.

## Segurança e governança

- segredos em Secret Scopes ou mecanismo corporativo equivalente;
- identidade de serviço com privilégio mínimo;
- Unity Catalog para governança de catálogo, schema, tabelas e permissões;
- mascaramento/filtragem conforme classificação de dados;
- retenção e auditoria definidas com Segurança, SAP Basis e Data Governance.
