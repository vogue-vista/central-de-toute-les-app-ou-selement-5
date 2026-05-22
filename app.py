import streamlit as st
import streamlit.components.v1 as components
from groq import Groq

# -------------------------
# CONFIGURATION DE LA PAGE
# -------------------------
st.set_page_config(page_title="Business Suite IA — Pack Central", page_icon="🚀", layout="wide")

st.markdown("""
<style>
[data-testid="stSidebar"] {display: none !important;}
[data-testid="stSidebarNav"] {display: none !important;}
@import url('https://googleapis.com');
html, body, div, p, h1, h2, h3, h4, h5, h6, span, button {
    font-family: 'Poppins', sans-serif !important;
}
</style>
""", unsafe_allow_html=True)

PAYPAL_CLIENT_ID = "DEMO"  
PAYPAL_PLAN_ID = "DEMO"    

if "est_abonne" not in st.session_state:
    st.session_state.est_abonne = False

try:
    API_KEY = st.secrets["GROQ_API_KEY"]
except:
    API_KEY = ""

st.title("🚀 Business Suite IA — Pack Central")
st.write("Votre hub tout-en-un contenant vos logiciels de pointe propulsés par l'IA.")

# CAS 1 : NON PAYÉ
if not st.session_state.est_abonne:
    st.warning("🔒 L'accès à la Suite Élite requiert un abonnement actif.")
    col_offre, col_connexion = st.columns(2, gap="large")
    
    with col_offre:
        st.subheader("💼 Débloquez les outils pour 200 $/mois")
        st.write("Profitez d'un accès illimité à nos modules de vidéo, e-mails, immobilier, recrutement et SEO.")
        
        if PAYPAL_CLIENT_ID == "DEMO":
            paypal_html = """
            <a href="https://paypal.com" target="_blank" style="text-decoration: none;">
                <div style="background-color: #ffc439; color: #003087; text-align: center; 
                            padding: 12px; font-family: Arial, sans-serif; font-weight: bold; 
                            border-radius: 4px; max-width: 300px; cursor: pointer;">
                    🟨 Activer mon Pack Élite avec PayPal (Démo)
                </div>
            </a>
            """
        else:
            paypal_html = f"""
            <div id="paypal-button-container-fixed" style="max-width: 350px; margin-top: 20px;"></div>
            <script src="https://paypal.com/sdk/js?client-id={PAYPAL_CLIENT_ID}&vault=true&intent=subscription"></script>
            <script>
              paypal.Buttons({{
                  style: {{ shape: 'rect', color: 'gold', layout: 'vertical', label: 'subscribe' }},
                  createSubscription: function(data, actions) {{ return actions.subscription.create({{ 'plan_id': '{PAYPAL_PLAN_ID}' }}); }},
                  onApprove: function(data, actions) {{ alert('Abonnement réussi !'); }}
              }}).render('#paypal-button-container-fixed');
            </script>
            """
        components.html(paypal_html, height=150, scrolling=False)
        
    with col_connexion:
        st.subheader("🔑 Espace Membre")
        email = st.text_input("Adresse e-mail")
        mot_de_passe = st.text_input("Mot de passe", type="password")
        
        if st.button("Se connecter au Pack Élite", use_container_width=True):
            if email == "test@client.com" and mot_de_passe == "elite200":
                st.session_state.est_abonne = True
                st.success("Accès accordé !")
                st.rerun()
            else:
                st.error("Identifiants incorrects.")

