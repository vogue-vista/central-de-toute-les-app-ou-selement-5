import streamlit as st
import streamlit.components.v1 as components
import requests
import pandas as pd
from bs4 import BeautifulSoup
from groq import Groq

# -------------------------
# CONFIGURATION DE LA PAGE
# -------------------------
st.set_page_config(page_title="Business Suite IA — Pack Central", page_icon="🚀", layout="wide")

# Design haut de gamme et suppression de la barre latérale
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

# -------------------------
# CONFIGURATION PAYPAL
# -------------------------
PAYPAL_CLIENT_ID = "DEMO"  
PAYPAL_PLAN_ID = "DEMO"    

# -------------------------
# GESTION DE L'ACCÈS
# -------------------------
if "est_abonne" not in st.session_state:
    st.session_state.est_abonne = False

try:
    API_KEY = st.secrets["GROQ_API_KEY"]
    SCRAPEDO_API_KEY = st.secrets["SCRAPEDO_API_KEY"]
except:
    API_KEY = ""
    SCRAPEDO_API_KEY = ""

# -------------------------
# INTERFACE D'ACCUEIL SÉCURISÉE
# -------------------------
st.title("🚀 Business Suite IA — Pack Central Élite")
st.write("Votre hub tout-en-un contenant 13 logiciels de pointe propulsés par l'IA.")

