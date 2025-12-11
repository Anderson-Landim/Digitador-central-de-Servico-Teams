# main.PY - versão adaptada para 3 colunas e sequência por imagens
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText
import ttkbootstrap as tb

# imports para automação
import pyautogui
import time
import os
import datetime
import cv2
import numpy as np
import json

# ---------------- Configuração ---------------- #
CONFIG_FILE = "config.json"

# imagens padrão (coloque seus templates aqui)
FIRST_IMG = "img/botao_mais.png"
SECOND_IMG = "img/codigo.png"

def carregar_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as f:
                cfg = json.load(f)
                defaults = {
                    "precisao": 0.7,
                    "small_delay": 0.15,
                    "row_delay": 0.4,
                    "sleep_padrao": 1.0,
                    "tema": "darkly",
                    "retry_attempts": 6,       # tentativas ao procurar uma imagem
                    "retry_interval": 0.6      # intervalo entre tentativas
                }
                for k, v in defaults.items():
                    if k not in cfg:
                        cfg[k] = v
                return cfg
        except Exception as e:
            print("Erro ao carregar config.json:", e)
    return {
        "precisao": 0.7,
        "small_delay": 0.15,
        "row_delay": 0.4,
        "sleep_padrao": 1.0,
        "tema": "darkly",
        "retry_attempts": 6,
        "retry_interval": 0.6
    }

def salvar_config(cfg):
    try:
        with open(CONFIG_FILE, "w") as f:
            json.dump(cfg, f, indent=4)
    except Exception as e:
        print("Erro ao salvar config.json:", e)

config = carregar_config()

# ---------------- Funções de LOG (VERSÃO DEFINITIVA) ---------------- #
log_window = None
log_text_widget = None
log_buffer = []      # Armazena tudo, sempre

def abrir_log():
    global log_window, log_text_widget, log_buffer

    if log_window and tk.Toplevel.winfo_exists(log_window):
        log_window.lift()
        return

    log_window = tb.Toplevel(app)
    log_window.title("Log de Execução - LENKE")
    log_window.geometry("450x360")

    ttk.Label(log_window, text="Log de Execução:").pack(anchor="w", padx=8, pady=(8,0))

    log_text_widget = ScrolledText(log_window, height=20, wrap="none")
    log_text_widget.pack(fill="both", expand=True, padx=8, pady=8)

    log_text_widget.configure(state="normal")

    # <<< CARREGA TODO HISTÓRICO >>>
    for linha in log_buffer:
        log_text_widget.insert("end", linha)

    log_text_widget.configure(state="disabled")

def log(msg):
    global log_text_widget, log_buffer

    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linha = f"[{ts}] {msg}\n"
    print(linha, end="")

    # >>> SEMPRE salva no buffer, mesmo sem janela aberta <<
    log_buffer.append(linha)

    # Se janela estiver aberta, escrever nela também
    if log_text_widget:
        try:
            log_text_widget.configure(state="normal")
            log_text_widget.insert("end", linha)
            log_text_widget.see("end")
            log_text_widget.configure(state="disabled")
        except:
            pass



