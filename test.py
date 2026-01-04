import requests
from datetime import datetime
import json
import pytz
import pycountry_convert as pc



chave = '5ed43870b4614fabb9992f6473355886'
cidade = 'Bangalo'
api_link= 'https://api.openweathermap.org/data/2.5/weather?q={}&appid={}'.format(cidade, chave)

#fazendo chamada da API usando request
r = requests.get(api_link)

#convertendo os dados presente na variável r em dicionário 
dados = r.json()
print(dados)

#obtendo zona, pais e horas
#################################################PAREI EM 1:12:05#################################

pais_codigo = dados['sys']['country']


#----------zona----------
zona_fuso = pytz.country_timezones[pais_codigo]

#----------país----------
pais = pytz.country_names[pais_codigo]

#----------data----------
zona = pytz.timezone(zona_fuso[0])
zona_horas = datetime.now(zona)
zona_horas = zona_horas.strftime('%d %m %Y | %H:%M:%S %p')

#----------tempo----------
tempo = dados['main']['temp']
pressao = dados['main']['pressure']
humidade = dados['main']['humidity']
velocidade = dados['wind']['speed']
desc = dados['weather'][0]['description']

#mudando informações

def pais_para_continente(i):
    pais_alpha = pc.country_name_to_country_alpha2(i)
    pais_continente_codigo = pc.country_alpha2_to_continent_code(pais_alpha)
    pais_continente_nome = pc.convert_continent_code_to_continent_name(pais_continente_codigo)

    return pais_continente_nome

continente = pais_para_continente(pais)

