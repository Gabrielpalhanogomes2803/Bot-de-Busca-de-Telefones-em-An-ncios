📞 Bot de Busca de Telefones em Anúncios

Crawler em Python para capturar números de telefone publicados em anúncios do site Django Anúncios (projeto educacional).

📘 Sobre o Projeto

Este projeto é um crawler automatizado desenvolvido para acessar anúncios de automóveis, coletar os links disponíveis, visitar cada anúncio e tentar extrair números de telefone presentes na descrição.

Ele utiliza web scraping com requests + BeautifulSoup e emprega multithreading para acelerar o processo.
Todos os telefones encontrados são salvos automaticamente em um arquivo CSV.

O projeto tem fins puramente educacionais, como estudo de raspagem de dados, expressões regulares e automação.

🚀 Funcionalidades

✔️ Coleta automática de links dos anúncios
✔️ Raspagem eficiente do HTML
✔️ Extração de telefones com regex completa
✔️ Execução paralela com threads
✔️ Salvamento automático em telefones.csv
✔️ Código limpo e fácil de expandir

🧰 Tecnologias Utilizadas

Python 3

requests

BeautifulSoup4

re (Regex)

threading

📦 Instalação

Clone o repositório:

git clone https://github.com/Gabrielpalhanogomes2803/Bot-de-Busca-de-Telefones-em-An-ncios.git


Entre na pasta:

cd Bot-de-Busca-de-Telefones-em-An-ncios


(Opcional) Crie um ambiente virtual:

python3 -m venv venv
source venv/bin/activate     # Linux/macOS
venv\Scripts\activate        # Windows


Instale as dependências:

pip install -r requirements.txt

▶️ Como Executar

Execute o script principal:

python crawler.py


O programa irá:

Acessar a página de anúncios

Coletar todos os links

Abrir cada anúncio

Buscar telefones na descrição

Salvar tudo no CSV

📄 Arquivo requirements.txt

Todas as dependências do projeto foram exportadas com:

pip freeze > requirements.txt


O arquivo contém os pacotes e versões exatas utilizadas no ambiente.
Para recriar o ambiente:

pip install -r requirements.txt

📁 Estrutura do Projeto
├── crawler.py
├── telefones.csv
├── requirements.txt
└── README.md

🛡️ Aviso Importante

Projeto criado apenas para fins de estudo.
Sempre respeite os Termos de Serviço dos sites antes de realizar scraping em produção.

💡 Melhorias Futuras

Remover telefones duplicados

Capturar mais informações dos anúncios

Melhorar o regex para formatos especiais

Registrar erros em arquivo de log

Salvar os dados em um banco SQLite

Criar uma interface gráfica ou API REST

📜 Licença

Este projeto é open-source e distribuído sob a licença MIT.
