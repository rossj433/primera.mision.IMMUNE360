import matplotlib.pyplot as plt

# Datos estimados
universidades = ['INTEC', 'UNIBE', 'PUCMM', 'UNPHU', 'UNICARIBE']
costos = [200000, 95000, 85000, 75000, 60000]  # en RD$ por semestre

plt.figure(figsize=(10, 6))
bars = plt.bar(universidades, costos, color=['navy','crimson','darkgreen','purple','orange'])
plt.title('Universidades más costosas en República Dominicana (costo estimado por semestre)')
plt.xlabel('Universidad')
plt.ylabel('Costo por semestre (RD$)')
plt.ylim(0, max(costos) * 1.1)

# Etiquetas sobre las barras
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, height * 1.01,
             f'{int(height):,}', ha='center', va='bottom')

plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()
