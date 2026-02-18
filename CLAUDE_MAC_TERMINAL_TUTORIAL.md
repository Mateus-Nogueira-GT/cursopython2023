# Como Conectar Claude no Terminal do Mac - Tutorial Completo

## 🎯 O que é Claude Code?

Claude Code é a ferramenta oficial da Anthropic que permite você interagir com Claude diretamente no seu terminal. É uma CLI (Command Line Interface) poderosa para desenvolvimento, debugging, refatoração de código e muito mais.

---

## ✅ Pré-requisitos

Antes de começar, você vai precisar de:

1. **Python 3.9+** instalado no seu Mac
2. **Node.js** (opcional, mas recomendado)
3. **Uma chave de API da Anthropic** (você pode obter gratuitamente)
4. **Acesso à internet** para se conectar aos servidores da Anthropic

### Verificar se você tem Python instalado:

```bash
python3 --version
```

Se não tiver, instale via Homebrew:

```bash
brew install python3
```

---

## 📦 Passo 1: Instalar Claude Code

### Via Homebrew (Recomendado para Mac):

```bash
brew install anthropics/claude-code/claude
```

### Via npm (Alternativa):

```bash
npm install -g @anthropic-ai/claude-code
```

### Via pip:

```bash
pip install anthropic-claude-code
```

Após a instalação, verifique se tudo funcionou:

```bash
claude --version
```

Você deve ver algo como:
```
Claude Code version 1.x.x
```

---

## 🔑 Passo 2: Configurar sua Chave de API

### 2.1 Obter uma Chave de API

