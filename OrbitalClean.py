import math
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# Lista global para guardar o histórico de simulações desta sessão
historico_simulacoes = []

#  INTERFACE E ESTILIZAÇÃO
def pausar():
    input("\n  Pressione ENTER para continuar...")


def desenhar_linha(char="─", largura=60):
    print(f"  {char * largura}")


def exibir_titulo(texto):
    print()
    print(f"  {texto}")
    print()


def alertar(msg):
    print(f"\n  Atenção: {msg}")


def notificar_sucesso(msg):
    print(f"\n  Pronto! {msg}")


#  LEITURA E VALIDAÇÃO DE ENTRADAS
def solicitar_float(prompt, minimo=None, maximo=None, padrao=None) -> float:
    sugestao = f" [padrão: {padrao}]" if padrao is not None else ""
    while True:
        entrada = input(f"  {prompt}{sugestao}: ").strip()

        if not entrada and padrao is not None:
            return padrao

        try:
            valor = float(entrada)
            if minimo is not None and valor < minimo:
                alertar(f"O valor mínimo aceito aqui é {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                alertar(f"O valor máximo aceito aqui é {maximo}.")
                continue
            return valor
        except ValueError:
            alertar("Isso não parece um número válido. Use ponto para decimais, por exemplo: 0.05")



#  FUNCIONALIDADES DO SISTEMA

# OPÇÃO 1: Sobre o projeto
def mostrar_sobre():
    exibir_titulo("Sobre o OrbitClean Edge")
    print("  O OrbitClean Edge monitora e projeta detritos espaciais na órbita terrestre.")
    print("  Seu objetivo é prever a Síndrome de Kessler e evitar colisões em cadeia.")
    print("  O sistema automatiza cálculos exponenciais e gera relatórios analíticos.")
    print("  Desenvolvido como solução tecnológica e sustentável para a FIAP 2025.")
    pausar()


# OPÇÃO 2: Simulador Matemático Exponencial
def simular_cenario_kessler():
    exibir_titulo("Projeção do Efeito Kessler")
    print("  Aqui você simula como detritos se multiplicam ao longo do tempo.")
    print("  A fórmula usada é a equação exponencial clássica: N(t) = N0 × e^(k × t)")
    desenhar_linha()

    n0 = solicitar_float("\n  Quantos detritos existem hoje nessa camada? (N0)", minimo=1)
    t = solicitar_float("  Por quantos anos você quer projetar? (t)", minimo=1)

    print("\n  A constante k representa a velocidade das colisões:")
    print("  Lento (0.03) | Acelerado (0.07) | Crítico (0.15)")
    k = solicitar_float("  Qual coeficiente de propagação você quer usar? (k)", minimo=0.001, maximo=1.0, padrao=0.05)

    # Cálculo
    resultado_final = n0 * math.exp(k * t)
    novos_fragmentos = resultado_final - n0
    fator_multiplicador = resultado_final / n0

    print()
    desenhar_linha("═")
    print("  RESULTADO DA SIMULAÇÃO")
    desenhar_linha("═")
    print(f"  Detritos iniciais (N0)       : {n0:>12,.0f} unidades")
    print(f"  Taxa de propagação (k)       : {k:>12.4f} ao ano")
    print(f"  Período analisado (t)        : {t:>12.0f} anos")
    desenhar_linha()
    print(f"  Detritos estimados ao final  : {resultado_final:>12,.0f} unidades")
    print(f"  Novos fragmentos gerados     : {novos_fragmentos:>12,.0f} unidades")
    print(f"  Crescimento total            : {fator_multiplicador:>12.1f}× o volume inicial")
    desenhar_linha("═")
    print()

    # Salva no histórico
    historico_simulacoes.append({
        "ano": t,
        "inicial": n0,
        "final": resultado_final,
        "fator": fator_multiplicador
    })

    # Feedback com base no resultado
    if fator_multiplicador < 2:
        print("  Crescimento sob controle. Cenário ainda seguro para operações.")
    elif fator_multiplicador < 10:
        print("  Atenção moderada: a densidade começa a exigir cuidado no planejamento de missões.")
    elif fator_multiplicador < 100:
        print("  Risco severo. A saturação orbital está em andamento — perda de satélites provável.")
    else:
        print("  Situação crítica: colapso orbital ativo. Síndrome de Kessler em estágio avançado.")

    pausar()


# OPÇÃO 3: Gráfico de Tendência
def plotar_tendencias():
    exibir_titulo("Relatório Gráfico de Densidade Orbital")

    n0 = solicitar_float("Qual a população inicial de detritos? (N0)", minimo=1)
    t_max = solicitar_float("Até quantos anos você quer ver no gráfico?", minimo=5, maximo=500, padrao=50)
    k = solicitar_float("Taxa de propagação (k)", minimo=0.001, maximo=1.0, padrao=0.05)

    # Dados
    eixo_t = np.linspace(0, t_max, 500)
    eixo_n = n0 * np.exp(k * eixo_t)
    limiar_alerta = n0 * math.exp(k * t_max) * 0.5

    # Gráfico com tema escuro
    fig, ax = plt.subplots(figsize=(11, 6))
    fig.patch.set_facecolor("#0d1117")
    ax.set_facecolor("#161b22")

    ax.plot(eixo_t, eixo_n, color="#58a6ff", linewidth=2.5, label="N(t) — Projeção Real")
    ax.axhline(limiar_alerta, color="#f0a500", linewidth=1.2, linestyle="--", label="Limiar de Alerta Orbital")
    ax.fill_between(
        eixo_t, eixo_n, limiar_alerta,
        where=(eixo_n >= limiar_alerta),
        color="#f85149", alpha=0.12,
        label="Janela de Alto Risco"
    )

    ax.annotate(
        f"  Ano {t_max:.0f}\n  {eixo_n[-1]:,.0f} objetos",
        xy=(eixo_t[-1], eixo_n[-1]),
        color="#c9d1d9", fontsize=9, va="center"
    )

    # Domínio e Contradomínio
    n_min = eixo_n[0]   # N(0) = N0
    n_max = eixo_n[-1]  # N(t_max)

    # Margem extra para as anotações externas não ficarem cortadas
    plt.subplots_adjust(bottom=0.18, right=0.82)

    ylim_low, ylim_high = ax.get_ylim()
    y_range = ylim_high - ylim_low

    # Seta dupla horizontal indicando o Domínio no eixo X (parte inferior)
    y_dom = ylim_low - y_range * 0.12
    ax.annotate(
        "",
        xy=(t_max, y_dom), xytext=(0, y_dom),
        xycoords="data", textcoords="data",
        annotation_clip=False,
        arrowprops=dict(
            arrowstyle="<->",
            color="#a371f7",
            lw=1.5,
            connectionstyle="arc3,rad=0"
        )
    )
    ax.text(
        t_max / 2, y_dom - y_range * 0.04,
        f"Dom(N) = [0, {t_max:.0f}] anos",
        color="#a371f7", fontsize=8.5, ha="center", va="top",
        clip_on=False
    )

    # Marcações verticais pontilhadas nos extremos do domínio (t=0 e t=t_max)
    ax.axvline(0,     color="#a371f7", linewidth=0.8, linestyle=":", alpha=0.6)
    ax.axvline(t_max, color="#a371f7", linewidth=0.8, linestyle=":", alpha=0.6)

    # Seta dupla vertical indicando o Contradomínio no eixo Y (lado direito)
    x_cod = t_max * 1.08
    ax.annotate(
        "",
        xy=(x_cod, n_max), xytext=(x_cod, n_min),
        xycoords="data", textcoords="data",
        arrowprops=dict(
            arrowstyle="<->",
            color="#39d353",
            lw=1.5,
            connectionstyle="arc3,rad=0"
        ),
        annotation_clip=False
    )
    ax.text(
        x_cod + t_max * 0.015, (n_min + n_max) / 2,
        f"Im(N) =\n[{n_min:,.0f},\n{n_max:,.0f}]",
        color="#39d353", fontsize=7.5, ha="left", va="center",
        clip_on=False
    )

    # Marcações horizontais pontilhadas nos extremos do contradomínio
    ax.axhline(n_min, color="#39d353", linewidth=0.8, linestyle=":", alpha=0.6)
    ax.axhline(n_max, color="#39d353", linewidth=0.8, linestyle=":", alpha=0.6)

    # Caixa de texto com resumo matemático formal
    resumo = (
        f"$N(t) = N_0 \\cdot e^{{kt}}$\n"
        f"Dom$(N)$ $=$ $[0,\\ {t_max:.0f}]$\n"
        f"Im$(N)$  $=$ $[{n_min:,.0f},\\ {n_max:,.0f}]$"
    )
    ax.text(
        0.98, 0.30, resumo,
        transform=ax.transAxes,
        color="#c9d1d9", fontsize=8.5,
        ha="right", va="top",
        bbox=dict(boxstyle="round,pad=0.5", facecolor="#1c2128", edgecolor="#a371f7", alpha=0.85)
    )
    

    ax.set_title(
        f"OrbitClean Edge — Curva de Kessler ao longo de {t_max:.0f} anos\n"
        f"N0 = {n0:,.0f}  |  k = {k}",
        color="#c9d1d9", fontsize=12, pad=15
    )
    ax.set_xlabel("Anos", color="#8b949e", fontsize=10)
    ax.set_ylabel("Detritos em órbita", color="#8b949e", fontsize=10)
    ax.tick_params(colors="#8b949e")

    for borda in ax.spines.values():
        borda.set_edgecolor("#30363d")

    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
    ax.grid(True, color="#30363d", linewidth=0.5, linestyle=":")
    ax.legend(facecolor="#1c2128", edgecolor="#30363d", labelcolor="#c9d1d9", loc="upper left")

    plt.tight_layout()
    plt.show()

    notificar_sucesso("Gráfico exibido com sucesso.")
    pausar()


# OPÇÃO 4: Histórico de Simulações
def exibir_historico():
    exibir_titulo("Histórico de Simulações desta Sessão")
    if not historico_simulacoes:
        alertar("Nenhuma simulação foi feita ainda. Execute a opção 2 primeiro.")
    else:
        print(f"  {'Nº':<4} | {'Anos':<15} | {'Inicial':<15} | {'Final':<15} | {'Fator':<8}")
        desenhar_linha("-")
        for i, sim in enumerate(historico_simulacoes, 1):
            print(
                f"  [{i}]  | {sim['ano']:<15.0f} | {sim['inicial']:<15,.0f} | "
                f"{sim['final']:<15,.0f} | {sim['fator']:.1f}x"
            )
        desenhar_linha()
        print(f"  Total de simulações registradas: {len(historico_simulacoes)}")
    pausar()


#  MENU PRINCIPAL E LOOP DE EXECUÇÃO
BANNER = "OrbitClean Edge"


def exibir_menu_principal():
    print(f"  {BANNER}")
    print("  Estação de monitoramento e análise de risco de destruição orbital.\n")
    desenhar_linha()
    print("    [1]  Sobre")
    print("    [2]  Simulador Matemático (Crescimento de Kessler)")
    print("    [3]  Relatório Gráfico de Tendência")
    print("    [4]  Histórico de Simulações")
    print("    [5]  Sair")
    desenhar_linha()


def executar_sistema():
    print()
    print("  Bem-vindo ao OrbitClean Edge.")

    while True:
        print()
        exibir_menu_principal()
        opcao = input("  O que você quer fazer? ").strip()

        match opcao:
            case "1":
                mostrar_sobre()
            case "2":
                simular_cenario_kessler()
            case "3":
                plotar_tendencias()
            case "4":
                exibir_historico()
            case "5":
                print()
                desenhar_linha("═")
                print("  Encerrando sistema. Até a próxima!")
                desenhar_linha("═")
                print()
                break
            case _:
                alertar("Opção não reconhecida. Digite um número de 1 a 5.")


executar_sistema()