# CAS 2 : PAYÉ (DÉBUT DU DASHBOARD)
else:
    st.info("✨ **Pack Central Actif.** Accès Élite déverrouillé.")
    if st.button("🚪 Se déconnecter du Hub", key="logout"):
        st.session_state.est_abonne = False
        st.rerun()
        
    st.write("---")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🎬 Vidéo (ShortScript)", "🛡️ E-mails (MailShield)", 
        "🏠 Immobilier (ImmoText)", "👔 RH (Recrut-AI)", "🔍 SEO (MetaTag)"
    ])
    with tab1:
        st.subheader("🎬 ShortScript IA")
        with st.container(border=True):
            col_v1, col_v2 = st.columns(2)
            with col_v1:
                sujet_video = st.text_area("Sujet de votre vidéo courte :", placeholder="Ex: 3 astuces...")
            with col_v2:
                style_video = st.selectbox("Style", ["🔥 Storytelling", "🧠 Éducatif", "⚡ Controverse"])
                ton_video = st.selectbox("Ton", ["Énergique", "Professionnel", "Amical"])
            generer_video = st.button("🚀 Générer le Script Vidéo", use_container_width=True, key="btn_video")

        if generer_video:
            if not sujet_video: st.error("Entrez un sujet.")
            else:
                with st.spinner("Rédaction..."):
                    try:
                        client = Groq(api_key=API_KEY)
                        prompt = f"Rédige un script de moins de 60s sous forme de tableau Markdown à 3 colonnes (Section, Voix Off, Visuel). Sujet: {sujet_video}."
                        reponse = client.chat.completions.create(model="llama-3.3-70b-versatile", messages=[{"role": "user", "content": prompt}])
                        text = reponse.choices[0].message.content
                        st.markdown(text)
                        st.text_area("Texte brut :", value=text, height=150, key="raw_video")
                    except Exception as e: st.error(f"Erreur : {str(e)}")

    with tab2:
        st.subheader("🛡️ MailShield Pro")
        with st.container(border=True):
            col_m1, col_m2 = st.columns(2)
            with col_m1:
                situation_mail = st.text_area("Situation en mots bruts :", placeholder="Ex: Facture impayée...", key="sit_mail")
            with col_m2:
                type_mail = st.selectbox("Type", ["💰 Relance", "🛑 Refus", "⚖️ Litige"])
                fermete_mail = st.selectbox("Fermeté", ["Diplomate", "Ferme", "Strict"])
            generer_mail = st.button("🛡️ Générer l'E-mail", use_container_width=True, key="btn_mail")

        if generer_mail:
            if not situation_mail: st.error("Décrivez la situation.")
            else:
                with st.spinner("Rédaction..."):
                    try:
                        client = Groq(api_key=API_KEY)
                        prompt = f"Rédige un mail pro sans intro ni conclusion avec Objet et Corps. Situation: {situation_mail}."
                        reponse = client.chat.completions.create(model="llama-3.3-70b-versatile", messages=[{"role": "user", "content": prompt}])
                        text = reponse.choices[0].message.content
                        st.markdown(text)
                        st.text_area("Texte brut :", value=text, height=150, key="raw_mail")
                    except Exception as e: st.error(f"Erreur : {str(e)}")
    with tab3:
        st.subheader("🏠 ImmoText Pro")
        with st.container(border=True):
            col_i1, col_i2 = st.columns(2)
            with col_i1:
                notes_immo = st.text_area("Notes brutes du bien :", placeholder="Ex: T3 65m2, Lyon 3e...", key="notes_immo")
            with col_i2:
                style_immo = st.selectbox("Style de l'annonce", ["✨ Coup de cœur", "💼 Professionnel", "🏙️ Réseaux Sociaux"])
                prix_immo = st.text_input("Prix :", placeholder="Ex: 250 000 €", key="prix_immo")
            generer_immo = st.button("🏠 Générer l'Annonce", use_container_width=True, key="btn_immo")

        if generer_immo:
            if not notes_immo: st.error("Entrez les notes du bien.")
            else:
                with st.spinner("Rédaction de l'annonce..."):
                    try:
                        client = Groq(api_key=API_KEY)
                        prompt = f"Rédige une annonce immobilière structurée avec émojis. Notes: {notes_immo}. Prix: {prix_immo}. Style: {style_immo}."
                        reponse = client.chat.completions.create(model="llama-3.3-70b-versatile", messages=[{"role": "user", "content": prompt}])
                        text = reponse.choices[0].message.content
                        st.markdown(text)
                        st.text_area("Texte brut :", value=text, height=150, key="raw_immo")
                    except Exception as e: st.error(f"Erreur : {str(e)}")

    with tab4:
        st.subheader("👔 Recrut-AI Pro")
        with st.container(border=True):
            col_r1, col_r2 = st.columns(2)
            with col_r1:
                poste_rh = st.text_input("Intitulé du poste :", placeholder="Ex: Commercial sédentaire", key="poste_rh")
                comp_rh = st.text_area("Compétences exigées :", placeholder="Ex: 2 ans d'expérience...", key="comp_rh")
            with col_r2:
                outil_rh = st.selectbox("Outil", ["📋 Fiche de poste complète", "❓ Guide de 10 Questions", "🔥 Message LinkedIn"])
            generer_rh = st.button("👔 Générer le document RH", use_container_width=True, key="btn_rh")

        if generer_rh:
            if not poste_rh: st.error("Entrez l'intitulé du poste.")
            else:
                with st.spinner("Génération du document RH..."):
                    try:
                        client = Groq(api_key=API_KEY)
                        prompt = f"Agis en tant que DRH. Génère ceci : {outil_rh} pour le poste de {poste_rh}. Compétences : {comp_rh}."
                        reponse = client.chat.completions.create(model="llama-3.3-70b-versatile", messages=[{"role": "user", "content": prompt}])
                        text = reponse.choices[0].message.content
                        st.markdown(text)
                        st.text_area("Texte brut :", value=text, height=150, key="raw_rh")
                    except Exception as e: st.error(f"Erreur : {str(e)}")

    with tab5:
        st.subheader("🔍 MetaTag SEO")
        with st.container(border=True):
            col_s1, col_s2 = st.columns(2)
            with col_s1:
                sujet_seo = st.text_input("Sujet de la page web :", placeholder="Ex: Apprendre la guitare...", key="sujet_seo")
            with col_s2:
                mots_seo = st.text_input("Mots-clés (séparés par des virgules) :", placeholder="Ex: guitare, débutant...", key="mots_seo")
            generer_seo = st.button("🚀 Générer les Balises SEO", use_container_width=True, key="btn_seo")

        if generer_seo:
            if not sujet_seo: st.error("Entrez le sujet de la page.")
            else:
                with st.spinner("Calcul des balises..."):
                    try:
                        client = Groq(api_key=API_KEY)
                        prompt = f"Donne 3 propositions de Meta Title (<60 car) et Meta Description (<160 car) pour le sujet {sujet_seo} avec les mots-clés {mots_seo}. Indique le compteur de caractères."
                        reponse = client.chat.completions.create(model="llama-3.3-70b-versatile", messages=[{"role": "user", "content": prompt}])
                        text = reponse.choices[0].message.content
                        st.markdown(text)
                        st.text_area("Texte brut :", value=text, height=150, key="raw_seo")
                    except Exception as e: st.error(f"Erreur : {str(e)}")
