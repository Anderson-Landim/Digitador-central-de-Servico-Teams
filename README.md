
# 📘 **README – Lançador LENKE (Automação por Imagens)**

## 🚀 Sobre o Projeto

O **Lançador LENKE** é uma ferramenta desktop em Python criada para **automatizar lançamentos repetitivos** em sistemas internos utilizando:

* Reconhecimento de imagem com **OpenCV**
* Automação de mouse/teclado com **PyAutoGUI**
* Interface profissional usando **ttkbootstrap**
* Sistema de log inteligente com buffer automático

Ele permite que o usuário cole dados de uma planilha (Excel) e o bot execute, de forma automatizada, cliques e preenchimentos de campos seguindo um fluxo baseado em imagens na tela.

---

## 🧩 Funcionalidades

### 🖼️ **Automação por Reconhecimento de Imagens**

Para cada linha da tabela, o sistema:

1. Localiza a **primeira imagem (FIRST_IMG)** na tela e clica.
2. Localiza a **segunda imagem (SECOND_IMG)** e clica.
3. Preenche:
   * Código
   * Quantidade
   * Local
4. Pressiona `TAB` e `ENTER` conforme o fluxo.
5. Repete até finalizar todos os itens.

---

### 📥 **Entrada de Dados (via Excel/Planilha)**

O usuário cola conteúdo diretamente do Excel contendo:

<pre class="overflow-visible!" data-start="1326" data-end="1363"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>Código    Quantidade    </span><span>Local</span><span>
</span></span></code></div></div></pre>

(Separado por TAB ou colado diretamente)

O programa organiza automaticamente na tabela interna.

---

### 📝 **Edição e Controle**

* Editar linha selecionada
* Apagar linha
* Ajuste automático de colunas
* Log de execução
* Tema visual configurável

---

### 📌 **Fixar Janela Sempre no Topo**

Com um clique você ativa o modo:

<pre class="overflow-visible!" data-start="1704" data-end="1730"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>Sempre</span><span></span><span>no</span><span> topo: ON
</span></span></code></div></div></pre>

Perfeito para quem usa dual-screen ou precisa acompanhar visualmente o log enquanto o robô executa.

---

### 🧾 **Log Inteligente com Buffer**

O log:

* Armazena tudo mesmo com a janela fechada
* Mantém histórico completo
* Exibe tudo ao abrir a janela
* Nunca perde registros

---

## 📂 Estrutura de Pastas

<pre class="overflow-visible!" data-start="2051" data-end="2337"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>📁 Projeto
│── main.PY            </span><span># Código principal</span><span>
│── config.json        </span><span># Arquivo de configurações</span><span>
│── README.md          </span><span># Este arquivo</span><span>
│
└── img/               </span><span># Imagens usadas no reconhecimento</span><span>
      ├── botao_mais.png
      ├── codigo.png
      └── (suas demais imagens)
</span></span></code></div></div></pre>

---

## 🔧 Configurações (config.json)

<pre class="overflow-visible!" data-start="2379" data-end="2546"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-json"><span><span>{</span><span>
  </span><span>"precisao"</span><span>:</span><span></span><span>0.7</span><span>,</span><span>
  </span><span>"small_delay"</span><span>:</span><span></span><span>0.15</span><span>,</span><span>
  </span><span>"row_delay"</span><span>:</span><span></span><span>0.4</span><span>,</span><span>
  </span><span>"sleep_padrao"</span><span>:</span><span></span><span>1.0</span><span>,</span><span>
  </span><span>"tema"</span><span>:</span><span></span><span>"darkly"</span><span>,</span><span>
  </span><span>"retry_attempts"</span><span>:</span><span></span><span>6</span><span>,</span><span>
  </span><span>"retry_interval"</span><span>:</span><span></span><span>0.6</span><span>
</span><span>}</span><span>
</span></span></code></div></div></pre>

### Significado:

| Campo              | Descrição                                       |
| ------------------ | ------------------------------------------------- |
| `precisao`       | Percentual mínimo de acerto do template matching |
| `small_delay`    | Pequenas esperas entre cliques                    |
| `row_delay`      | Delay entre itens                                 |
| `sleep_padrao`   | Delay antes de buscar imagens                     |
| `retry_attempts` | Número de tentativas ao procurar cada imagem     |
| `retry_interval` | Espera entre tentativas                           |
| `tema`           | Tema visual (via ttkbootstrap)                    |

---

## 🛠️ Requisitos

### Python 3.8 ou superior

### Instale as dependências:

<pre class="overflow-visible!" data-start="3056" data-end="3158"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>pip install pyautogui
pip install opencv-python
pip install numpy
pip install ttkbootstrap
</span></span></code></div></div></pre>

---

## ▶️ Como Usar

1. Execute o programa:

<pre class="overflow-visible!" data-start="3206" data-end="3232"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>python main.PY
</span></span></code></div></div></pre>

2. Cole os dados do Excel no campo superior.
3. Clique em  **Organizar Dados** .
4. Clique em  **Lançar** .
5. Posicione o mouse quando solicitado.
6. Aguarde a automação concluir.

O log acompanhará todo o processo.

---

## 📌 Observações Importantes

* Configure as imagens corretamente dentro da pasta `/img/`
* As imagens devem ser **printadas exatamente como aparecem na tela**
* O sistema usa a tela principal para capturar e identificar os elementos
* Evite tocar no mouse durante a execução

---

## 📞 Suporte

**Anderson Landim**

📱 (35) 99728-0595

📧 [anderson.carvalho@ultracheese.com.br]()

---

## 💼 Licença

Uso interno corporativo.
