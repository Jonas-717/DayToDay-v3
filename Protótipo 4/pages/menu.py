import streamlit as st
from datetime import datetime

# I N I C I A L I Z A Ç Ã O

if "atividades" not in st.session_state:
    st.session_state.atividades = []

if "status_atividades" not in st.session_state:
    st.session_state.status_atividades = []

# Se não existir nome, define um padrão
if "nome_cliente" not in st.session_state:
    st.session_state.nome_cliente = "Usuário"


# FUNÇÃO DO BOTÃO

def marcar_como_feito(index):
    st.session_state.status_atividades[index] = "Feito"


# F U N D O  E  E S T I L O

st.markdown("""
<style>
    .stApp {
        background-color: #DB8100;
    }
    p { font-size: 25px; color: white; }
    h4 { font-size: 50px; color: white; }
</style>
""", unsafe_allow_html=True)


# I M A G E M

col_esq, col_dir = st.columns([2, 2])
with col_dir:
    st.image("daytoday.png", width=500)


# T Í T U L O

st.markdown(f"<h1>Olá {st.session_state.nome_cliente}</h1>", unsafe_allow_html=True)
st.markdown("<h1>⬇️ ATIVIDADES ⬇️</h1>", unsafe_allow_html=True)


# P R A Z O   (Prazo: HH:MM)

def extrair_prazo(texto):
    try:
        partes = texto.split("•")
        for p in partes:
            p = p.strip()
            if p.lower().startswith("prazo:"):
                return p.replace("Prazo:", "").replace("prazo:", "").strip()
    except:
        return None
    return None


# E X I B I R    A T I V I D A D E S

if not st.session_state.atividades:
    st.markdown("<p>Nenhuma atividade cadastrada ainda.</p>", unsafe_allow_html=True)

else:
    agora = datetime.now().strftime("%H:%M")
    hora_atual = datetime.strptime(agora, "%H:%M")

    for a, atividade in enumerate(st.session_state.atividades):

        prazo = extrair_prazo(atividade)
        status = st.session_state.status_atividades[a]

        # Cor padrão
        cor_texto = "white"

        # Se existir prazo, comparar
        if prazo:
            try:
                hora_prazo = datetime.strptime(prazo, "%H:%M")
                diferenca_minutos = (hora_prazo - hora_atual).total_seconds() / 60

                if diferenca_minutos < 0:
                    cor_texto = "red"         # atrasada
                elif diferenca_minutos <= 60:
                    cor_texto = "yellow"      # faltando menos de 1 hora

            except:
                pass  # caso escreva o prazo errado

        # Se estiver concluída, fica verde
        if status == "Feito":
            cor_texto = "lightgreen"

        col1, col2 = st.columns([8, 1])

        with col1:
            st.markdown(
                f"<h3 style='color:{cor_texto};'>{a+1} - {atividade} ({status})</h3>",
                unsafe_allow_html=True
            )

        with col2:
            if st.button("✅", key=f"btn_{a}"):
                marcar_como_feito(a)
                st.rerun()


# N A V E G A Ç Ã O

if st.button("Cadastrar novas atividades 📚"):
    st.switch_page("pages/adicionar2.py")


# C O N T A D O R   D E   P E N D E N T E S

pendentes = [
    st.session_state.atividades[i]
    for i, status in enumerate(st.session_state.status_atividades)
    if status == "Pendente"
]

qtd_pendentes = len(pendentes)
total = len(st.session_state.status_atividades)

st.markdown(
    f"<h2 style='color:white;'>❌ Tarefas pendentes: "
    f"<span style='color:black;'>{qtd_pendentes} / {total}</span></h2>",
    unsafe_allow_html=True
)

# L I S T A   D E   P E N D E N T E S

if pendentes:
    st.markdown("<h3 style='color:white;'>Lista de tarefas pendentes:</h3>", unsafe_allow_html=True)
    for item in pendentes:
        st.markdown(f"<h4>• {item}</h4>", unsafe_allow_html=True)
else:
    st.markdown("<h4 style='color:white;'>Nenhuma pendente 🎉</h4>", unsafe_allow_html=True)


# Botão do "Sobre"

st.subheader("")
if st.button("Sobre"):
    st.switch_page("pages/sobre.py")
