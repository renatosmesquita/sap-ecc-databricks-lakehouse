# Regras de negócio e insights acionáveis

## Vendas

- Uma linha em `fact_sales_order_item` representa um item de pedido (`VBELN`, `POSNR`).
- Valor vendido demonstrativo é a soma de `VBAP.NETWR` por item.
- Analisar valor e quantidade por cliente, material, organização comercial e período.
- Clientes sem cadastro correspondente devem ser sinalizados como exceção, não descartados silenciosamente.

## Compras

- Uma linha em `fact_purchase_order_item` representa um item (`EBELN`, `EBELP`).
- Valor estimado do item = `MENGE * NETPR / PEINH`.
- O dataset sintético não possui histórico de recebimento nem data de entrega confirmada; portanto, não permite calcular atraso real ou saldo aberto de recebimento.

## Gatilhos de gestão (exemplos)

| Condição | Severidade | Ação sugerida |
|---|---|---|
| Item de venda sem cabeçalho | Crítica | Abrir incidente de integridade e bloquear publicação do lote Gold |
| Material sem cadastro | Alta | Encaminhar para time mestre de materiais |
| Cliente sem cadastro | Alta | Encaminhar para cadastro/SD |
| Valor ou quantidade negativa | Média/Alta | Revisar regra de origem e documento |
| Variação de volume acima de limite definido | Média | Gerar alerta para análise operacional |

Os limites devem ser parametrizados com a área de negócio. Não existe threshold universal.
