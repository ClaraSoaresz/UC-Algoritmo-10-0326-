# Sem dicionário
matricula = 2026001
nome1 = "Ana Silva"
telefone1 = "9999-8888"

# Com dicionário
aluno = {
    "matricula": "Camila",
    "nome":"Ana Silva",
    "telefone": "9999-8888"
}

print(aluno)

contato = {
    "@camila": "Camila",
    "@paola": "Paola",
    "@sheron":"Sheron",
    "@bruna": "Bruna"
}

print(contato)
print(type(contato))

# acesso direto ao dicionário
print(contato["@camila"])

#acesso seguro com get
print(contato.get("@paola"))
print(contato.get("@inexistente"))
print(contato.get("@inexistente", "Não encontrado"))

print("Original: ", contato) #acessando a lista original]

#add novo elemento
contato["@giovanna"] = "Giovanna"
print("Após add: ", contato)

#atualiza elemento existente
contato["@paola"] = "Paola Oliveira"
print("Após add: ", contato)

contato.update(
    {
        "@bruna": "Bruna Marquezine",
        "@camila": "Camila Q."
    }
)

print("Após atualização: ", contato)

#pop: remove e retorna
removido = contato.pop("@sheron")
print(f"Removido: {removido}")
print("Após o pop: ", contato)

#clear esvazia tudo
copia = dict(contato)
contato.clear()
print("Após clear: ", contato)
print("Cópia: ", copia)
print("Número contato: ", len(contato))

contato.pop("@camila")
print("Após")

# Dicionário vazio
vazio = {}

# Dicionário com tipos mistos
dados = {
    "nom": "João",
    "idade": 25,
    "altura": 1.70,
    "ativo": True
}

print

("Vazio: ", vazio)
print("Vazio: ", dados)