# CAS 1 : LE CLIENT N'A PAS ENCORE PAYÉ
if not st.session_state.est_abonne:
    st.warning("🔒 L'accès à la Suite Élite requiert un abonnement actif.")
    
    col_offre, col_connexion = st.columns(2, gap="large")
    
    with col_offre:
        st.subheader("💼 Débloquez les 13 outils pour 200 $/mois")
        st.write("Économisez massivement. Profitez d'un accès illimité à nos modules de vidéo, e-mails, immobilier, recrutement, SEO et notre suite complète e-commerce.")
        st.write("Le paiement est entièrement sécurisé par **PayPal**.")
        
        if PAYPAL_CLIENT_ID == "DEMO":
            paypal_html = """
            <a href="https://paypal.com" target="_blank" style="text-decoration: none;">
                <div style="background-color: #ffc439; color: #003087; text-align: center; 
                            padding: 12px; font-family: Arial, sans-serif; font-weight: bold; 
                            border-radius: 4px; max-width: 300px; cursor: pointer; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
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
        st.write("Connectez-vous pour déverrouiller toute la suite.")
        email = st.text_input("Adresse e-mail de l'entreprise")
        mot_de_passe = st.text_input("Mot de passe", type="password")
        
        if st.button("Se connecter au Pack Élite", use_container_width=True):
            if email == "test@client.com" and mot_de_passe == "elite200":
                st.session_state.est_abonne = True
                st.session_state.connecte = True
                st.success("Accès accordé à l'intégralité de la suite !")
                st.rerun()
            else:
                st.error("Identifiants incorrects ou abonnement inactif.")

                st.error("Identifiants incorrects ou abonnement inactif.")
                st.session_state.est_abonne = True
                st.success("Accès accordé à l'intégralité de la suite !")
                st.rerun()
            else:
                st.error("Identifiants incorrects ou abonnement inactif.")

# CAS 2 : LE CLIENT EST CONNECTÉ ET ABONNÉ -> AFFICHAGE DU DASHBOARD CENTRAL
else:
    st.info("✨ **Pack Central Actif.** Vous bénéficiez de l'accès Élite à toutes nos applications.")
    if st.button("🚪 Se déconnecter du Hub", key="logout"):
        st.session_state.est_abonne = False
        st.rerun()
        
    st.write("---")

    # Regroupement de tes applications sous forme d'onglets (Ajout de l'onglet Stark Suite)
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "🎬 Vidéo (ShortScript)", 
        "🛡️ E-mails (MailShield)", 
        "🏠 Immobilier (ImmoText)", 
        "👔 RH (Recrut-AI)",
        "🔍 SEO (MetaTag)",
        "📦 Stark E-Commerce Suite (8-en-1)"
    ])

    # ----------------------------------------------------
    # ONGLET 1 : SHORTSCRIPT IA
    # ----------------------------------------------------
    with tab1:
        st.subheader("🎬 ShortScript IA")
        with st.container(border=True):
            col_v1, col_v2 = st.columns(2)
            with col_v1:
                sujet_video = st.text_area("Sujet de votre vidéo courte :", placeholder="Ex: 3 astuces psychologiques pour vendre...")
            with col_v2:
                style_video = st.selectbox("Style", ["🔥 Storytelling", "🧠 Éducatif", "⚡ Controverse", "🛠️ Tutoriel"])
                ton_video = st.selectbox("Ton", ["Énergique", "Mystérieux", "Professionnel", "Amical"])
            generer_video = st.button("🚀 Générer le Script Vidéo", use_container_width=True, key="btn_video")

        if generer_video:
            if not sujet_video: st.error("Entrez un sujet.")
            else:
                with st.spinner("Rédaction du script..."):
                    try:
                        client = Groq(api_key=API_KEY)
                        prompt = f"Rédige un script de moins de 60s sous forme de tableau Markdown à 3 colonnes (Section, Voix Off, Visuel). Sujet : {sujet_video}. Style : {style_video}. Ton : {ton_video}."
                        reponse = client.chat.completions.create(model="llama-3.3-70b-versatile", messages=[{"role": "user", "content": prompt}])
                        text = reponse.choices[0].message.content
                        st.markdown(text)
                        st.text_area("Texte brut :", value=text, height=200, key="raw_video")
                    except Exception as e: st.error(f"Erreur : {str(e)}")

    # ----------------------------------------------------
    # ONGLET 2 : MAILSHIELD PRO
    # ----------------------------------------------------
    with tab2:
        st.subheader("🛡️ MailShield Pro")
        with st.container(border=True):
            col_m1, col_m2 = st.columns(2)
            with col_m1:
                situation_mail = st.text_area("Situation en quelques mots bruts :", placeholder="Ex: Mon client me doit 1200$ et ne répond plus...", key="sit_mail")
            with col_m2:
                type_mail = st.selectbox("Type", ["💰 Relance facture", "🛑 Refuser une demande", "⚖️ Litige", "📈 Négociation"])
                fermete_mail = st.selectbox("Fermeté", ["Diplomate & Courtois", "Ferme & Professionnel", "Strict & Juridique"])
            generer_mail = st.button("🛡️ Générer l'E-mail", use_container_width=True, key="btn_mail")

        if generer_mail:
            if not situation_mail: st.error("Décrivez la situation.")
            else:
                with st.spinner("Rédaction de l'e-mail..."):
                    try:
                        client = Groq(api_key=API_KEY)
                        prompt = f"Rédige un e-mail professionnel sans intro ni conclusion avec Objet et Corps. Situation: {situation_mail}. Type: {type_mail}. Fermeté: {fermete_mail}."
                        reponse = client.chat.completions.create(model="llama-3.3-70b-versatile", messages=[{"role": "user", "content": prompt}])
                        text = reponse.choices[0].message.content
                        st.markdown(text)
                        st.text_area("Texte brut :", value=text, height=200, key="raw_mail")
                    except Exception as e: st.error(f"Erreur : {str(e)}")

    # ----------------------------------------------------
    # ONGLET 3 : IMMOTEXT PRO
    # ----------------------------------------------------
    with tab3:
        st.subheader("🏠 ImmoText Pro")
        with st.container(border=True):
            col_i1, col_i2 = st.columns(2)
            with col_i1:
                notes_immo = st.text_area("Notes brutes du bien :", placeholder="Ex: T3 65m2, Lyon 3e, balcon, garage...", key="notes_immo")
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
                        st.text_area("Texte brut :", value=text, height=200, key="raw_immo")
                    except Exception as e: st.error(f"Erreur : {str(e)}")
    # ----------------------------------------------------
    # ONGLET 4 : RECRUT-AI PRO
    # ----------------------------------------------------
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
                        st.text_area("Texte brut :", value=text, height=200, key="raw_rh")
                    except Exception as e: st.error(f"Erreur : {str(e)}")

    # ----------------------------------------------------
    # ONGLET 5 : METATAG SEO
    # ----------------------------------------------------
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
                        st.text_area("Texte brut :", value=text, height=200, key="raw_seo")
                    except Exception as e: st.error(f"Erreur : {str(e)}")
    # ----------------------------------------------------
    # ONGLET 6 : STARK E-COMMERCE SUITE (8-EN-1)
    # ----------------------------------------------------
    with tab6:
        st.subheader("🎛️ Stark Enterprise Suite — E-Commerce")
        
        # Menu de sélection pour naviguer entre les applications e-commerce
        outil_stark = st.selectbox("Sélectionnez l'outil e-commerce à utiliser :", [
            "🤖 Robot Comparateur de Prix Ultra PRO",
            "✍️ Générateur de Fiches Produits IA",
            "📊 Calculateur de Marge & Profits",
            "📈 Analyseur de Produits e‑Commerce",
            "📦 Gestionnaire de Stock Intelligent",
            "💼 Réponses Client Pro IA",
            "🔍 Scraper Web PRO (Scrape.do + IA)",
            "🧪 Analyse HTML IA"
        ])
        
        st.write("---")

        # --- MODULE 1 : COMPARATEUR DE PRIX ---
        if outil_stark == "🤖 Robot Comparateur de Prix Ultra PRO":
            st.write("### 🤖 Comparateur de Prix Ultra PRO")
            produit_comp = st.text_input("Nom du produit à comparer (ex: air fryer, brosse lissante) :", key="prod_stark_comp")
            
            def scrape_with_scrapedo(url: str) -> str:
                try:
                    r = requests.get("https://scrape.do", params={"token": SCRAPEDO_API_KEY, "url": url}, timeout=30)
                    return r.text
                except: return ""

            def extract_google_shopping(query: str):
                results = []
                html = scrape_with_scrapedo(f"https://google.ca{query.replace(' ', '+')}")
                if not html: return results
                soup = BeautifulSoup(html, "html.parser")
                items = soup.select("div.sh-dgr__grid-result, div.sh-pr__product-results > div")
                for item in items[:5]:
                    t = item.select_one("h4, .tAxDx")
                    p = item.select_one(".a8Pemb, .T14wmb")
                    v = item.select_one(".aULzUe, .aULzUe span")
                    l = item.select_one("a")
                    results.append({
                        "Source": "Google Shopping",
                        "Titre": t.text.strip() if t else "Sans titre",
                        "Prix": p.text.strip() if p else "N/A",
                        "Vendeur": v.text.strip() if v else "N/A",
                        "Lien": "https://google.ca" + l.get("href") if l and l.get("href") else ""
                    })
                return results

            def extract_amazon_ca(query: str):
                results = []
                html = scrape_with_scrapedo(f"https://amazon.ca{query.replace(' ', '+')}")
                if not html: return results
                soup = BeautifulSoup(html, "html.parser")
                items = soup.select("div.s-result-item")
                for item in items[:5]:
                    t = item.select_one("h2 a span")
                    p_w = item.select_one("span.a-price-whole")
                    p_f = item.select_one("span.a-price-fraction")
                    l = item.select_one("h2 a")
                    prix = f"{p_w.text.strip().replace(',', '')},{p_f.text.strip()} $" if p_w else "N/A"
                    results.append({
                        "Source": "Amazon",
                        "Titre": t.text.strip() if t else "Sans titre",
                        "Prix": prix,
                        "Vendeur": "Amazon.ca",
                        "Lien": "https://amazon.ca" + l.get("href") if l and l.get("href") else ""
                    })
                return results

            btn_comp = st.button("Lancer la comparaison", key="btn_stark_comp")
            if btn_comp and produit_comp.strip():
                with st.spinner("🔎 Recherche des meilleures offres..."):
                    q = produit_comp.strip()
                    res = extract_google_shopping(q) + extract_amazon_ca(q)
                    if not res: st.error("Aucune offre trouvée.")
                    else:
                        df = pd.DataFrame(res)
                        st.dataframe(df)
                        try:
                            client = Groq(api_key=API_KEY)
                            txt = f"Offres: {res}"
                            chat = client.chat.completions.create(model="llama-3.1-8b-instant", messages=[{"role": "user", "content": f"Analyse ces offres e-commerce et recommande la meilleure option en français: {txt}"}])
                            st.write(chat.choices[0].message.content)
                        except Exception as e: st.error(f"Erreur IA : {e}")

        # --- MODULE 2 : GÉNÉRATEUR DE FICHES ---
        elif outil_stark == "✍️ Générateur de Fiches Produits IA":
            st.write("### ✍️ Générateur de Fiches Produits IA (PRO)")
            nom_p = st.text_input("Nom du produit", key="stark_nom_p")
            ben_p = st.text_area("Bénéfices / caractéristiques", key="stark_ben_p")
            pub_p = st.text_input("Public cible", key="stark_pub_p")
            ton_p = st.selectbox("Ton du texte", ["Professionnel", "Amical", "Luxe", "Fun", "Persuasif"], key="stark_ton_p")
            
            if st.button("Générer la fiche produit", key="btn_stark_fiche"):
                if not nom_p or not ben_p: st.error("Remplissez les champs obligatoires.")
                else:
                    with st.spinner("Génération..."):
                        try:
                            client = Groq(api_key=API_KEY)
                            prompt = f"Génère une fiche produit complète et persuasive. Produit: {nom_p}, Bénéfices: {ben_p}, Cible: {pub_p}, Ton: {ton_p}."
                            chat = client.chat.completions.create(model="llama-3.1-8b-instant", messages=[{"role": "user", "content": prompt}])
                            st.write(chat.choices[0].message.content)
                        except Exception as e: st.error(f"Erreur : {e}")

        # --- MODULE 3 : CALCULATEUR DE MARGE ---
        elif outil_stark == "📊 Calculateur de Marge & Profits":
            st.write("### 📊 Calculateur de Marge & Profits (PRO)")
            p_vente = st.number_input("Prix de vente ($)", min_value=0.0, step=0.01, key="stark_pv")
            p_achat = st.number_input("Prix d'achat ($)", min_value=0.0, step=0.01, key="stark_pa")
            f_plat = st.number_input("Frais plateforme (%)", min_value=0.0, max_value=100.0, value=10.0, key="stark_fp")
            f_pub = st.number_input("Coût pub par vente ($)", min_value=0.0, step=0.01, key="stark_fpub")
            
            if st.button("Calculer", key="btn_stark_calc"):
                if p_vente == 0 or p_achat == 0: st.error("Les prix doivent être supérieurs à 0.")
                else:
                    profit = p_vente - p_achat - (p_vente * (f_plat / 100)) - f_pub
                    marge = (profit / p_vente) * 100
                    st.write(f"💰 **Profit par vente :** {profit:.2f} $")
                    st.write(f"📊 **Marge nette :** {marge:.2f} %")
                    if profit > 0: st.success("Rentable ✅")
                    else: st.error("Non rentable ❌")

        # --- MODULE 4 : ANALYSEUR DE PRODUITS ---
        elif outil_stark == "📈 Analyseur de Produits e‑Commerce":
            st.write("### 📈 Analyseur de Produits e‑Commerce (IA PRO)")
            prod_an = st.text_input("Nom du produit à analyser :", key="stark_prod_an")
            if st.button("Analyser avec IA", key="btn_stark_an"):
                if not prod_an.strip(): st.error("Entrez un mot-clé.")
                else:
                    with st.spinner("Analyse en cours..."):
                        try:
                            client = Groq(api_key=API_KEY)
                            prompt = f"Analyse le potentiel e-commerce du produit suivant (demande, concurrence, risques, recommandation): {prod_an}. Renvoie un format structuré."
                            chat = client.chat.completions.create(model="llama-3.1-8b-instant", messages=[{"role": "user", "content": prompt}])
                            st.code(chat.choices[0].message.content)
                        except Exception as e: st.error(f"Erreur : {e}")
        # --- MODULE 5 : GESTIONNAIRE DE STOCK ---
        elif outil_stark == "📦 Gestionnaire de Stock Intelligent":
            st.write("### 📦 Gestionnaire de Stock Intelligent (PRO)")
            try:
                SHEET_URL = st.secrets["GOOGLE_SHEET_URL"]
                def charger_stock():
                    try: return pd.read_csv(SHEET_URL)
                    except: return pd.DataFrame(columns=["produit", "quantite", "seuil"])
                
                df_stock = charger_stock()
                st.subheader("➕ Ajouter un produit")
                nom_st = st.text_input("Nom du produit", key="st_nom_st")
                qte_st = st.number_input("Quantité", min_value=0, step=1, key="st_qte_st")
                seuil_st = st.number_input("Seuil d’alerte", min_value=0, step=1, key="st_seuil_st")
                
                if st.button("Ajouter au stock", key="btn_st_add"):
                    if not nom_st: st.error("Le nom est obligatoire.")
                    else:
                        nouveau = pd.DataFrame([{"produit": nom_st, "quantite": int(qte_st), "seuil": int(seuil_st)}])
                        df_stock = pd.concat([df_stock, nouveau], ignore_index=True)
                        st.success("Produit ajouté ! Copiez le CSV ci-dessous dans votre Google Sheet :")
                        st.code(df_stock.to_csv(index=False))
                
                st.write("### 📋 Stock actuel")
                if df_stock.empty: st.info("Aucun produit.")
                else:
                    st.dataframe(df_stock)
                    alertes = df_stock[df_stock["quantite"] <= df_stock["seuil"]]
                    if len(alertes) > 0: st.error("Produits à réapprovisionner :") ; st.dataframe(alertes)
                    else: st.success("Aucune alerte stock ✅")
            except:
                st.error("Configurez GOOGLE_SHEET_URL dans vos secrets pour activer le stock.")

        # --- MODULE 6 : RÉPONSES CLIENTS PRO ---
        elif outil_stark == "💼 Réponses Client Pro IA":
            st.write("### 💼 Réponses Client Pro IA")
            msg_cl = st.text_area("Message reçu du client :", key="stark_msg_cl")
            ton_cl = st.selectbox("Ton de la réponse", ["Professionnel", "SAV Premium", "Amical", "Ferme mais poli"], key="stark_ton_cl")
            
            if st.button("Générer la réponse", key="btn_stark_rep"):
                if not msg_cl.strip(): st.error("Entrez un message.")
                else:
                    with st.spinner("Rédaction..."):
                        try:
                            client = Groq(api_key=API_KEY)
                            prompt = f"Rédige une réponse SAV e-commerce courte et polie au message suivant. Ton: {ton_cl}. Message: {msg_cl}"
                            chat = client.chat.completions.create(model="llama-3.1-8b-instant", messages=[{"role": "user", "content": prompt}])
                            st.code(chat.choices.message.content)
                        except Exception as e: st.error(f"Erreur : {e}")

        # --- MODULE 7 : SCRAPER WEB PRO ---
        elif outil_stark == "🔍 Scraper Web PRO (Scrape.do + IA)":
            st.write("### 🔍 Scraper Web PRO")
            url_scr = st.text_input("URL à scraper :", key="stark_url_scr")
            
            if st.button("Scraper et analyser", key="btn_stark_scr"):
                if not url_scr.strip(): st.error("Entrez une URL.")
                else:
                    with st.spinner("Scraping en cours..."):
                        try:
                            r = requests.get("https://scrape.do", params={"token": SCRAPEDO_API_KEY, "url": url_scr}, timeout=30)
                            soup = BeautifulSoup(r.text, "html.parser")
                            titre = soup.title.text.strip() if soup.title else "Aucun titre"
                            paras = [p.text.strip() for p in soup.find_all("p") if p.text.strip()][:5]
                            st.write(f"**Titre détecté :** {titre}")
                            client = Groq(api_key=API_KEY)
                            chat = client.chat.completions.create(model="llama-3.1-8b-instant", messages=[{"role": "user", "content": f"Fais un résumé et une recommandation SEO en français pour ce site. Titre: {titre}. Contenu: {paras}"}])
                            st.write(chat.choices.message.content)
                        except Exception as e: st.error(f"Erreur : {e}")

        # --- MODULE 8 : ANALYSEUR HTML ---
        elif outil_stark == "🧪 Analyse HTML IA":
            st.write("### 🧪 Analyse HTML IA")
            html_in = st.text_area("Colle ton HTML ici :", height=200, key="stark_html_in")
            
            if st.button("Analyser le code", key="btn_stark_html"):
                if not html_in.strip(): st.error("Collez du code HTML.")
                else:
                    with st.spinner("Analyse..."):
                        try:
                            soup = BeautifulSoup(html_in, "html.parser")
                            t = soup.find(["h1", "h2", "h3"])
                            titre = t.text.strip() if t else "Inconnu"
                            client = Groq(api_key=API_KEY)
                            chat = client.chat.completions.create(model="llama-3.1-8b-instant", messages=[{"role": "user", "content": f"Analyse le potentiel e-commerce et structure SEO de ce code HTML. Titre détecté: {titre}. Code: {html_in[:2000]}"}])
                            st.write(chat.choices.message.content)
                        except Exception as e: st.error(f"Erreur : {e}")

