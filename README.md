# Calculadora Flet v2.0

Uma calculadora moderna e segura desenvolvida com [Flet](https://flet.dev/), featuring interface responsiva, histórico de cálculos, temas personalizáveis e parser seguro de expressões matemáticas.

## ✨ Funcionalidades

### Operações Matemáticas
- ➕ Operações básicas: soma, subtração, multiplicação e divisão
- 📊 Cálculo de porcentagem inteligente
- √ Cálculo de raiz quadrada
- 🔢 Suporte a parênteses para expressões complexas

### Interface Moderna
- 🌓 Tema claro/escuro alternável
- 📜 Histórico de cálculos (últimos 50 itens)
- ⌨️ Suporte completo ao teclado físico
- 🎨 Design responsivo e moderno
- 💬 Tooltips em todos os botões
- 📱 Layout adaptável

### Segurança e Robustez
- 🔒 Parser seguro de expressões (sem `eval()` direto)
- ⚠️ Tratamento robusto de erros
- 🚫 Prevenção de divisão por zero
- 🔍 Validação de expressões matemáticas
- 📏 Limite de tamanho de expressão

## 📋 Requisitos

- Python 3.8 ou superior
- Flet

## 🚀 Instalação

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/calculadora_flet.git
   cd calculadora_flet
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Uso

Execute o aplicativo com o comando:

```bash
python main.py
```

### Atalhos de Teclado

| Tecla | Ação |
|-------|------|
| `0-9` | Inserir números |
| `+ - * /` | Operadores |
| `.` | Ponto decimal |
| `(` `)` | Parênteses |
| `Enter` | Calcular resultado |
| `Backspace` | Apagar último caractere |
| `Escape` | Limpar tudo |
| `%` | Calcular porcentagem |

## 🏗️ Arquitetura do Projeto

O código foi refatorado seguindo boas práticas de desenvolvimento:

### Classes Principais

- **`ExpressionParser`**: Parser seguro para expressões matemáticas
  - Validação de caracteres permitidos
  - Verificação de divisão por zero
  - Balanceamento de parênteses
  - Escopo restrito para avaliação

- **`Calculator`**: Lógica de negócios da calculadora
  - Gerenciamento de estado
  - Histórico de cálculos
  - Formatação de resultados
  - Operações matemáticas

- **`CalculationHistory`**: Dataclass para histórico
  - Expressão original
  - Resultado formatado
  - Timestamp automático

### Melhorias de Segurança

1. **Substituição do `eval()` direto**: 
   - Validação rigorosa antes da avaliação
   - Escopo restrito (`{"__builtins__": {}}`)
   - Verificação de tipos de retorno

2. **Tratamento de Erros**:
   - Mensagens de erro descritivas
   - Captura específica de exceções
   - Prevenção de crashes

3. **Validações**:
   - Limite de tamanho de expressão (1000 caracteres)
   - Caracteres permitidos whitelist
   - Detecção de divisão por zero
   - Verificação de NaN/Infinito

## 🧪 Testes Sugeridos

Para testar a calculadora:

```python
# Testes unitários podem ser adicionados em tests/test_calculator.py
pytest tests/
```

## 📁 Estrutura do Projeto

```
calculadora_flet/
├── main.py              # Código principal da aplicação
├── requirements.txt     # Dependências do projeto
├── README.md           # Documentação
├── index.html          # Página web informativa
├── LICENSE             # Licença MIT
└── tests/              # Diretório para testes (sugerido)
    └── test_calculator.py
```

## 🤝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Abrir issues para bugs ou sugestões
2. Enviar pull requests com melhorias
3. Adicionar testes unitários
4. Melhorar a documentação

### Como Contribuir

```bash
# Fork o projeto
git fork https://github.com/wssjlle/calculadora_flet

# Clone seu fork
git clone https://github.com/seu-usuario/calculadora_flet.git

# Crie uma branch para sua feature
git checkout -b feature/minha-feature

# Commit suas mudanças
git commit -m 'Adiciona nova feature'

# Push para seu fork
git push origin feature/minha-feature

# Abra um Pull Request
```

## 📝 Changelog

### v2.0 (2025)
- ✅ Substituído `eval()` perigoso por parser seguro
- ✅ Adicionado histórico de cálculos
- ✅ Implementado tema claro/escuro
- ✅ Adicionado suporte ao teclado físico
- ✅ Refatorado para arquitetura orientada a objetos
- ✅ Melhorado tratamento de erros
- ✅ Adicionado docstrings em todas as funções
- ✅ Implementado formatação inteligente de resultados
- ✅ Adicionado tooltips nos botões
- ✅ Melhorado design da interface

### v1.0 (Versão Original)
- Calculadora básica com operações fundamentais
- Interface simples com Flet

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Autor

**Wanderlei** - Desenvolvedor Python

## 🙏 Agradecimentos

- [Flet](https://flet.dev/) pela excelente biblioteca de UI
- Comunidade Python pelo apoio contínuo

---

<div align="center">
  <strong>Calculadora Flet</strong> • Feito com ❤️ e Python
</div>