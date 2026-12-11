
def formatar_moeda(valor):
  if valor is None:
    return "R$ 0,00"
  return (
    f"R$ {valor:,.2f}"
    .replace(",", "X")
    .replace(".", ",")
    .replace("X", ".")
  )
