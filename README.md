```markdown
# 🐍 Repositório de Estudos de Lógica de Programação com Python

Este repositório serve como uma coleção prática de exercícios e exemplos de código Python, focados no desenvolvimento e aprimoramento da lógica de programação.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🧐 Sobre o Projeto

O `estudos-logica-com-python` é um repositório didático projetado para auxiliar no aprendizado e na prática de conceitos fundamentais de lógica de programação utilizando a linguagem Python. Ele aborda a decomposição de problemas em passos menores e a organização sistemática desses passos para a criação de soluções algorítmicas.

A estrutura do projeto visa fornecer um ambiente hands-on, onde cada script no diretório `code-atividades/` representa um exercício ou um exemplo prático de um conceito específico. O objetivo é permitir que o estudante execute, modifique e compreenda o funcionamento de algoritmos básicos e intermediários.

Um exemplo notável de modularização e organização é o script `main.py`, que interage com o módulo `calcArea.py` para demonstrar o cálculo de áreas de diferentes figuras geométricas. Essa abordagem ilustra a importância de separar responsabilidades e reutilizar código.

Além dos exemplos práticos, o projeto é complementado por uma Wiki detalhada, que oferece o embasamento teórico para os conceitos abordados, incluindo:
*   [Introdução a Lógica de Programação](https://github.com/alinealien/estudos-logica-com-python/wiki/1.-L%C3%B3gica-de-Programa%C3%A7%C3%A3o)
*   [Estrutura de Dados](https://github.com/alinealien/estudos-logica-com-python/wiki/2.-Estrutura-de-Dados)
*   [Programação Orientada a Objetos](https://github.com/alinealien/estudos-logica-com-python/wiki/3.-Programa%C3%A7%C3%A3o-Orientada-a-Objetos)

## ✨ Funcionalidades

*   **Coleção de Exercícios Práticos:** Diversos scripts Python (`ex001.py` a `ex048.py` e outros) que cobrem uma ampla gama de problemas de lógica de programação.
*   **Exemplos de Estruturas de Controle:** Implementações práticas de condicionais (`if/elif/else`), laços de repetição (`for`, `while`).
*   **Manipulação de Dados:** Exemplos de entrada e saída de dados, manipulação de strings, números e tipos básicos.
*   **Modularização de Código:** Demonstração de como organizar funções em módulos separados, como visto na interação entre `main.py` e `calcArea.py` para o cálculo de áreas geométricas.
*   **Tratamento Básico de Erros:** Implementação de blocos `try-except` para lidar com entradas inválidas do usuário.

## 🛠️ Tecnologias

*   **Python:** Linguagem de programação principal utilizada em todos os exercícios e exemplos. (Versão recomendada: Python 3.x)

## 🚀 Como Começar

Para configurar e executar os exemplos deste repositório em sua máquina local, siga as instruções abaixo.

### Pré-requisitos

Certifique-se de ter o Python 3.x instalado em seu sistema. Você pode verificar a versão instalada com o comando:

```bash
python --version
# ou
python3 --version
```

Se precisar instalar o Python, visite o [site oficial do Python](https://www.python.org/downloads/).

### Instalação

1.  **Clone o repositório:**
    Utilize o Git para clonar o repositório para sua máquina local:

    ```bash
    git clone https://github.com/tertudev/estudos-logica-com-python.git
    ```

2.  **Navegue até o diretório do projeto:**

    ```bash
    cd estudos-logica-com-python
    ```

### Execução

Os exercícios estão localizados no diretório `code-atividades/`. Você pode executar qualquer script individualmente.

1.  **Navegue até o diretório de atividades:**

    ```bash
    cd code-atividades
    ```

2.  **Execute um exercício específico:**
    Para executar um dos scripts de exercício (ex: `ex001.py`), use o comando:

    ```bash
    python ex001.py
    # ou
    python3 ex001.py
    ```

3.  **Execute o exemplo de cálculo de áreas (`main.py`):**
    Este script demonstra a modularização e um menu interativo:

    ```bash
    python main.py
    # ou
    python3 main.py
    ```

    Siga as instruções no console para interagir com o programa de cálculo de áreas.

## 📂 Estrutura

A estrutura de diretórios do projeto é organizada da seguinte forma:

```
.
├── code-atividades/
│   ├── 041.py
│   ├── __pycache__/             # Diretório gerado pelo Python para arquivos compilados (.pyc)
│   ├── calcArea.py              # Módulo com funções para cálculo de áreas geométricas
│   ├── ex001.py                 # Exemplo de exercício de lógica de programação
│   ├── ...                      # Outros arquivos de exercícios (ex002.py a ex048.py, ex20.py a ex46.py)
│   ├── main.py                  # Ponto de entrada para o exemplo de cálculo de áreas
│   └── ...
└── README.md                    # Este arquivo de documentação
```

*   `code-atividades/`: Contém todos os scripts Python que implementam os exercícios e exemplos práticos de lógica de programação.
*   `code-atividades/calcArea.py`: Define funções reutilizáveis para calcular a área de diferentes figuras geométricas.
*   `code-atividades/main.py`: Um script interativo que utiliza as funções de `calcArea.py` para demonstrar o cálculo de áreas através de um menu.

## 🤝 Contribuição

Contribuições são bem-vindas! Se você deseja aprimorar este repositório, adicionar novos exercícios ou corrigir algo, siga os passos abaixo:

1.  Faça um fork do projeto.
2.  Crie uma nova branch (`git checkout -b feature/sua-feature`).
3.  Faça suas alterações e commit-as (`git commit -m 'Adiciona nova feature'`).
4.  Envie para a branch original (`git push origin feature/sua-feature`).
5.  Abra um Pull Request detalhando suas modificações.

## 📜 Licença

Este projeto está licenciado sob a Licença MIT. Consulte o arquivo `LICENSE` (se presente) ou a descrição da licença para mais detalhes.

```
Vamos codar o futuro! 🚀
