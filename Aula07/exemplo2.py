

previsoes = [ 'ensolarado' , 'Nublado' , 'chuvoso' , 'tempestade' , 'ensolarado']
print(previsoes)

previsao_feliz = 'Ensolarado'
previsao_mediana = 'Nublado'
previsao_triste = 'chuvoso' , 'tempestade'

for p in previsoes:
    print(p)

    if p == previsao_feliz:
        print('o dia vai estar lindo para passear!')
    elif p == previsao_mediana:
        print('O dia vai estar nublado!')
    elif p == previsao_triste:
        print('nao saia de casa')
    else:
        print('Error!')