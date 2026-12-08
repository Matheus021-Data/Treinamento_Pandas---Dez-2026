import pandas as pd

df = pd.read_excel(r"C:\Users\teteu\Documents\AULA_01\aula01\base_clientes_estudo_python.xlsx")
#print(df.head(10))  # ver cada coluna

#---------------------------------------------------------------------------------------------------------
#Columns= [id_cliente, nome, idade, cidade, estado, data_cadastro, segmento, renda_mensal, 
#produto_mais_recente, valor_ultima_compra, forma_pagamento, canal_cadastro, status, satisfacao_1_a_5]
#---------------------------------------------------------------------------------------------------------

# olhando os nomes das colunas
# print(df.columns())

#---------------------------------------------------------------------------------------------------------

# Ver os 5 últimos registros - linha
# print(df.tail(5))

#---------------------------------------------------------------------------------------------------------

# Seleciona uma linha aleatória - aqui usei para pegar 5
#print(df.sample(5))

#---------------------------------------------------------------------------------------------------------

# tipos de dados em cada coluna - mostra informções mais completas
#print(df['id_cliente'].describe())
#print(df['nome'].describe())

#---------------------------------------------------------------------------------------------------------

#EXISTE VALORES AUSENTES? loc forma mais avançada de procura e o isna() acha valores vazios
#print(df.loc[:].isna()) - uma forma
#print(df.isna()) - segunda 

#---------------------------------------------------------------------------------------------------------

#IDENTIFICAR COLUNAS MAIORES QUE 10000
#print(df[df['renda_mensal'] > 10000])
#teste = df[df['renda_mensal'] > 10000] #filtrando
#print(teste[['id_cliente', 'nome', 'renda_mensal']]) #mostrando o resultado do meu filtro

#---------------------------------------------------------------------------------------------------------
#TRANFORMA DATA EM DATA DD/MM/AAAA

dfnova_tabela = df
dfnova_tabela['data_cadastro'] = pd.to_datetime(dfnova_tabela['data_cadastro'], format = 'mixed', dayfirst=True) #mixed analisar cada linha
# print(dfnova_tabela.dtypes)

#---------------------------------------------------------------------------------------------------------

#VISUALIZANDO INFORMAÇÕES

# print('INFORMAÇÕES GERAIS')

# print(f"\nMediana das idades: {dfnova_tabela['idade'].median()}")
# print(f"\nMediana da renda mensal: {dfnova_tabela['renda_mensal'].median()}")
# print(f"\nValor da última compra: {dfnova_tabela['valor_ultima_compra'].iloc[-1]}")
# print(f"\nO produto mais repetido: {dfnova_tabela['produto_mais_recente'].value_counts().idxmax()}")
# print(f"\nCidade que mais aparece: {dfnova_tabela[['cidade', 'estado']].value_counts().idxmax()}") # idmax = pega o nome do produto mais repetido
# print(f"\nForma de pagamento mais utilizada: {dfnova_tabela['forma_pagamento'].value_counts().idxmax()}")
# print(f"\nClientes ativos: {len(dfnova_tabela[dfnova_tabela['status'] == 'Ativo'])}")
# print(f"\nClientes inativos: {len(dfnova_tabela[dfnova_tabela['status'] == 'Inativo'])}") #LEN = contador de linhas e caracteres
# print(f"\nClientes pendentes: {len(dfnova_tabela[dfnova_tabela['status'] == 'Pendente'])}")
# print(f"\nCliente com maior salário: {dfnova_tabela['renda_mensal'].max()}")
# print(f"\nCanal de cadastro mais utilizado: {dfnova_tabela['canal_cadastro'].value_counts().idxmax()}")
# print(f"\nSatisfação médio: {dfnova_tabela['satisfacao_1_a_5'].median()}")

#---------------------------------------------------------------------------------------------------------

#ANALISANDO DADOS APLICADOS A NEGÓCIO APLICADA AO NEGÓCIO 

#FATURAMENTO DA TABELA
faturemanto = dfnova_tabela['valor_ultima_compra'].sum()

#---------------------------------------------------------------------------------------------------------

#achar o top 5  que mais compraram - sortvalues e ascending=False organizado do maior para o menor
#clientes_top5 = dfnova_tabela.sort_values('valor_ultima_compra', ascending=False)[['id_cliente','nome']].head(5)
#print(f'\nFaturamento: R$ {faturemanto}'
#    f'\nOs 5 clientes com as maiores rendas: {clientes_top5}') 

