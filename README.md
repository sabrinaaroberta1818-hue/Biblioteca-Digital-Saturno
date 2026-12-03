# Saturno — Biblioteca Digital Pessoal

## 1. Sobre o projeto

O **Saturno** é um sistema de biblioteca digital pessoal desenvolvido para permitir a organização, o gerenciamento e a consulta de livros em um ambiente próprio.

A aplicação busca oferecer uma interface simples e intuitiva para cadastrar, visualizar, editar, excluir e organizar livros, além de permitir o armazenamento de arquivos digitais.

## 2. Funcionalidades

- Cadastro e gerenciamento de livros.
- Organização de livros por categorias.
- Consulta e pesquisa no catálogo.
- Adição e edição de informações bibliográficas.
- Gerenciamento de livros favoritos.
- Upload e armazenamento de arquivos digitais.
- Visualização de informações e estatísticas da biblioteca.

## 3. Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| HTML5 | Estrutura da interface. |
| CSS3 | Estilização e apresentação visual. |
| JavaScript | Interatividade do frontend. |
| Python | Desenvolvimento do backend. |
| Flask | Framework para comunicação e gerenciamento das rotas. |
| SQLite | Armazenamento dos dados. |
| Pytest | Execução de testes automatizados. |
| Ruff | Análise estática e padronização do código. |
| Git e GitHub | Versionamento e gerenciamento do projeto. |

## 4. Estrutura do projeto

Biblioteca-Digital-Saturno/
│
├── .github/workflows/  # Automação e validação
├── backend/            # Aplicação Flask
├── css/                # Estilos da interface
├── js/                 # Scripts JavaScript
├── tests/              # Testes automatizados
├── uploads/            # Arquivos enviados
├── biblioteca.db       # Banco de dados SQLite
├── index.html          # Página principal
├── requirements.txt    # Dependências Python
├── pytest.ini          # Configurações do Pytest
├── .gitignore          # Arquivos ignorados pelo Git
└── README.md           # Documentação do projeto

## 5. Instalação e execução

### Pré-requisitos

- Python 3.12 ou compatível.
- Visual Studio Code.
- Git.

### Instalação

Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

Acesse a pasta:

```bash
cd Biblioteca-Digital-Saturno
```

Crie um ambiente virtual:

```bash
py -m venv .venv
```

Ative o ambiente no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

### Execução

Inicie a aplicação:

```bash
python backend/app.py
```

Acesse pelo navegador:

```text
http://127.0.0.1:5000
```

## 6. Testes e validação

Para executar os testes automatizados:

```bash
python -m pytest -v
```

Para verificar a qualidade do código:

```bash
ruff check .
```

Para aplicar correções automáticas compatíveis:

```bash
ruff check . --fix
```

## 7. Banco de dados e armazenamento

O projeto utiliza SQLite para armazenar as informações da biblioteca.

A pasta `uploads/` é destinada aos arquivos digitais enviados pela aplicação, conforme as configurações do backend.

## 8. Versionamento

O projeto utiliza Git e GitHub para controle de versões e organização do desenvolvimento.

Os fluxos de validação automatizada são organizados em `.github/workflows/`.

## 9. Considerações finais

O Saturno foi desenvolvido com o objetivo de oferecer uma solução prática para o gerenciamento de uma biblioteca digital pessoal, integrando tecnologias web, armazenamento local e ferramentas de validação de software.