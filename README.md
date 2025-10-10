 Escola API - Guia de Instalação Simples
Uma API para gerenciar professores, turmas e alunos de forma fácil e organizada.



OPÇÃO 1: Com Docker (O MAIS FÁCIL!)
 Primeiro, instale o Docker:
Acesse: https://www.docker.com/products/docker-desktop/

Baixe para seu Windows ou Mac

Instale e reinicie o computador

Agora siga esses passos:
Passo 1: Abra o Prompt de Comando

Windows: Pressione Windows + R, digite cmd e Enter

Mac: Procure "Terminal" no Spotlight

Passo 2: Vá até a pasta do projeto

bash
cd C:\caminho\para\sua\pasta\EXPLORER
 Dica: Digite cd e arraste a pasta para o terminal!

Passo 3: Execute o comando mágico:

bash
docker-compose up -d
Passo 4: Espere ele configurar tudo 
(pode demorar alguns minutos na primeira vez)

Passo 5: Teste se funcionou!
Abra seu navegador e digite: http://localhost:5000

Pronto ! Sua API está funcionando!

 Para parar a API:
bash
docker-compose down

OPÇÃO 2: Sem Docker 
Primeiro, instale o Python:
Acesse: https://www.python.org/downloads/

Baixe a versão 3.8 ou superior

IMPORTANTE: Marque a opção "Add Python to PATH" durante a instalação

Agora siga esses passos:
Passo 1: Abra o Prompt de Comando/Terminal

Passo 2: Vá até a pasta do projeto:

bash
cd C:\caminho\para\sua\pasta\EXPLORER
Passo 3: Crie um "ambiente virtual" (uma caixinha isolada):

bash
python -m venv venv
Passo 4: Ative a caixinha:

bash
 No Windows:
venv\Scripts\activate

 No Mac/Linux:
source venv/bin/activate
 Quando der certo, você verá (venv) no início da linha!

Passo 5: Instale as peças necessárias:

bash
pip install -r requirements.txt
Passo 6: Configure o banco de dados:

bash
flask db init
flask db migrate
flask db upgrade
Passo 7: Agora rode a API!

bash
flask run
Passo 8: Você verá esta mensagem:

text
Running on http://127.0.0.1:5000
Pronto! Abra seu navegador em http://localhost:5000

 Para parar a API:
Aperte Ctrl + C no terminal