# ---------------- Funções utilitárias ---------------- #
def localizar_imagem(caminho, precisao=None, modo_cinza=True):
    """Procura a imagem na tela usando template matching. Retorna (x,y) do centro ou None."""
    time.sleep(config.get("sleep_padrao", 0.5))
    precisao = precisao if precisao is not None else config.get("precisao", 0.7)
    template = cv2.imread(caminho, cv2.IMREAD_GRAYSCALE)
    if template is None:
        log(f"❌ ERRO: Arquivo não encontrado -> {caminho}")
        return None
    screenshot = pyautogui.screenshot()
    tela = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2GRAY)
    resultado = cv2.matchTemplate(tela, template, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, max_loc = cv2.minMaxLoc(resultado)
    if max_val >= precisao:
        h, w = template.shape[:2]
        centro_x = max_loc[0] + w//2
        centro_y = max_loc[1] + h//2
        log(f"✅ '{os.path.basename(caminho)}' encontrada com {max_val*100:.1f}% em ({centro_x},{centro_y})")
        return centro_x, centro_y
    else:
        log(f"⚠️ '{os.path.basename(caminho)}' não encontrada ({max_val*100:.1f}%)")
        return None

# ---------------- Funções de interface e edição ---------------- #
def processar_dados():
    """Processa o texto colado e preenche a tabela (espera ao menos 3 colunas: codigo, quantidade, local)"""
    texto = entrada_dados.get("1.0", tk.END).strip()
    linhas = [l for l in texto.split("\n") if l.strip()]
    # limpa tabela
    for item in tabela.get_children():
        tabela.delete(item)
    for linha in linhas:
        colunas = linha.split("\t")
        if len(colunas) >= 3:
            # pega apenas as 3 primeiras colunas
            tabela.insert("", "end", values=(colunas[0].strip(), colunas[1].strip(), colunas[2].strip()))
        else:
            log(f"Linha ignorada (colunas < 3): {linha}")

def apagar_item():
    selecionado = tabela.selection()
    if not selecionado:
        messagebox.showwarning("Atenção", "Selecione um item para apagar.")
        return
    for item in selecionado:
        tabela.delete(item)

def editar_item():
    selecionado = tabela.selection()
    if not selecionado:
        messagebox.showwarning("Atenção", "Selecione um item para editar.")
        return
    item = selecionado[0]
    valores = tabela.item(item, "values")
    edit_win = tb.Toplevel(app)
    edit_win.title("Editar Registro")
    edit_win.geometry("420x200")
    labels = ["Código", "Quantidade", "Local"]
    entries = []
    for i, label in enumerate(labels):
        ttk.Label(edit_win, text=label).grid(row=i, column=0, padx=10, pady=8, sticky="e")
        entrada = ttk.Entry(edit_win, width=40)
        entrada.insert(0, valores[i])
        entrada.grid(row=i, column=1, padx=10, pady=8)
        entries.append(entrada)
    def salvar_edicao():
        novos_valores = [e.get() for e in entries]
        tabela.item(item, values=novos_valores)
        edit_win.destroy()
    tb.Button(edit_win, text="Salvar", command=salvar_edicao, bootstyle="success").grid(row=4, column=0, columnspan=2, pady=12)

def mudar_tema(tema):
    try:
        app.style.theme_use(tema)
    except Exception as e:
        log(f"Erro ao aplicar tema '{tema}': {e}")

# ---------------- Nova função de automação (por imagens) ---------------- #
def automatizar_por_imagens():
    log("Iniciando rotina de lançamento por imagens")
    rows = list(tabela.get_children())
    if not rows:
        messagebox.showwarning("Sem dados", "A tabela está vazia.")
        log("Abortado: tabela vazia")
        return

    # avisa o usuário para posicionar foco inicial
    messagebox.showinfo("Calibração", "Posicione o mouse sobre o campo inicial (onde o primeiro clique deve ocorrer) e clique OK (3s).")
    time.sleep(3)
    pos_janela = pyautogui.position()
    log(f"Posição de foco capturada: {pos_janela}")

    small_delay = config.get("small_delay", 0.2)
    row_delay = config.get("row_delay", 0.5)
    retry_attempts = config.get("retry_attempts", 6)
    retry_interval = config.get("retry_interval", 0.6)

    for idx, row in enumerate(rows, start=1):
        codigo, quantidade, local = tabela.item(row, "values")
        log(f"[{idx}] Processando linha: codigo={codigo}, quantidade={quantidade}, local={local}")

        # 1) tentar localizar primeira imagem e clicar
        found = None
        for attempt in range(1, retry_attempts + 1):
            found = localizar_imagem(FIRST_IMG)
            if found:
                pyautogui.moveTo(found[0], found[1], duration=0.25)
                pyautogui.click()
                log(f"[{idx}] Clique em FIRST_IMG (tentativa {attempt})")
                break
            else:
                log(f"[{idx}] FIRST_IMG não encontrada, tentativa {attempt}/{retry_attempts}")
                time.sleep(retry_interval)
        if not found:
            log(f"[{idx}] SKIP: FIRST_IMG não localizada após {retry_attempts} tentativas. Pulando linha.")
            continue

        time.sleep(small_delay)

        # 2) localizar segunda imagem e clicar
        found2 = None
        for attempt in range(1, retry_attempts + 1):
            found2 = localizar_imagem(SECOND_IMG)
            if found2:
                pyautogui.moveTo(found2[0], found2[1], duration=0.25)
                pyautogui.click()
                log(f"[{idx}] Clique em SECOND_IMG (tentativa {attempt})")
                break
            else:
                log(f"[{idx}] SECOND_IMG não encontrada, tentativa {attempt}/{retry_attempts}")
                time.sleep(retry_interval)
        if not found2:
            log(f"[{idx}] SKIP: SECOND_IMG não localizada após {retry_attempts} tentativas. Pulando linha.")
            continue

        time.sleep(small_delay)

        pyautogui.write(str(codigo)); time.sleep(0.08)
        pyautogui.press('tab'); time.sleep(0.08)
        pyautogui.write(str(quantidade)); time.sleep(0.08)
        pyautogui.press('tab'); time.sleep(0.08)
        pyautogui.write(str(local)); time.sleep(0.08)
        pyautogui.press('tab'); time.sleep(0.08)
        pyautogui.press('enter'); time.sleep(row_delay)

        log(f"[{idx}] Linha enviada: codigo={codigo} -> quantidade e local preenchidos.")
        time.sleep(1)
    messagebox.showinfo("Automação", "Processo finalizado. Verifique o log.")
    log("Rotina por imagens completa!")

# ---------------- Interface principal ---------------- #
app = tb.Window(themename=config.get("tema", "darkly"))
app.title("Lançador")
app.geometry("350x700")

menubar = tk.Menu(app)
tema_menu = tk.Menu(menubar, tearoff=0)
temas_disponiveis = app.style.theme_names()
for t in temas_disponiveis:
    tema_menu.add_command(label=t.capitalize(), command=lambda tema=t: mudar_tema(tema))
menubar.add_cascade(label="Mudar Tema", menu=tema_menu)

def abrir_config():
    win = tb.Toplevel(app)
    win.title("⚙️ Configurações")
    win.geometry("460x480")
    win.resizable(False, False)
    pad_y = 6

    ttk.Label(win, text="Precisão de Reconhecimento (0.50 – 1.00)").pack(pady=(12,2))
    precisao_var = tk.DoubleVar(value=config.get("precisao", 0.7))
    entrada_precisao = ttk.Entry(win, textvariable=precisao_var); entrada_precisao.pack(pady=pad_y)

    ttk.Label(win, text="Delay curto (small_delay, em segundos)").pack(pady=2)
    small_delay_var = tk.DoubleVar(value=config.get("small_delay", 0.15)); entrada_small = ttk.Entry(win, textvariable=small_delay_var); entrada_small.pack(pady=pad_y)

    ttk.Label(win, text="Delay entre linhas (row_delay, em segundos)").pack(pady=2)
    row_delay_var = tk.DoubleVar(value=config.get("row_delay", 0.4)); entrada_row = ttk.Entry(win, textvariable=row_delay_var); entrada_row.pack(pady=pad_y)

    ttk.Label(win, text="Tempo padrão (sleep_padrao, em segundos)").pack(pady=2)
    sleep_padrao_var = tk.DoubleVar(value=config.get("sleep_padrao", 1.0)); entrada_sleep = ttk.Entry(win, textvariable=sleep_padrao_var); entrada_sleep.pack(pady=pad_y)

    ttk.Label(win, text="Tentativas ao procurar imagem").pack(pady=2)
    retry_var = tk.IntVar(value=config.get("retry_attempts", 6)); entrada_retry = ttk.Entry(win, textvariable=retry_var); entrada_retry.pack(pady=pad_y)

    ttk.Label(win, text="Intervalo entre tentativas (s)").pack(pady=2)
    retry_int_var = tk.DoubleVar(value=config.get("retry_interval", 0.6)); entrada_retry_int = ttk.Entry(win, textvariable=retry_int_var); entrada_retry_int.pack(pady=pad_y)

    ttk.Label(win, text="Tema da Interface").pack(pady=2)
    tema_var = tk.StringVar(value=config.get("tema", "darkly"))
    combo_tema = ttk.Combobox(win, values=app.style.theme_names(), textvariable=tema_var, state="readonly"); combo_tema.pack(pady=pad_y)

    def salvar():
        p = precisao_var.get()
        if p < 0.5 or p > 1.0:
            messagebox.showwarning("Valor inválido", "Precisão deve estar entre 0.5 e 1.0"); return
        sd = small_delay_var.get(); rd = row_delay_var.get(); sp = sleep_padrao_var.get()
        if sd < 0 or rd < 0 or sp < 0:
            messagebox.showwarning("Valor inválido", "Delays não podem ser negativos"); return
        config.update({
            "precisao": p,
            "small_delay": sd,
            "row_delay": rd,
            "sleep_padrao": sp,
            "tema": tema_var.get(),
            "retry_attempts": retry_var.get(),
            "retry_interval": retry_int_var.get()
        })
        salvar_config(config)
        mudar_tema(config["tema"])
        messagebox.showinfo("Configurações", "Configurações salvas com sucesso!")
        win.destroy()

    tb.Button(win, text="Salvar", bootstyle="success", command=salvar).pack(pady=18)

menubar.add_command(label="Configurações", command=abrir_config)
app.config(menu=menubar)

# --- Frame de Entrada --- #
frame_top = ttk.LabelFrame(app, text="Cole aqui os dados do Excel (3 colunas: codigo, quantidade, local)")
frame_top.pack(fill="x", padx=10, pady=10)
entrada_dados = tk.Text(frame_top, height=6, wrap="none")
entrada_dados.pack(fill="x", padx=10, pady=10)

frame_btns_top = ttk.Frame(frame_top)
frame_btns_top.pack(pady=5)
tb.Button(frame_btns_top, text="Organizar Dados", command=processar_dados, bootstyle="success-outline").pack(side="left", padx=5)

# --- Tabela --- #
frame_tabela = ttk.Frame(app)
frame_tabela.pack(fill="both", expand=True, padx=10, pady=10)

scroll_y = ttk.Scrollbar(frame_tabela, orient="vertical")
scroll_x = ttk.Scrollbar(frame_tabela, orient="horizontal")

colunas = ("codigo", "quantidade", "local")
tabela = ttk.Treeview(
    frame_tabela,
    columns=colunas,
    show="headings",
    height=18,
    yscrollcommand=scroll_y.set,
    xscrollcommand=scroll_x.set
)
scroll_y.config(command=tabela.yview); scroll_y.pack(side="right", fill="y")
scroll_x.config(command=tabela.xview); scroll_x.pack(side="bottom", fill="x")

for col in colunas:
    tabela.heading(col, text=col.capitalize())
    tabela.column(col, width=150, minwidth=80, anchor="center", stretch=True)

tabela.pack(fill="both", expand=True)
tabela["displaycolumns"] = colunas

def ajustar_colunas(event):
    largura_total = event.width
    n = len(colunas)
    if n == 0:
        return
    largura_por_col = max(int(largura_total / n), 80)
    for col in colunas:
        tabela.column(col, width=largura_por_col)

frame_tabela.bind("<Configure>", ajustar_colunas)

# --- Botões de controle --- #
frame_botoes = ttk.Frame(app)
frame_botoes.pack(pady=5)
# --- Botão Sempre no Topo --- #
top_fixado = False  # estado atual

def toggle_topmost():
    global top_fixado
    top_fixado = not top_fixado
    app.attributes("-topmost", top_fixado)
    if top_fixado:
        botao_top.configure(text="Fixar: ON", bootstyle="success")
        log("Modo sempre no topo: ATIVADO")
    else:
        botao_top.configure(text="Fixar: OFF", bootstyle="secondary")
        log("Modo sempre no topo: DESATIVADO")

botao_top = tb.Button(
    frame_botoes,
    text="Fixar: OFF",
    command=toggle_topmost,
    bootstyle="secondary"
)
botao_top.pack(side="left", padx=5)

tb.Button(frame_botoes, text="Editar", command=editar_item, bootstyle="warning").pack(side="left", padx=5)
tb.Button(frame_botoes, text="Apagar", command=apagar_item, bootstyle="danger").pack(side="left", padx=5)
tb.Button(frame_botoes, text="Lançar", command=automatizar_por_imagens, bootstyle="info").pack(side="left", padx=5)
tb.Button(frame_botoes, text="Log", command=abrir_log, bootstyle="light").pack(side="left", padx=5)

# --- Rodapé de Suporte --- #
frame_rodape = ttk.Frame(app)
frame_rodape.pack(side="bottom", fill="x", pady=10)
texto_suporte = (
    "Suporte: Anderson Landim | Tel: (35)99728-0595 | "
)
ttk.Label(frame_rodape, text=texto_suporte, anchor="center").pack()

# ---------------- Run ---------------- #
if __name__ == "__main__":
    log("Aplicação iniciada com configurações: " + str(config))
    app.mainloop()
