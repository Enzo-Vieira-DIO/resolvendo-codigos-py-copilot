# Resolvendo Códigos em Python com GitHub Copilot

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![GitHub Copilot](https://img.shields.io/badge/GitHub%20Copilot-AI%20Assisted-purple?logo=github)
![DIO](https://img.shields.io/badge/DIO-Desafio%20Final-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

> Projeto desenvolvido durante a **Formação GitHub Certification** da [DIO](https://dio.me), demonstrando o uso do GitHub Copilot para acelerar a resolução de algoritmos em Python.

---

## 📋 Sumário

- [Objetivo](#-objetivo)
- [Algoritmos Implementados](#-algoritmos-implementados)
- [Como Usar o GitHub Copilot](#-como-usar-o-github-copilot-no-desenvolvimento)
- [Decisões Técnicas](#-decisões-técnicas-e-raciocínio)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Como Executar](#-como-executar)
- [Autor](#-autor)

---

## 🎯 Objetivo

Este projeto tem como objetivo **utilizar o GitHub Copilot** para auxiliar na solução de algoritmos em Python, explorando como essa ferramenta de inteligência artificial pode:

- ✅ Acelerar o desenvolvimento
- ✅ Sugerir códigos eficientes e boas práticas
- ✅ Melhorar a produtividade no processo de programação
- ✅ Servir como pair programmer para aprendizado

O desafio propõe **recriar ou aperfeiçoar** o projeto original da instrutora, aplicando os conceitos aprendidos nas videoaulas em um cenário real.

---

## 🧮 Algoritmos Implementados

| # | Algoritmo | Origem | Descrição |
|---|-----------|--------|-----------|
| 1 | **Verificação de Número Primo** | Curso (Aula 46) | Verifica se um número é primo usando loop até √n |
| 2 | **Calculadora Simples** | Curso (Aula 47) | Menu interativo com +, -, *, / e validação de divisão por zero |
| 3 | **Concatenação e Repetição** | Curso (Aula 46) | Combina concatenação de strings e repetição de texto |
| 4 | **Fatorial** | **Próprio** | Cálculo iterativo e recursivo com comparação de performance |
| 5 | **Verificador de Palíndromo** | **Próprio** | Verifica palavras/frases ignorando espaços e maiúsculas |

### 1. Verificação de Número Primo (`01_eh_primo.py`)

```python
def eh_primo(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True
```

**Otimizações aplicadas:**
- Retorno imediato para n < 2 e n == 2
- Elimina pares (exceto 2) antes do loop
- Loop apenas até √n pulando de 2 em 2 (apenas ímpares)

### 2. Calculadora Simples (`02_calculadora.py`)

```python
def dividir(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Divisão por zero não é permitida")
    return a / b
```

**Funcionalidades:**
- Menu interativo com 4 operações
- Validação robusta de entrada (try/except)
- Tratamento explícito de divisão por zero
- Type hints em todas as funções

### 3. Concatenação e Repetição (`03_concat_repet.py`)

Combina dois exercícios do curso em um único menu:
- **Concatenação**: junta dois inputs do usuário
- **Repetição**: repete um texto N vezes

### 4. Fatorial - Algoritmo Próprio (`04_fatorial.py`)

```python
def fatorial_iterativo(n: int) -> int:
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado

def fatorial_recursivo(n: int) -> int:
    if n <= 1:
        return 1
    return n * fatorial_recursivo(n - 1)
```

**Diferenciais:**
- Duas implementações (iterativa e recursiva)
- Comparação de performance com `time.perf_counter()`
- Validação de entrada (não-negativos)

### 5. Verificador de Palíndromo - Algoritmo Próprio (`05_palindromo.py`)

```python
def eh_palindromo(texto: str, ignorar_espacos=True, ignorar_case=True) -> bool:
    processado = "".join(texto.split()).lower()
    return processado == processado[::-1]
```

**Recursos:**
- Ignora espaços e pontuação opcionalmente
- Case-insensitive
- Exibe texto processado e invertido para debug

---

## 🤖 Como Usar o GitHub Copilot no Desenvolvimento

### Setup Inicial

1. **Instale a extensão** no VS Code: `GitHub Copilot` + `GitHub Copilot Chat`
2. **Autentique** com sua conta GitHub (necessário plano ativo ou trial)
3. **Abra o projeto** no GitHub Codespaces ou localmente

### Fluxo de Trabalho Recomendado

#### 1. **Comentário → Código** (Prompt Engineering)
```python
# Escreva um comentário descrevendo o que quer
def eh_primo(n: int) -> bool:
    # Copilot sugere a implementação completa
```

#### 2. **Chat Inline** (`Ctrl+I`)
- Selecione código → peça refatoração, testes, docs
- Ex: "Adicione type hints e docstring estilo Google"

#### 3. **Copilot Chat** (`Ctrl+Alt+I`)
- Perguntas amplas: "Como otimizar este algoritmo?"
- Geração de testes: "Crie testes pytest para esta função"
- Explicação: "Explique a complexidade temporal desta função"

#### 4. **Comandos Úteis**
- `/tests` - gera testes unitários
- `/doc` - gera documentação
- `/fix` - corrige bugs
- `/explain` - explica código selecionado

### Exemplos Práticos do Projeto

| Tarefa | Prompt Usado | Resultado |
|--------|--------------|-----------|
| Criar `eh_primo` | `# Função que verifica se n é primo usando raiz quadrada` | Implementação otimizada com type hints |
| Calculadora | `# Calculadora com menu, 4 operações, validação divisão por zero` | Código completo com dict de operações |
| Fatorial | `# Fatorial iterativo e recursivo com comparação de tempo` | Duas funções + benchmark automático |
| Palíndromo | `# Verifica palíndromo ignorando espaços e case` | Função flexível com parâmetros opcionais |
| Docstrings | Seleção + `/doc` | Docstrings Google-style em todas funções |
| Testes | Seleção + `/tests` | Testes pytest cobrindo edge cases |

### Dicas de Produtividade

> **💡 Dica**: O Copilot funciona melhor quando você **escreve a assinatura da função + docstring + comentário** antes de pedir o corpo.

```python
# Bom: contexto claro
def eh_palindromo(texto: str, ignorar_espacos: bool = True) -> bool:
    """Verifica se texto é palíndromo opcionalmente ignorando espaços."""
    # Copilot completa corretamente
```

> **⚠️ Atenção**: Sempre **revise** o código gerado. O Copilot pode:
> - Usar bibliotecas não instaladas
> - Ignorar edge cases específicos do seu domínio
> - Gerar código funcional mas não idiomático

---

## 🛠 Decisões Técnicas e Raciocínio

### 1. Estrutura de Pastas
```
algorithms/          # Cada algoritmo em arquivo separado
main.py              # Entry point unificado
README.md            # Documentação completa
```
**Por que?** Separação de responsabilidades, fácil navegação, escalável para novos algoritmos.

### 2. Type Hints em Todo Lugar
```python
def eh_primo(n: int) -> bool:
```
**Por que?** Legibilidade, suporte a IDE, detecção precoce de bugs, documentação viva.

### 3. Tratamento de Exceções Explícito
```python
try:
    num = int(input("Digite um número: "))
except ValueError:
    print("Entrada inválida.")
```
**Por que?** Fail-fast, UX amigável, evita crashes silenciosos.

### 4. Funções Pequenas e Coesas (Single Responsibility)
Cada operação matemática é uma função separada.
**Por que?** Testabilidade, reuso, legibilidade, manutenibilidade.

### 5. `if __name__ == "__main__":`
Permite importar módulos sem executar o menu.
**Por que?** Boa prática Python, permite testes automatizados.

### 6. Algoritmos Extras Escolhidos
- **Fatorial**: Clássico de recursão vs iteração, ensina complexidade
- **Palíndromo**: Manipulação de strings, slicing `[::-1]`, parâmetros opcionais

### 7. GitHub Copilot Como Pair Programmer
- Não substituiu conhecimento, **acelerou implementação**
- Usei para: boilerplate, edge cases, docstrings, testes, refatoração
- Sempre validei lógica e performance

---

## 📁 Estrutura do Projeto

```
resolvendo-codigos-py-copilot/
├── algorithms/
│   ├── 01_eh_primo.py          # Algoritmo 1 - Curso
│   ├── 02_calculadora.py       # Algoritmo 2 - Curso
│   ├── 03_concat_repet.py      # Algoritmo 3 - Curso
│   ├── 04_fatorial.py          # Algoritmo 4 - Próprio
│   └── 05_palindromo.py        # Algoritmo 5 - Próprio
├── main.py                     # Menu principal unificado
├── README.md                   # Esta documentação
└── .gitignore                  # Ignora __pycache__, .venv, etc.
```

---

## ▶️ Como Executar

### Pré-requisitos
- Python 3.10+

### Opção 1: Menu Interativo (Recomendado)
```bash
python main.py
```

### Opção 2: Algoritmo Específico
```bash
python algorithms/01_eh_primo.py
python algorithms/02_calculadora.py
python algorithms/03_concat_repet.py
python algorithms/04_fatorial.py
python algorithms/05_palindromo.py
```

### Opção 3: GitHub Codespaces
1. Clique em **Code** → **Codespaces** → **Create codespace on main**
2. Aguarde o container subir
3. Execute `python main.py` no terminal

---

## 👨‍💻 Autor

**Enzo Vieira**
- GitHub: [@Enzo-Vieira-DIO](https://github.com/Enzo-Vieira-DIO)
- LinkedIn: [Enzo Vieira](https://linkedin.com/in/enzovieira)
- DIO: [Perfil na DIO](https://dio.me/users/enzovieira)

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja [LICENSE](LICENSE) para detalhes.

---

> ⭐ **Se este projeto te ajudou, deixe uma estrela no repositório!**
>
> Desenvolvido com 💜 e GitHub Copilot durante a Formação GitHub Certification da DIO.