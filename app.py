import pandas as pd
import scipy.stats
import streamlit as st
import time

# "Gaveta" que sobrevive às novas execuções do script
# Só é criada na PRIMEIRA vez que o app abre
if 'experiment_no' not in st.session_state:
    st.session_state['experiment_no'] = 0

if 'results' not in st.session_state:
    st.session_state['results'] = []

st.header('Jogando uma moeda')

# Espaço reservado na tela, onde o gráfico vai ser desenhado e atualizado
chart = st.empty()


def toss_coin(n):
    # Joga a moeda n vezes: lista de 0 (coroa) e 1 (cara), 50% de chance cada
    trial_outcomes = scipy.stats.bernoulli.rvs(p=0.5, size=n)

    mean = None
    outcome_no = 0         # quantas jogadas já foram feitas
    outcome_1_count = 0    # quantas deram cara
    means = [0.5]          # média de cada jogada, para o gráfico

    for r in trial_outcomes:
        outcome_no += 1
        if r == 1:
            outcome_1_count += 1
        mean = outcome_1_count / outcome_no   # proporção de caras até agora
        means.append(mean)                    # guarda a média desta jogada
        chart.line_chart(means)               # redesenha o gráfico com a lista inteira
        time.sleep(0.05)                      # pausa curta para ver a linha se formar

    return mean


number_of_trials = st.slider('Número de tentativas?', 1, 1000, 10)
start_button = st.button('Executar')

if start_button:
    st.write(f'Executando o experimento de {number_of_trials} tentativas.')
    st.session_state['experiment_no'] += 1          # conta mais um experimento
    mean = toss_coin(number_of_trials)
    st.write(f'Proporção final de caras: {mean:.3f}')

    # Guarda o resultado deste experimento na gaveta
    st.session_state['results'].append({
        'no': st.session_state['experiment_no'],
        'iterations': number_of_trials,
        'mean': mean,
    })

# Mostra a tabela com TODOS os experimentos guardados na gaveta
st.subheader('Resultados dos experimentos')
st.dataframe(pd.DataFrame(st.session_state['results']))