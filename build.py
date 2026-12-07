"""Generates the static pages of glow.tecknologiks.com (EN at the root, FR in fr/).

Usage: python3 build.py .
"""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])
MAIL = "support@tecknologiks.com"
DOMAIN = "https://glow.tecknologiks.com/"
UPDATED = {"en": "December 8, 2026", "fr": "8 décembre 2026"}

PAGES = {
    "en": {"home": "index.html", "privacy": "privacy.html", "support": "support.html", "legal": "legal.html"},
    "fr": {"home": "index.html", "privacy": "confidentialite.html", "support": "support.html", "legal": "mentions-legales.html"},
}
LABELS = {
    "en": {"home": "Home", "privacy": "Privacy", "support": "Support", "legal": "Legal notice", "privacy_long": "Privacy policy"},
    "fr": {"home": "Accueil", "privacy": "Confidentialité", "support": "Support", "legal": "Mentions légales", "privacy_long": "Politique de confidentialité"},
}


def href(lang, page, from_lang):
    if lang == from_lang:
        return PAGES[lang][page] if page != "home" else "./"
    if lang == "fr":
        return "fr/" + (PAGES["fr"][page] if page != "home" else "")
    return "../" + (PAGES["en"][page] if page != "home" else "")


def render(lang, page, title, description, body):
    pre = "" if lang == "en" else "../"
    other = "fr" if lang == "en" else "en"
    L = LABELS[lang]
    current = ' aria-current="page"'
    nav = "\n".join(
        f'        <a href="{href(lang, p, lang)}"{current if p == page else ""}>{L[p]}</a>'
        for p in ("support", "privacy"))
    foot = "\n".join(f'        <a href="{href(lang, p, lang)}">{L["privacy_long"] if p == "privacy" else L[p]}</a>'
                     for p in ("home", "support", "privacy", "legal"))
    alt_en = DOMAIN + (PAGES["en"][page] if page != "home" else "")
    alt_fr = DOMAIN + "fr/" + (PAGES["fr"][page] if page != "home" else "")
    trademarks = ("App Store, iPhone and iPad are trademarks of Apple Inc. Glow is neither affiliated with nor endorsed by Apple."
                  if lang == "en" else
                  "App Store, iPhone et iPad sont des marques d’Apple Inc. Glow n’est ni affilié à Apple ni approuvé par elle.")
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#3a2a3f">
  <link rel="icon" href="{pre}assets/icon-64.png" type="image/png">
  <link rel="apple-touch-icon" href="{pre}assets/icon-180.png">
  <link rel="alternate" hreflang="en" href="{alt_en}">
  <link rel="alternate" hreflang="fr" href="{alt_fr}">
  <link rel="alternate" hreflang="x-default" href="{alt_en}">
  <link rel="stylesheet" href="{pre}assets/style.css">
</head>
<body>
  <div class="wrap">
    <header class="site">
      <a class="brand" href="./">Glow</a>
      <nav class="site" aria-label="Navigation">
{nav}
        <a href="{href(other, page, lang)}" hreflang="{other}" lang="{other}">{other.upper()}</a>
      </nav>
    </header>

{body}

    <footer class="site">
      <nav aria-label="{'Legal links' if lang == 'en' else 'Liens légaux'}">
{foot}
      </nav>
      <p>{trademarks}</p>
      <p>© 2026 <a href="https://tecknologiks.com/">TecKnologikS</a></p>
    </footer>
  </div>