#---------------------------------------------------------------------------------------------------------

#MÉDIA POR SEGMENTO
#0            Básico
# 1       Corporativo
# 8     Intermediário
# 10          Premium

# segmento_media = dfnova_tabela.groupby('segmento')['valor_ultima_compra'].mean() #metodo group by que junta classficações seguido de métodos

# segmento_media_basico = dfnova_tabela[dfnova_tabela['segmento'] == 'Básico']['valor_ultima_compra'].mean()
# segmento_media_corporativo= dfnova_tabela[dfnova_tabela['segmento'] == 'Básico']['valor_ultima_compra'].mean()
# segmento_media_intermediario = dfnova_tabela[dfnova_tabela['segmento'] == 'Básico']['valor_ultima_compra'].mean()
# segmento_media_prmium = dfnova_tabela[dfnova_tabela['segmento'] == 'Básico']['valor_ultima_compra'].mean()

# print(segmento_media) # com group by
# print(segmento_media_basico) # aqui eu fizz realizando por filtragem

#---------------------------------------------------------------------------------------------------------

#COMPARAR O FATURAMENTO 

# print(f'\nFaturamento: R$ {faturemanto :.2f}')

# fatu_forma_pagamento = dfnova_tabela.groupby(dfnova_tabela['forma_pagamento'])['valor_ultima_compra'].sum()
# print('\nFaturamento por forma de pagamento:'
#     f'\n{fatu_forma_pagamento}')

#---------------------------------------------------------------------------------------------------------

# fatu_cidade = dfnova_tabela.groupby(dfnova_tabela['cidade'])['valor_ultima_compra'].sum().idxmax() #sem idmax não retorna no nome da cidade
# print(fatu_cidade)

#---------------------------------------------------------------------------------------------------------

# satisfacao = dfnova_tabela.groupby('status')['satisfacao_1_a_5'].mean()
# print(satisfacao)

#---------------------------------------------------------------------------------------------------------
#MOSTRANDO OS MESES DE MAIOR CADASTRO E ADICIONANDO COLUNA E UM MÊS
meses = {
    1:'janeiro', 2:'fevereiro', 3:'março', 4:'abril', 5:'maio', 6:'Junho',
    7:'julho', 8:'agosto', 9:'setembro', 10:'outubro', 11:'novembro', 12:'Dezembro'
}

dfnova_tabela['mes'] = dfnova_tabela['data_cadastro'].dt.month
dfnova_tabela['mes'] = dfnova_tabela['mes'].replace(meses)
#print(dfnova_tabela['mes'])

#cadas_maior = dfnova_tabela.groupby('mes').size().idxmax() #size conta linha por linha e idmax trás o nome mais repetitdo
#print(cadas_maior)

#---------------------------------------------------------------------------------------------------------
#CRIANDO CLASSIFICAÇÃO E APREDENDO USAR O APPLY()

def classificar_renda(valor):
    
    if valor < 0.01:
        return 'Sem renda'

    elif valor <= 3000:
        return 'Baixa renda'

    elif valor <= 6000:
        return 'Media renda'

    elif valor <= 25000:
        return 'Media-alta renda'

    else:
        return 'Alta renda'

dfnova_tabela['classificacao'] = dfnova_tabela['renda_mensal'].apply(classificar_renda)

#print(dfnova_tabela['classificacao'])
#print(dfnova_tabela.groupby('classificacao').size().idxmax())

#---------------------------------------------------------------------------------------------------------
#FAZENDO UMA COMPARAÇÃO PERCENTUAL DE ATIVOS E INATIVOS, 250 cadastro   

# cadas_ativo = dfnova_tabela[dfnova_tabela['status'] == 'Ativo']['status'].count()
# cadas_ativo = (cadas_ativo /dfnova_tabela['id_cliente'].count()) * 100 
# cadas_inativo = dfnova_tabela[dfnova_tabela['status'] == 'Inativo']['status'].count()
# cadas_inativo = (cadas_inativo/dfnova_tabela['id_cliente'].count())*100

# print(f'Cadastro ativo percentual {cadas_ativo:.2f}%')
# print(f'\nCadastro inativo percetntual {cadas_inativo:.2f}%')