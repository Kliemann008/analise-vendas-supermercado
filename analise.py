import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('sales.csv')

# ============================================
# GRÁFICO 1: Faturamento por cidade
# ============================================
vendas_cidade = df.groupby('city')['total_price'].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
barras = plt.bar(vendas_cidade.index, vendas_cidade.values, color=['#667eea', '#764ba2', '#48bb78'])
plt.title('Faturamento por Cidade', fontsize=14, fontweight='bold')
plt.ylabel('Valor (R$)')

for barra in barras:
    altura = barra.get_height()
    plt.text(barra.get_x() + barra.get_width()/2., altura + 500,
             f'R$ {altura:,.0f}', ha='center', fontsize=10)

plt.tight_layout()
plt.savefig('grafico_cidades.png', dpi=150)
plt.show()

# ============================================
# GRÁFICO 2: Faturamento por categoria
# ============================================
vendas_categoria = df.groupby('product_category')['total_price'].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
barras = plt.bar(vendas_categoria.index, vendas_categoria.values, color=['#667eea', '#764ba2', '#48bb78', '#f6ad55', '#fc8181'])
plt.title('Faturamento por Categoria', fontsize=14, fontweight='bold')
plt.ylabel('Valor (R$)')

for barra in barras:
    altura = barra.get_height()
    plt.text(barra.get_x() + barra.get_width()/2., altura + 500,
             f'R$ {altura:,.0f}', ha='center', fontsize=10)

plt.tight_layout()
plt.savefig('grafico_categoria.png', dpi=150)
plt.show()