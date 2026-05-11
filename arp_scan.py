import streamlit as st
import requests

API_URL = "http://localhost:8000"


st.title("Network Toolkit")



st.header("Analyse de réseau")

network = st.text_input(
    "Entrer une adresse réseau CIDR",
    placeholder="192.168.1.0/24"
)

if st.button("Analyser"):

    if network:

        r = requests.get(
            f"{API_URL}/network/info",
            params={"network": network}
        )

        if r.status_code == 200:

            data = r.json()

            st.write("### Résultats")

            st.table({
                "Network": [data["network_address"]],
                "Broadcast": [data["broadcast_address"]],
                "Gateway": [data["gateway"]],
                "Hosts": [data["num_hosts"]]
            })

            st.write("#### 5 premières IP utilisables")

            st.table(data["hosts"])

        else:
            st.error("Erreur : réseau invalide")



st.header("Résolution MAC")

ip = st.text_input(
    "Entrer une adresse IP",
    placeholder="192.168.1.1"
)

if st.button("Résoudre"):

    if ip:

        r = requests.get(
            f"{API_URL}/host/mac",
            params={"ip": ip}
        )

        if r.status_code == 200:

            data = r.json()

            st.success(f"MAC Address: {data['mac']}")

        elif r.status_code == 404:

            st.warning("Host not found or unreachable")

        else:

            st.error("Erreur lors de la requête")