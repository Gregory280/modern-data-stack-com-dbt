SELECT
  inicio_semana,
  fim_semana,
  qtd_pedidos,
  qtd_clientes,
  qtd_unidades_vendidas,
  valor_bruto_vendas,
  ticket_medio
FROM
  `minha-loja-513715.relatorios.resumo_vendas_semanal`
ORDER BY
  atualizado_em DESC
LIMIT 1;