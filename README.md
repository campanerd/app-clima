# ☁️ Aplicativo de Clima em Tempo Real

Aplicativo desktop desenvolvido em **Python com Tkinter** que exibe informações climáticas em tempo real a partir do nome da cidade informada pelo usuário.  
O sistema consome dados da **API OpenWeatherMap**, calcula corretamente o **fuso horário local**, identifica **país e continente**, e adapta a **interface visual conforme o período do dia**.

---

## 🌍 Funcionalidades

-  Busca do clima por nome da cidade
-  Informações climáticas em tempo real
-  Umidade do ar
-  Velocidade do vento
-  Pressão atmosférica
-  Hora e data locais da cidade pesquisada
-  Identificação de país e continente
-  Alteração automática do fundo conforme o horário:
    - 🌅 Manhã
    - ☀️ Tarde
    - 🌙 Noite
-  Ícones dinâmicos (sol / lua)
-  Tratamento de erro para cidades inválidas

---

## 🖥 Interface Gráfica

- Interface simples e intuitiva
- Atualização dinâmica de cores e imagens
- Layout compacto e leve
- Aplicação desktop multiplataforma

---

## 🧠 Organização do Código

- **main.py**
  - Interface gráfica (Tkinter)
  - Consumo da API OpenWeatherMap
  - Tratamento de dados JSON
  - Conversão de fuso horário
  - Lógica de mudança de tema (dia / tarde / noite)
  - Atualização dinâmica dos elementos visuais

---

## 🛠 Tecnologias Utilizadas

- **Python 3**
- **Tkinter**
- **Requests**
- **Pillow (PIL)**
- **OpenWeatherMap API**
- **pytz**
- **timezonefinder**
- **pycountry-convert**

---

## 📦 Instalação das Dependências

```bash
pip install requests pillow pytz timezonefinder pycountry-convert
