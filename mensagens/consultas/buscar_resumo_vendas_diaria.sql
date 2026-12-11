SELECT
  data,
  qtd_pedidos,
  qtd_clientes,
  qtd_unidades_vendidas,
  valor_bruto,
  ticket_medio,
  atualizado_em
FROM
  `minha-loja-513715.relatorios.resumo_vendas_diaria`
ORDER BY
  data DESC,
  atualizado_em DESC
LIMIT 1;