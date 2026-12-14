import os
import requests
import streamlit as st

OLLAMA = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL = os.getenv("MODEL", "llama3.2:1b")

SYSTEM_PROMPT = os.getenv(
    "SYSTEM_PROMPT",
    "Tu es un assistant de révision pour étudiants."
)

st.title("Mon assistant IA")

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Posez votre question"):

    user_message = {
        "role": "user",
        "content": prompt
    }

    st.chat_message("user").write(prompt)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ] + st.session_state.msgs + [user_message]

    try:
        with st.spinner("Réflexion..."):
            r = requests.post(
                f"{OLLAMA}/api/chat",
                json={
                    "model": MODEL,
                    "messages": messages,
                    "stream": False
                },
                timeout=300
            )

            if r.status_code == 404:
                st.error(
                    f"Modèle indisponible. Exécutez : "
                    f"docker compose exec ollama ollama pull {MODEL}"
                )
            else:
                r.raise_for_status()

                answer = r.json()["message"]["content"]

                st.session_state.msgs.append(user_message)

                st.session_state.msgs.append({
                    "role": "assistant",
                    "content": answer
                })

                st.chat_message("assistant").write(answer)

    except requests.exceptions.ConnectionError:
        st.error(
            "Serveur Ollama indisponible. "
            "Exécutez : docker compose start ollama"
        )

    except requests.exceptions.Timeout:
        st.error(
            "Le serveur met trop de temps à répondre. "
            "Veuillez réessayer."
        )

    except requests.exceptions.RequestException:
        st.error(
            "Une erreur est survenue pendant "
            "la communication avec Ollama."
        )

    except (KeyError, ValueError, TypeError):
        st.error(
            "La réponse reçue du serveur est invalide."
        )