"""Tilgangsport for Streamlit, før tilgang til prosjektdata."""
import base64
from html import escape
import re
import streamlit as st
from auth import load_account, service

TOKEN_KEY = '_auth_token'


def clear_session():
    for key in list(st.session_state):
        del st.session_state[key]


def require_planner():
    try:
        account = load_account()
    except ValueError as error:
        service.revoke(st.session_state.get(TOKEN_KEY))
        clear_session()
        st.error(str(error))
        st.stop()
    token = st.session_state.get(TOKEN_KEY)
    identity = service.validate(token, account)
    if identity:
        st.caption(f'Innlogget som {identity.username} · rolle: {identity.role}')
        if st.button('Logg ut'):
            service.revoke(token)
            clear_session()
            st.rerun()
        return identity
    if token is not None:
        clear_session()
    st.title('Logg inn')
    with st.form('login', clear_on_submit=True):
        username = st.text_input('Brukernavn')
        password = st.text_input('Passord', type='password')
        submitted = st.form_submit_button('Logg inn')
    if submitted:
        token = service.login(username, password, account)
        if token:
            st.session_state[TOKEN_KEY] = token
            st.rerun()
        st.error('Innlogging mislyktes. Kontroller opplysningene eller prøv igjen om 60 sekunder.')
    st.stop()


def dataset_download(csv_bytes, dataset_id):
    csv_download(csv_bytes, dataset_id, 'dataset', 'Last ned denne versjonens CSV')


def csv_download(csv_bytes, identifier, prefix, label):
    # Filnavnet består bare av et begrenset, trygt alfabet.
    filename = re.sub(r'[^A-Za-z0-9_-]', '', prefix) + '-' + re.sub(r'[^A-Za-z0-9_-]', '', str(identifier))[:100] + '.csv'
    encoded = base64.b64encode(csv_bytes).decode('ascii')
    st.markdown(f'<a download="{filename}" href="data:text/csv;base64,{encoded}">{escape(label)}</a>', unsafe_allow_html=True)
