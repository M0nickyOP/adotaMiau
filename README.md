# API Adota Miau

Esse projeto tem como finalidade demonstrar as habilidades técnicas adquiridas ao longo do período desenvolvido dentro da Adas Academy. O conceito é baseado em uma simulação de abrigo de gatos. Nesse sistema, é possível cadastrar gatos e adotá-los através do id.

#

## Instruções para instalação
Atualize os pacotes
```
sudo apt update
```
Instale o banco de dados
```
sudo apt install postgresql
```
Clone o repositório
```
git clone https://github.com/M0nickyOP/adotaMiau.git
```
Instale os pré requisitos
```
pip install -r requirements.txt
```
Verifique o funcionamento
```
fastapi dev
```

## Rotas 
### Cats
| Método | Caminho | O que envio | Sucesso | Erros possíveis |
|---|---|---|---|---|
| POST | /cats | name,age_months,neutered | 201 + gato criado | 422 formato |
| GET | /cats |  -- | 200 - OK| -- |
| GET | /cats/{id} | id | 200 - OK| 404 - Gato não encontrado |
| DELETE | /cats/{id} | id | 204 - NO CONTENT | 404 - Gato não encontrado |
| PUT | /cats/{id} | id | 200 - OK| 404 - Gato não encontrado |


## Estrutura do projeto
```text
adotamiau/
├── app/
│ ├── __init__.py
│ ├── main.py
│ ├── database.py
│ ├── models.py
│ ├── schemas.py
├── routes/
| ├──__init__.py
│ ├── cats.py
│ └── adopters.py
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── adotamiau.postman_collection.json
└── README.md
```   

## Tecnologias
* Python 
* FastAPI   
* SQLalchemy  
* PostgreSQL 

## Ambiente 
OS: Zorin OS   
Python: 3.12    
IDE: Virtual Studio Code






