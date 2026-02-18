## 🏢 Django Multi-Tenant com PostgreSQL

Este projeto demonstra uma implementação real de multi-tenancy usando:

- Python 3.12
- Django 5.2
- django-tenants 3.9
- PostgreSQL 17

Cada tenant possui isolamento lógico via schemas no PostgreSQL.

## Como testar em localmente

1. Faça o clone desse repositório
2. Prepare um ambiente virtual com a versão do python conforme `.python-version`
3. Instale as dependências `pip install -r requirements.txt`
4. Descompacte o arquivo `bkp\dump-django-tenant.zip` e restaure o banco
5. Faça uma cópia de `example.env` para `.env` e configure para a base restaurada
6. Execulte `python manage.py runserver` 

Nesse ponto a aplicação já deve estar funcionando.

## Credenciais
Se quiser acessar o `/admin` da aplicação, conforme o banco restaurado, use as credenciais abaixo:
- username: `django`
- password: `tenant`
  - Ou crie um novo super usuário com `python manage.py createsuperuser`, se preferir 

## Domínios
Foram configurados dois tenants para testar as configurações:
- tenant.t1.localhost
- tenant.t2.localhost

Não esquecer de usar a porta. Ex.: `tenant.t1.localhost:8000`. 

Não esquecer de configurar os hosts do Linux/Windows/Mac para aessar o domínio acima.

Será exibito uma json com informação de qual tenant está sendo acessado no momento.

### Tenant 1
![img.png](img.png)

### Tenant 2
![img_2.png](img_2.png)

