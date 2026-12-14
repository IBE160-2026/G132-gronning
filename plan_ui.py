"""Forhåndsvisning, uttrykkelig godkjenning og gjenåpning av plansnapshot."""
import hashlib
import json
import sqlite3

import pandas as pd
import streamlit as st

from auth_ui import TOKEN_KEY, csv_download
from plan_export import export_plan
from plans import approve_plan, build_draft


WEEK_LABELS = {
    'week_start': 'Uke', 'forecast': 'Uavrundet prognose', 'scenario': 'Valgt scenario',
    'margin': 'Separat margin', 'planned': 'Uavrundet plan', 'rounded': 'Avrundet mengde',
    'adjustment': 'Ukejustering', 'reason': 'Begrunnelse', 'quantity': 'Endelig mengde',
}


def clear_confirmation():
    st.session_state['plan_confirm'] = False


def reset_adjustments():
    st.session_state.pop('_plan_fingerprint', None)
    for key in list(st.session_state):
        if key.startswith('plan_quantity_') or key.startswith('plan_reason_') or key == 'plan_confirm':
            del st.session_state[key]


def track_source(source_bytes, dataset_id, product_id, method):
    """Kildeskift nullstiller også når et mellomliggende utkast er ugyldig."""
    fingerprint = (hashlib.sha256(source_bytes).hexdigest(), dataset_id, product_id, method)
    if st.session_state.get('_plan_source') != fingerprint:
        reset_adjustments()
        st.session_state['_plan_source'] = fingerprint


def week_table(rows):
    return pd.DataFrame(rows).rename(columns=WEEK_LABELS)


def show_saved_plans(store):
    saved_notice = st.session_state.pop('_plan_saved_notice', None)
    if saved_notice:
        st.success(f'Planen er godkjent og lagret med ID {saved_notice}.')
    with st.expander('Godkjente planer – åpne lagret snapshot'):
        try:
            plans = store.list_plans(st.session_state.get(TOKEN_KEY))
            if not plans:
                st.caption('Ingen planer er godkjent ennå.')
                return
            labels = {p['id']: f"{p['product_name']} · {p['approved_at']} · {p['id']}" for p in plans}
            selected = st.selectbox('Godkjent plan', list(labels), format_func=labels.get, key='saved_plan')
            if st.button('Åpne godkjent plan'):
                st.session_state['opened_plan_id'] = selected
            opened = st.session_state.get('opened_plan_id')
            if opened:
                snapshot = store.get(opened, st.session_state.get(TOKEN_KEY))
                st.markdown('**Lagret godkjent plan – separat fra utkastet nedenfor**')
                st.caption(f"{snapshot['product_name']} · {snapshot['method']} · {snapshot['scenario']}. "
                           'Nye valg i utkastet endrer ikke denne planen. Last ned CSV nedenfor for å eksportere.')
                st.write(f"Godkjent av {snapshot['approver']} · {snapshot['approved_at']} (UTC)")
                st.caption(f"Plan-ID: {snapshot['id']} · dataversjon: {snapshot['dataset_id']}")
                st.dataframe(week_table(snapshot['weeks']), hide_index=True, key='approved_plan_table')
                with st.expander('Les ukemengder og begrunnelser som tekst'):
                    st.caption('Samme lagrede plan som i tabellen. Her vises hele begrunnelsen for hver uke.')
                    for row in snapshot['weeks']:
                        st.text(f"{row['week_start']}: {row['quantity']} stykk\nBegrunnelse: {row['reason'] or 'Ingen ukejustering.'}")
                csv_download(export_plan(store, opened, st.session_state.get(TOKEN_KEY)),
                             snapshot['id'], 'plan', 'Last ned godkjent plan (CSV)')
                st.json(snapshot, expanded=False)
        except (ValueError, OSError, sqlite3.Error) as error:
            st.error(f'Kunne ikke åpne godkjente planer: {error}')


def show_approval(store, **choices):
    st.subheader('Godkjenn planen')
    st.caption('Utkast – ikke lagret som godkjent plan. Kontroller mengdene og bekreft før du lagrer. '
               'Etter godkjenning finner du planen og CSV-eksporten under «Godkjente planer» øverst.')
    if not choices['dataset_id']:
        st.info('Lagre datasettet og åpne den lagrede versjonen før godkjenning. Fjern eventuell opplasting.')
        return
    try:
        draft = build_draft(store.datasets, **choices)
        fingerprint = hashlib.sha256(json.dumps(choices, sort_keys=True).encode()).hexdigest()
        if st.session_state.get('_plan_fingerprint') != fingerprint:
            reset_adjustments()
            for row in draft['weeks']:
                st.session_state[f"plan_quantity_{row['week_start']}"] = row['rounded']
                st.session_state[f"plan_reason_{row['week_start']}"] = ''
            st.session_state['plan_confirm'] = False
            st.session_state['_plan_fingerprint'] = fingerprint
        st.caption('Hver uke avrundes etter scenario og margin til nærmeste heltall, med 0,5 opp. Endret heltallsmengde krever begrunnelse.')
        adjustments = {}
        with st.expander('Ukejusteringer – hele enheter og begrunnelser'):
            for row in draft['weeks']:
                week = row['week_start']
                quantity = st.number_input(f'Endelig mengde {week}', min_value=0, step=1, key=f'plan_quantity_{week}', on_change=clear_confirmation)
                reason = st.text_input(f'Begrunnelse {week}', key=f'plan_reason_{week}', on_change=clear_confirmation)
                adjustments[week] = {'quantity': quantity, 'reason': reason}
        valid = True
        try:
            preview = build_draft(store.datasets, **choices, adjustments=adjustments)
        except ValueError as error:
            valid = False
            st.error(str(error))
            # Vis alle innførte mengder og begrunnelser også når valideringen feiler.
            preview = draft
            for row in preview['weeks']:
                change = adjustments[row['week_start']]
                row.update(quantity=change['quantity'], reason=change['reason'],
                           adjustment=change['quantity'] - row['rounded'])
        st.dataframe(week_table(preview['weeks']), hide_index=True, key='approval_preview')
        st.caption(f"Dataversjon: {draft['dataset_id']} · {draft['product_name']} · {draft['method']} · {draft['scenario']} · enhet: units")
        confirmed = st.checkbox('Jeg har kontrollert alle tolv mengder og begrunnelser og godkjenner planen.', key='plan_confirm')
        if st.button('Godkjenn og lagre planen', disabled=not valid or not confirmed):
            snapshot = approve_plan(store, st.session_state.get(TOKEN_KEY), **choices, adjustments=adjustments)
            st.session_state['opened_plan_id'] = snapshot['id']
            st.session_state['_plan_saved_notice'] = snapshot['id']
            st.rerun()
    except (ValueError, OSError, sqlite3.Error) as error:
        st.error(f'Godkjenning mislyktes: {error}')
