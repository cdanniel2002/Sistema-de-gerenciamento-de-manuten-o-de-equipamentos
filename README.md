
# Manutec

## Introdução

O Manutec é uma aplicação desktop desenvolvida para auxiliar no gerenciamento da manutenção de equipamentos em instituições de ensino. O sistema tem como objetivo organizar o registro de equipamentos, a abertura de solicitações de manutenção, a atribuição de técnicos responsáveis e o acompanhamento dos serviços realizados.

A aplicação busca centralizar essas informações, facilitando o gerenciamento das atividades de manutenção e proporcionando maior controle sobre as solicitações.

## Problemática

As instituições de ensino possuem diversos equipamentos utilizados em atividades acadêmicas e administrativas que, eventualmente, necessitam de manutenção. A ausência de um sistema centralizado pode dificultar o registro das solicitações, a identificação dos responsáveis e o acompanhamento dos serviços.

O Manutec busca solucionar esse problema por meio de uma aplicação que permite organizar as solicitações de manutenção, definir os técnicos responsáveis e acompanhar o estado dos serviços, desde a abertura da solicitação até a sua conclusão.

## Tecnologias Utilizadas

O Manutec é desenvolvido utilizando as seguintes tecnologias:

- Linguagem de programação:
  - [Python](https://www.python.org/)
- Interface gráfica:
  - [CustomTkinter](https://customtkinter.tomschimansky.com/)
- Banco de dados:
  - [SQLite](https://www.sqlite.org/)
- Diagramação:
  - [AstahUML](https://astahuml.com/)
- Ambiente de desenvolvimento:
  - [Visual Studio Code](https://code.visualstudio.com/)

## Instalação

Para executar o sistema, é necessário possuir o Python 3.10 ou superior instalado.

1. Baixe ou clone o repositório.
2. Abra o terminal na pasta principal do projeto.
3. Crie um ambiente virtual:

   ```powershell
   python -m venv .venv
   ```

4. Ative o ambiente virtual:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

5. Instale as dependências:

   ```powershell
   pip install -r requirements.txt
   ```

## Execução

Para iniciar a aplicação, execute:

```powershell
python main.py
```

O banco de dados será criado automaticamente na primeira execução.

### Primeiro Acesso

- E-mail: admin@manutec.com
- Senha: 123456

As credenciais iniciais são destinadas exclusivamente à demonstração acadêmica local.

## Teste de Integração

Para executar o teste de integração do sistema:

```powershell
python teste_integracao.py
```

## Equipe

- CARLOS DANNIEL GONÇALVES DA SILVA
- NOME DO INTEGRANTE
