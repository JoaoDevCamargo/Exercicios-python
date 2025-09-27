def select_sort(v):
    for i in range(len(v)):
        menor = i
        for j in range(i+1, len(v)):
            if v[j] < v[menor]:
                menor = j
        v[i], v[menor] = v[menor], v[i]
    return v

def ordenar(v, tipo):
    for i in range(len(v)):
        for j in range(i+1, len(v)):
            if tipo == "crescente":
                if v[i] > v[j]:
                    v[i], v[j] = v[j], v[i]
            else:
                if v[i] < v[j]:
                    v[i], v[j] = v[j], v[i]
    return v

def maior_menor(v):
    maior = v[0]
    menor = v[0]
    for i in v:
        if i > maior:
            maior = i
        if i < menor:
            menor = i
    return maior, menor

def segundo_menor(v):
    lista = []
    for i in v:
        if i not in lista:
            lista.append(i)
    for i in range(len(lista)):
        menor = i
        for j in range(i+1, len(lista)):
            if lista[j] < lista[menor]:
                menor = j
        lista[i], lista[menor] = lista[menor], lista[i]
    if len(lista) >= 2:
        return lista[1]

def remover_duplicados(v):
    lista = []
    for i in v:
        if i not in lista:
            lista.append(i)
    return lista

def ordenar_contar(v):
    for i in range(len(v)):
        for j in range(i+1, len(v)):
            if v[i] < v[j]:
                v[i], v[j] = v[j], v[i]
    pares = 0
    impares = 0
    for i in v:
        if i % 2 == 0:
            pares += 1
        else:
            impares += 1
    return v, pares, impares

def terceiro_maior(v):
    lista = []
    for i in v:
        if i not in lista:
            lista.append(i)
    for i in range(len(lista)):
        for j in range(i+1, len(lista)):
            if lista[i] < lista[j]:
                lista[i], lista[j] = lista[j], lista[i]
    if len(lista) >= 3:
        return lista[2]

def mediana(v):
    for i in range(len(v)):
        for j in range(i+1, len(v)):
            if v[i] > v[j]:
                v[i], v[j] = v[j], v[i]
    meio = len(v) // 2
    return v[meio]

v = [5, 2, 9, 1, 5, 6, 2, 9]

print("1:", select_sort(v.copy()))
print("2:", ordenar(v.copy(), "crescente"))
print("2:", ordenar(v.copy(), "decrescente"))
print("3:", maior_menor(v))
print("4:", segundo_menor(v))
print("5:", remover_duplicados(v))
print("6:", ordenar_contar(v.copy()))
print("7:", terceiro_maior(v))
print("8:", mediana(v.copy()))
