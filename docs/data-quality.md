# Qualidade, auditoria e reconciliação

## Controles por camada

### Bronze
- arquivo recebido e tamanho;
- data/hora da ingestão;
- nome do arquivo;
- quantidade de linhas;
- preservação do payload original.

### Silver
- schema esperado;
- chaves obrigatórias;
- unicidade de chaves;
- formato de datas e decimais;
- integridade referencial;
- registro de rejeições.

### Gold
- granularidade documentada;
- reconciliação de contagem e somatórios;
- ausência de duplicidade na chave da fato;
- consistência das dimensões conformadas.

## Reconciliação proposta

Para cada tabela/arquivo, comparar:
- quantidade extraída na origem;
- quantidade carregada em Bronze;
- quantidade válida em Silver;
- quantidade rejeitada;
- quantidade publicada em Gold (quando aplicável).

Em ambiente real, guardar também identificador de execução, watermark, hash de arquivo e totais de controle fornecidos pela extração.
