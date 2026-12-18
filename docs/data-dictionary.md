# Dicionário de dados (subconjunto didático)

Os nomes abaixo seguem convenções de tabelas/campos SAP comuns, mas o conteúdo é sintético e reduzido.

| Tabela | Campo | Descrição didática | Chave |
|---|---|---|---|
| MARA | MATNR | Identificador do material | PK |
| MARA | MTART | Tipo de material | |
| MARA | MATKL | Grupo de mercadorias | |
| MARA | MEINS | Unidade básica | |
| MAKT | MATNR | Material | PK composta |
| MAKT | SPRAS | Idioma | PK composta |
| MAKT | MAKTX | Texto do material | |
| KNA1 | KUNNR | Identificador do cliente | PK |
| KNA1 | NAME1 | Nome | |
| KNA1 | LAND1 | País | |
| VBAK | VBELN | Documento de vendas | PK |
| VBAK | ERDAT | Data de criação | |
| VBAK | AUART | Tipo de documento | |
| VBAK | VKORG | Organização de vendas | |
| VBAK | KUNNR | Cliente | FK conceitual |
| VBAK | WAERK | Moeda | |
| VBAP | VBELN | Documento de vendas | PK composta |
| VBAP | POSNR | Item do documento | PK composta |
| VBAP | MATNR | Material | FK conceitual |
| VBAP | KWMENG | Quantidade | |
| VBAP | NETWR | Valor líquido do item (exemplo) | |
| EKKO | EBELN | Documento de compras | PK |
| EKKO | BUKRS | Empresa | |
| EKKO | LIFNR | Fornecedor | |
| EKKO | EKORG | Organização de compras | |
| EKKO | BEDAT | Data do documento | |
| EKPO | EBELN | Documento de compras | PK composta |
| EKPO | EBELP | Item do documento | PK composta |
| EKPO | MATNR | Material | FK conceitual |
| EKPO | WERKS | Centro | |
| EKPO | MENGE | Quantidade | |
| EKPO | NETPR | Preço líquido | |

Observações:
- O projeto não modela todas as tabelas nem todas as relações de MM/SD.
- Fornecedores, centros, unidades, condições de preço, status e documentos subsequentes foram omitidos para manter o escopo executável.
- Campos e semântica devem ser confirmados no sistema e release reais.
