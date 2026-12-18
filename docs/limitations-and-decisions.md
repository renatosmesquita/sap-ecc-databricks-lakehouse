# Limitações e decisões

1. Dados sintéticos; nenhum sistema SAP é acessado.
2. Extração representada por CSV; não há conector SAP implementado.
3. Escopo limitado a subconjunto de MM e SD.
4. Não há histórico completo de alterações, status de documentos, entregas, faturamento, recebimentos ou condições de preço.
5. Não há CDC real; incremental é uma evolução proposta.
6. Não é um projeto de migração ECC → S/4HANA.
7. Não há escrita no SAP.
8. A camada Gold é analítica, não uma réplica operacional do ERP.

A escolha do Databricks é justificada por processamento distribuído, Delta Lake, governança e integração analítica quando escala, variedade ou requisitos de plataforma justificarem a tecnologia. Para poucos arquivos e baixo volume, um banco relacional ou serviço ETL mais simples pode ser suficiente.