</body>
</html>
"""


def app_icon(pre):
    return f'        <img class="app-icon" src="{pre}assets/icon-512.png" width="160" height="160" alt="">'


HOME = {
    "en": f"""    <main>
      <section class="hero">
{app_icon("")}
        <h1>Your screen,<br>a makeup light.</h1>
        <p class="lead">Glow turns your iPhone or iPad into a makeup mirror: live video of the front camera, lit by the screen around it.</p>
        <!-- App Store link: TODO -->
        <p class="price-note">Coming soon on the App Store, for iPhone and iPad. Free, no ads, no account.</p>
      </section>

      <section class="features" aria-label="Features">
        <div class="feature"><h3>Halo light</h3><p>The screen around the video acts as a light. Switch it off and the video fills the screen in a thin frame.</p></div>
        <div class="feature"><h3>Adjustable white</h3><p>From 2700 K (warm) to 6500 K (cool), to match the light you are going to be seen in.</p></div>
        <div class="feature"><h3>Mirror or true view</h3><p>One button switches between the mirrored image and the true view, the one others see.</p></div>
        <div class="feature"><h3>Bright and awake</h3><p>The screen brightness goes to maximum while the light is on, and the screen does not go to sleep while the app is open.</p></div>
        <div class="feature"><h3>iPhone and iPad</h3><p>Works on iPhone and on iPad, in every orientation. Requires iOS 26 or later. In English and French.</p></div>
        <div class="feature"><h3>Private by design</h3><p>The camera image is only displayed live on your device. Nothing is recorded, stored or sent.</p></div>
      </section>
    </main>""",
    "fr": f"""    <main>
      <section class="hero">
{app_icon("../")}
        <h1>Votre écran,<br>une lumière de maquillage.</h1>
        <p class="lead">Glow transforme votre iPhone ou votre iPad en miroir lumineux : la vidéo en direct de la caméra frontale, éclairée par l’écran tout autour.</p>
        <!-- App Store link: TODO -->
        <p class="price-note">Bientôt sur l’App Store, pour iPhone et iPad. Gratuit, sans pub, sans compte.</p>
      </section>

      <section class="features" aria-label="Fonctionnalités">
        <div class="feature"><h3>Lumière Halo</h3><p>L’écran autour de la vidéo sert de lumière. Éteignez-la et la vidéo remplit l’écran dans un cadre fin.</p></div>
        <div class="feature"><h3>Blanc réglable</h3><p>De 2700 K (chaud) à 6500 K (froid), pour s’accorder à la lumière dans laquelle vous serez vue.</p></div>
        <div class="feature"><h3>Miroir ou vue réelle</h3><p>Un bouton bascule entre l’image en miroir et la vue réelle, celle que voient les autres.</p></div>
        <div class="feature"><h3>Lumineux et éveillé</h3><p>La luminosité de l’écran passe au maximum quand la lumière est allumée, et l’écran ne se met pas en veille tant que l’app est ouverte.</p></div>
        <div class="feature"><h3>iPhone et iPad</h3><p>Fonctionne sur iPhone et sur iPad, dans toutes les orientations. Nécessite iOS 26 ou ultérieur. En français et en anglais.</p></div>
        <div class="feature"><h3>Privé par conception</h3><p>L’image de la caméra est seulement affichée en direct sur votre appareil. Rien n’est enregistré, conservé ni envoyé.</p></div>
      </section>
    </main>""",
}

PRIVACY = {
    "en": f"""    <main class="doc">
      <h1>Privacy policy</h1>
      <p class="updated">Last updated: {UPDATED['en']}</p>
      <div class="summary"><strong>In short:</strong> Glow collects no data at all. The camera image is only displayed live on your device. Nothing is recorded, stored or sent.</div>

      <h2>The app</h2>
      <ul>
        <li>Glow has no account, no ads, no in-app purchase, no analytics and no tracking.</li>
        <li>The app does not use the network.</li>
        <li>No data about you is collected, by TecKnologikS or by anyone else through the app.</li>
      </ul>

      <h2>Camera</h2>
      <ul>
        <li>The app asks for permission to use the camera. It is used only for the mirror: the front camera image is displayed live on the screen.</li>
        <li>The image is not recorded, not stored and not sent anywhere.</li>
        <li>You can refuse or withdraw the permission in iOS Settings &gt; Glow &gt; Camera. Without it, the mirror cannot show your image.</li>
      </ul>

      <h2>This website</h2>
      <p>This website sets no cookie and loads no third-party resource. It is hosted by GitHub Pages (GitHub, Inc., United States), which may process technical connection data such as your IP address.</p>

      <h2>Your rights and contact</h2>
      <p>Since the app collects no data, there is nothing to access or delete on our side. For any question, write to <a href="mailto:{MAIL}">{MAIL}</a>. In France, you can lodge a complaint with the CNIL (<a href="https://www.cnil.fr">www.cnil.fr</a>).</p>

      <h2>Changes</h2>
      <p>If this policy changes, the new version is published on this page with its date.</p>
    </main>""",
    "fr": f"""    <main class="doc">
      <h1>Politique de confidentialité</h1>
      <p class="updated">Dernière mise à jour : {UPDATED['fr']}</p>
      <div class="summary"><strong>En bref :</strong> Glow ne collecte aucune donnée. L’image de la caméra est seulement affichée en direct sur votre appareil. Rien n’est enregistré, conservé ni envoyé.</div>

      <h2>L’application</h2>
      <ul>
        <li>Glow n’a ni compte, ni publicité, ni achat intégré, ni mesure d’audience, ni suivi.</li>
        <li>L’app n’utilise pas le réseau.</li>
        <li>Aucune donnée vous concernant n’est collectée, ni par TecKnologikS ni par un tiers via l’app.</li>
      </ul>

      <h2>Caméra</h2>
      <ul>
        <li>L’app demande l’autorisation d’utiliser la caméra. Elle ne sert qu’au miroir : l’image de la caméra frontale est affichée en direct à l’écran.</li>
        <li>L’image n’est ni enregistrée, ni conservée, ni envoyée où que ce soit.</li>
        <li>Vous pouvez refuser ou retirer l’autorisation dans Réglages iOS &gt; Glow &gt; Caméra. Sans elle, le miroir ne peut pas afficher votre image.</li>
      </ul>

      <h2>Ce site</h2>
      <p>Ce site ne dépose aucun cookie et ne charge aucune ressource tierce. Il est hébergé par GitHub Pages (GitHub, Inc., États-Unis), qui peut traiter des données techniques de connexion, comme l’adresse IP.</p>

      <h2>Vos droits et contact</h2>
      <p>L’app ne collectant aucune donnée, il n’y a rien à consulter ni à supprimer de notre côté. Pour toute question, écrivez à <a href="mailto:{MAIL}">{MAIL}</a>. En France, vous pouvez saisir la CNIL (<a href="https://www.cnil.fr">www.cnil.fr</a>).</p>

      <h2>Modifications</h2>
      <p>Si cette politique change, la nouvelle version est publiée sur cette page avec sa date.</p>
    </main>""",
}

SUPPORT = {
    "en": f"""    <main class="doc">
      <h1>Support</h1>
      <p class="updated">A question, a problem? Write to us.</p>
      <div class="summary">Contact: <a href="mailto:{MAIL}">{MAIL}</a><br>If you can, tell us your iPhone or iPad model and its iOS version.</div>

      <h2>Frequently asked questions</h2>

      <h3>The camera access was refused, what can I do?</h3>
      <p>Open iOS Settings &gt; Glow &gt; Camera and turn the permission on, then go back to the app. The camera is only used to show the mirror: nothing is recorded or sent.</p>

      <h3>The light is not bright enough</h3>
      <p>Check that the light is on: the screen brightness only goes to maximum while it is on. Then check that the app is open in front: the screen does not dim while Glow is open.</p>

      <h3>What is the difference between the mirrored image and the true view?</h3>
      <p>The mirror button switches between the two. The mirrored image is what you see in a mirror. The true view is how others see you.</p>
    </main>""",
    "fr": f"""    <main class="doc">
      <h1>Support</h1>
      <p class="updated">Une question, un problème ? Écrivez-nous.</p>
      <div class="summary">Contact : <a href="mailto:{MAIL}">{MAIL}</a><br>Si possible, indiquez le modèle de votre iPhone ou iPad et sa version d’iOS.</div>

      <h2>Questions fréquentes</h2>

      <h3>L’accès à la caméra a été refusé, que faire ?</h3>
      <p>Ouvrez Réglages iOS &gt; Glow &gt; Caméra et activez l’autorisation, puis revenez dans l’app. La caméra sert uniquement à afficher le miroir : rien n’est enregistré ni envoyé.</p>

      <h3>La lumière n’est pas assez forte</h3>
      <p>Vérifiez que la lumière est allumée : la luminosité de l’écran ne passe au maximum que tant qu’elle l’est. Vérifiez aussi que l’app est bien au premier plan : l’écran ne s’assombrit pas tant que Glow est ouverte.</p>

      <h3>Quelle différence entre l’image en miroir et la vue réelle ?</h3>
      <p>Le bouton miroir bascule entre les deux. L’image en miroir est celle que vous voyez dans un miroir. La vue réelle est celle que les autres voient de vous.</p>
    </main>""",
}

LEGAL = {
    "en": f"""    <main class="doc">
      <h1>Legal notice</h1>
      <h2>Publisher</h2>
      <p>TecKnologikS<br>Contact: <a href="mailto:{MAIL}">{MAIL}</a></p>
      <p>Publication director: TecKnologikS</p>
      <h2>Website hosting</h2>
      <p>GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States — <a href="https://github.com">github.com</a>.</p>
      <h2>Intellectual property</h2>
      <p>The texts, visuals and code of Glow are the property of the publisher.</p>
      <p>App Store, iPhone and iPad are trademarks of Apple Inc. Glow is neither affiliated with nor endorsed by Apple.</p>
      <h2>Personal data</h2>
      <p>See the <a href="privacy.html">privacy policy</a>. This website sets no cookies.</p>
    </main>""",
    "fr": f"""    <main class="doc">
      <h1>Mentions légales</h1>
      <h2>Éditeur</h2>
      <p>TecKnologikS<br>Contact : <a href="mailto:{MAIL}">{MAIL}</a></p>
      <p>Directeur de la publication : TecKnologikS</p>
      <h2>Hébergement du site</h2>
      <p>GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis — <a href="https://github.com">github.com</a>.</p>
      <h2>Propriété intellectuelle</h2>
      <p>Les textes, visuels et le code de Glow sont la propriété de l’éditeur.</p>
      <p>App Store, iPhone et iPad sont des marques d’Apple Inc. Glow n’est ni affilié à Apple ni approuvé par elle.</p>
      <h2>Données personnelles</h2>
      <p>Voir la <a href="confidentialite.html">politique de confidentialité</a>. Ce site ne dépose aucun cookie.</p>
    </main>""",
}

META = {
    "home": {"en": ("Glow — makeup mirror light", "Glow turns your iPhone or iPad into a makeup mirror lit by the screen. Adjustable white from 2700 K to 6500 K. Free, no ads, no account."),
             "fr": ("Glow – Miroir lumineux", "Glow transforme votre iPhone ou iPad en miroir lumineux éclairé par l’écran. Blanc réglable de 2700 K à 6500 K. Gratuit, sans pub, sans compte.")},
    "privacy": {"en": ("Privacy policy — Glow", "Glow collects no data: the camera image is only displayed live on your device."),
                "fr": ("Politique de confidentialité — Glow", "Glow ne collecte aucune donnée : l’image de la caméra est seulement affichée en direct sur votre appareil.")},
    "support": {"en": ("Support — Glow", "Contact and frequently asked questions."),
                "fr": ("Support — Glow", "Contact et questions fréquentes.")},
    "legal": {"en": ("Legal notice — Glow", "Publisher and hosting of the Glow website."),
              "fr": ("Mentions légales — Glow", "Éditeur et hébergeur du site de Glow.")},
}

BODIES = {"home": HOME, "privacy": PRIVACY, "support": SUPPORT, "legal": LEGAL}

(OUT / "fr").mkdir(parents=True, exist_ok=True)
for lang in ("en", "fr"):
    for page, bodies in BODIES.items():
        title, desc = META[page][lang]
        path = OUT / PAGES[lang][page] if lang == "en" else OUT / "fr" / PAGES[lang][page]
        path.write_text(render(lang, page, title, desc, bodies[lang]), encoding="utf-8")
        print("wrote", path.relative_to(OUT))