1. Acesse [console.anthropic.com](https://console.anthropic.com)
2. Faça login com sua conta do Anthropic (crie uma se necessário)
3. Vá para a seção "API Keys"
4. Clique em "Create Key"
5. Copie a chave gerada

⚠️ **Importante**: Nunca compartilhe sua chave de API. Guarde-a com segurança!

### 2.2 Configurar a Variável de Ambiente

Existem várias formas de configurar sua chave no Mac:

#### **Opção A: Variável de Ambiente Temporária (Sessão Atual)**

```bash
export ANTHROPIC_API_KEY="sua-chave-aqui"
```

Isto só funcionará para a sessão atual do terminal.

#### **Opção B: Adicionar ao Arquivo ~/.zshrc (Permanente)**

1. Abra o arquivo de configuração:

```bash
nano ~/.zshrc
```

2. Adicione a seguinte linha no final do arquivo:

```bash
export ANTHROPIC_API_KEY="sua-chave-aqui"
```

3. Salve o arquivo:
   - Pressione `Ctrl + O` para salvar
   - Pressione `Enter` para confirmar
   - Pressione `Ctrl + X` para sair

4. Recarregue a configuração:

```bash
source ~/.zshrc
```

#### **Opção C: Usando o Arquivo ~/.claude-code-config**

Claude pode ler sua chave de um arquivo de configuração:

```bash
mkdir -p ~/.claude-code
nano ~/.claude-code/config.json
```

Adicione:

```json
{
  "api_key": "sua-chave-aqui"
}
```

### 2.3 Verificar se a Configuração Funcionou

```bash
echo $ANTHROPIC_API_KEY
```

Se você vir sua chave (ou pelo menos o começo dela), tudo está correto!

---

## 🚀 Passo 3: Usar Claude Code no Terminal

### Comandos Básicos

#### **1. Iniciar uma Conversa com Claude**

```bash
claude
```

Isso abre uma sessão interativa onde você pode digitar mensagens e conversar com Claude.

#### **2. Enviar um Comando Direto**

```bash
claude "Explique o que é Python"
```

Claude responderá diretamente sem abrir uma sessão interativa.

#### **3. Usar Claude para Analisar Arquivos**

```bash
claude "Analise este arquivo e sugira melhorias" < meu_script.py
```

#### **4. Pipe de Comandos**

```bash
ls -la | claude "Resuma o conteúdo desta pasta"
```

#### **5. Debugar Código**

```bash
claude "Há um erro neste código. Corriga e explique o problema:" < meu_script.py
```

---

## 📝 Exemplos Práticos

### Exemplo 1: Criar um Script Python

```bash
claude "Crie um script Python que baixe dados de uma API e os salve em um arquivo CSV"
```

### Exemplo 2: Entender um Erro

```bash
claude "Por que estou recebendo este erro: ModuleNotFoundError: No module named 'requests'?"
```

### Exemplo 3: Refatorar Código

```bash
claude "Refatore este código para melhorar a legibilidade e performance:" < app.py
```

### Exemplo 4: Documentação

```bash
claude "Gere documentação em formato Markdown para esta função:" < funcoes.py
```

---

## 🎨 Modo Interativo Avançado

### Iniciar Sessão Interativa

```bash
claude --interactive
```

Neste modo, você pode:
- Manter conversas multi-linha com Claude
- Carregar arquivos dinamicamente
- Executar comandos locais
- Salvar a conversa

### Atalhos Úteis na Sessão Interativa

| Comando | Função |
|---------|--------|
| `/exit` ou `Ctrl+D` | Sair da sessão |
| `/clear` | Limpar histórico |
| `/load <arquivo>` | Carregar um arquivo |
| `/save <arquivo>` | Salvar a conversa |
| `/help` | Ver ajuda |

---

## 🔧 Configurações Avançadas

### Ver Todas as Opções Disponíveis

```bash
claude --help
```

### Configurar Modelo Específico

```bash
claude --model claude-3-opus "Sua pergunta aqui"
```

### Definir Temperatura (Criatividade)

```bash
claude --temperature 0.7 "Uma pergunta criativa"
```

- `0.0` = Respostas determinísticas e factuais
- `1.0` = Respostas criativas e variadas

### Usar Diferentes Versões de Modelos

```bash
# Claude 3 Opus (mais poderoso)
claude --model claude-3-opus "Pergunta complexa"

# Claude 3 Sonnet (balanceado)
claude --model claude-3-sonnet "Pergunta normal"

# Claude 3 Haiku (rápido e leve)
claude --model claude-3-haiku "Pergunta simples"
```

---

## 📁 Integrando com Projetos

### Usar Claude em Scripts Bash

```bash
#!/bin/bash

# script.sh
ARQUIVO=$1
PERGUNTA=$2

claude "Analise este arquivo: $PERGUNTA" < "$ARQUIVO"
```

Executar:

```bash
bash script.sh meu_arquivo.py "Encontre bugs"
```

### Integrar com Git

```bash
# Gerar mensagem de commit automaticamente
git diff | claude "Gere uma mensagem de commit em português para essas mudanças"
```

### Analisar Logs de Erro

```bash
# Seu app produz um log
node app.js 2>&1 | claude "Analise este log de erro e sugira soluções"
```

---

## 🔒 Boas Práticas de Segurança

### 1. **Nunca commit sua chave de API**

Adicione ao `.gitignore`:

```bash
.env
.env.local
.claude-code/
```

### 2. **Use Arquivos .env**

Crie um arquivo `.env`:

```
ANTHROPIC_API_KEY=sua-chave-aqui
```

Carregue em seu shell:

```bash
source .env
```

### 3. **Rotações Periódicas de Chaves**

Troque sua chave regularmente no console da Anthropic.

### 4. **Limitar Permissões**

```bash
chmod 600 ~/.claude-code/config.json
```

---

## 🐛 Troubleshooting (Resolvendo Problemas)

### Problema 1: "Comando claude não encontrado"

**Solução:**
```bash
# Reinstale via Homebrew
brew reinstall anthropics/claude-code/claude

# Ou, reinstale via npm
npm uninstall -g @anthropic-ai/claude-code
npm install -g @anthropic-ai/claude-code
```

### Problema 2: "API Key não reconhecida"

**Solução:**
```bash
# Verifique se a chave está definida
echo $ANTHROPIC_API_KEY

# Se vazio, defina novamente
export ANTHROPIC_API_KEY="sua-chave-aqui"

# Teste a conexão
claude "Olá, tudo bem?"
```

### Problema 3: "Timeout ou Erro de Conexão"

**Solução:**
- Verifique sua conexão de internet
- Tente novamente em alguns segundos
- Verifique se o status da Anthropic API está ok em [status.anthropic.com](https://status.anthropic.com)

### Problema 4: "Rate Limit Exceeded"

Se você receber um erro de limite de taxa:

```bash
# Espere alguns minutos e tente novamente
# Distribua suas requisições ao longo do tempo
```

---

## 📚 Recursos Adicionais

- **Documentação Oficial**: https://docs.anthropic.com
- **GitHub**: https://github.com/anthropics/claude-code
- **Comunidade**: https://discord.gg/anthropic

---

## 💡 Dicas Úteis

1. **Use aliases para comandos frequentes:**

```bash
# Adicione ao seu ~/.zshrc
alias claude-help='claude "Ajude-me com..."'
alias claude-debug='claude "Encontre o erro neste código:"'
```

2. **Crie um workflow de desenvolvimento:**

```bash
#!/bin/bash
# dev-workflow.sh

echo "1. Analisando código..."
claude "Encontre problemas de segurança" < app.py

echo "2. Gerando documentação..."
claude "Crie documentação para este código" < app.py

echo "3. Sugerindo melhorias..."
claude "Como posso melhorar este código?" < app.py
```

3. **Integre com seu editor de texto favorito:**

Muitos editores (VS Code, Sublime, Vim) têm plugins que usam Claude Code.

4. **Use para Aprendizado:**

```bash
# Entender conceitos
claude "Explique Programação Orientada a Objetos em Python de forma simples"

# Aprender boas práticas
claude "Mostre as melhores práticas para tratamento de exceções em Python"
```

---

## ✨ Conclusão

Você agora tem Claude integrado ao seu terminal Mac! Pode usar para:

✅ Debugging de código
✅ Geração de código
✅ Refatoração
✅ Documentação
✅ Aprendizado
✅ Automação
✅ Análise de dados
✅ E muito mais!

---

**Dúvidas?** Execute `claude --help` ou visite a documentação oficial!

Happy coding! 🚀
