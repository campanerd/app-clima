import tkinter
from tkinter import *
from tkinter import ttk

# importações para os dados
import requests
from datetime import datetime, timedelta
import json
import pytz
import pycountry_convert as pc
from timezonefinder import TimezoneFinder

# importando pillow
from PIL import Image, ImageTk

cor0 = "#444466"  # preto
cor1 = "#feffff"  # branco
cor2 = "#6f9fbd"  # azul

fundo_dia = "#6cc4cc"
fundo_noite = '#484f60'
fundo_tarde = '#bfb86d'

fundo = fundo_dia

janela = Tk()
janela.title('')
janela.geometry('320x350')
janela.configure(bg=fundo)

ttk.Separator(janela, orient=HORIZONTAL).grid(row=0, columnspan=1, ipadx=157)

# criando frames
frame_top = Frame(janela, width=320, height=50, bg=cor1, pady=0, padx=0)
frame_top.grid(row=1, column=0)

frame_corpo = Frame(janela, width=320, height=300, bg=fundo, pady=12, padx=0)
frame_corpo.grid(row=2, column=0, sticky=NW)

estilo = ttk.Style(janela)
estilo.theme_use('clam')

global imagem

# função que retorna as informações
def informacao():
    global fundo, imagem
    chave = '5ed43870b4614fabb9992f6473355886'
    cidade = e_local.get()
    api_link = 'https://api.openweathermap.org/data/2.5/weather?q={}&appid={}'.format(cidade, chave)

    # fazendo chamada da API usando request
    r = requests.get(api_link)

    # convertendo os dados presentes na variável r em dicionário
    dados = r.json()

    if dados.get('cod') != 200:
        l_cidade['text'] = 'Cidade não encontrada!'
        return

    # obtendo país e hora
    pais_codigo = dados['sys']['country']

    # ----------zona----------
    latitude = dados['coord']['lat']
    longitude = dados['coord']['lon']

    # Usando TimezoneFinder para obter o fuso horário
    tf = TimezoneFinder()
    resultado = tf.timezone_at(lng=longitude, lat=latitude)

    zona = pytz.timezone(resultado)  # Usando timezone encontrado

    # ----------país---------- 
    pais = pytz.country_names[pais_codigo]

    # ----------hora atual----------
    hora_utc = datetime.now(pytz.UTC)  # Obter hora UTC moderna
    hora_atual = hora_utc.astimezone(zona)  # Converter para o fuso horário da cidade

    zona_horas = hora_atual.strftime('%d/%m/%Y | %H:%M:%S')  # Formatar a hora corretamente

    # ----------tempo----------
    tempo = dados['main']['temp']
    pressao = dados['main']['pressure']
    humidade = dados['main']['humidity']
    velocidade = dados['wind']['speed']
    desc = dados['weather'][0]['description']

    def pais_para_continente(i):
        pais_alpha = pc.country_name_to_country_alpha2(i)
        pais_continente_codigo = pc.country_alpha2_to_continent_code(pais_alpha)
        pais_continente_nome = pc.convert_continent_code_to_continent_name(pais_continente_codigo)

        return pais_continente_nome

    continente = pais_para_continente(pais)

    # passando informações nas labels
    l_cidade['text'] = cidade + ' - ' + pais + ' / ' + continente
    l_data['text'] = zona_horas
    l_humidade['text'] = humidade
    l_pressao['text'] = 'Pressão : ' + str(pressao)
    l_porc['text'] = '%'
    l_h_nome['text'] = 'Umidade'
    l_vel['text'] = 'Velocidade do vento: ' + str(velocidade)
    l_desc['text'] = desc

    # lógica para trocar o background
    zona_periodo = hora_atual.hour  # Agora você usa a hora convertida corretamente

    if zona_periodo <= 5:
        imagem = Image.open('ProjetosYt/Pasta_Clima/app_clima/lua.png')
        fundo = fundo_noite

    elif zona_periodo <= 11:
        imagem = Image.open('ProjetosYt/Pasta_Clima/app_clima/sol_dia.png')
        fundo = fundo_dia

    elif zona_periodo <= 17:
        imagem = Image.open('ProjetosYt/Pasta_Clima/app_clima/sol_tarde.png')
        fundo = fundo_tarde

    elif zona_periodo <= 23:
        imagem = Image.open('ProjetosYt/Pasta_Clima/app_clima/lua.png')
        fundo = fundo_noite

    imagem = imagem.resize((130, 130))  
    imagem = ImageTk.PhotoImage(imagem)

    l_icon = Label(frame_corpo, image=imagem, bg=fundo)
    l_icon.place(x=180, y=50)

    # passando informações nas labels
    janela.configure(bg=fundo)
    frame_top.configure(bg=fundo)
    frame_corpo.configure(bg=fundo)

    l_cidade['bg'] = fundo
    l_data['bg'] = fundo
    l_humidade['bg'] = fundo
    l_pressao['bg'] = fundo
    l_porc['bg'] = fundo
    l_h_nome['bg'] = fundo
    l_vel['bg'] = fundo
    l_desc['bg'] = fundo

# configurando frame top
e_local = Entry(frame_top, width=20, justify='left', font=('', 14), highlightthickness=1, relief='solid')
e_local.place(x=15, y=10)
b_local = Button(frame_top, command=informacao, text='Ver clima', bg=cor1, fg=cor2, font=('Ivy 9 bold'), relief='raised', overrelief=RIDGE)
b_local.place(x=250, y=10)

# configurando frame corpo
l_cidade = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=('Arial 14'))
l_cidade.place(x=10, y=4)

l_data = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=('Arial 10'))
l_data.place(x=10, y=54)

l_humidade = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=('Arial 45'))
l_humidade.place(x=10, y=100)

l_porc = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=('Arial 11 bold'))
l_porc.place(x=85, y=110)

l_h_nome = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=('Arial 10'))
l_h_nome.place(x=85, y=140)

l_pressao = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=('Arial 10'))
l_pressao.place(x=10, y=184)

l_vel = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=('Arial 10'))
l_vel.place(x=10, y=212)

l_desc = Label(frame_corpo, text='', anchor='center', bg=fundo, fg=cor1, font=('Arial 10'))
l_desc.place(x=170, y=190)

janela.mainloop()


