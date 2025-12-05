# media escolar de 5 estudantes

media = []

for n in range(5):
   notas = float(input('Digite a nota média do aluno: '))
   media.append(notas)

print(media)

for i in media:
   if i >= 7:
    print('APROVADO')
   else:
    print('REPROVADO')   



    