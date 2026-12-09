#!/usr/bin/env python3
# Quetzal: aplica los cambios propios al codigo de Firefox para Android.
# Uso: python3 preparar.py <carpeta-firefox> <carpeta-quetzal>
# Si un cambio no encuentra su lugar, el script falla y dice cual (asi nunca sale un APK a medias).

FORMAS_QUETZAL = [
    ("#7A4A24", "M30,70.5 L86,64.5 L86.5,68 L30.5,74 Z"),
    ("#0F6B3A", "M57,63 C50,75 40,85 24,93 C40,90 53,80 61,67 Z"),
    ("#16A34A", "M60,65 C56,79 48,91 35,100 C50,94 59,82 64,67 Z"),
    ("#16A34A", "M52,41 C48,52 52,64 61,67 C70,65 73,53 70,42 C66,36 56,35 52,41 Z"),
    ("#D7263D", "M66,46 C72,52 71,62 63,67 C62,59 63,52 66,46 Z"),
    ("#0F6B3A", "M54,44 C49,52 51,62 58,66 C59,57 58,50 54,44 Z"),
    ("#16A34A", "M62,27 C68,27 72,32 72,38 C72,44 67,47 62,47 C56,47 52,43 52,37 C52,31 56,27 62,27 Z"),
    ("#16A34A", "M55,31 C55,23 61,20 68,23 C63,24 61,26 61,29 Z"),
    ("#F5B700", "M71,35.5 L79,39 L71,42 Z"),
    ("#111111", "M64,34 A2.2,2.2 0 1 1 64,38.4 A2.2,2.2 0 1 1 64,34 Z"),
    ("#FFFFFF", "M64.8,34.6 A0.7,0.7 0 1 1 64.8,36 A0.7,0.7 0 1 1 64.8,34.6 Z"),
]
FONDO = "#0B2545"
TEXTO_QUETZAL = "M20.2 33.1 17 28.8Q15.6 29.1 14.2 29.1Q10.6 29.1 7.6 27.4Q4.7 25.7 2.9 22.8Q1.2 19.8 1.2 16.1Q1.2 12.4 2.9 9.4Q4.7 6.5 7.6 4.8Q10.6 3.2 14.2 3.2Q17.7 3.2 20.7 4.8Q23.7 6.5 25.4 9.4Q27.1 12.4 27.1 16.1Q27.1 19.3 25.8 22Q24.5 24.7 22.1 26.5L27.7 33.1ZM14.2 23.4Q17.2 23.4 19 21.4Q20.8 19.4 20.8 16.1Q20.8 12.7 19 10.7Q17.2 8.7 14.2 8.7Q11.1 8.7 9.3 10.7Q7.5 12.7 7.5 16.1Q7.5 19.4 9.3 21.4Q11.1 23.4 14.2 23.4ZM50.4 8.7V28.8H44.3V26.1Q43.3 27.4 41.7 28.2Q40.1 29 38.2 29Q35.9 29 34.1 28Q32.4 27 31.4 25Q30.4 23.1 30.4 20.4V8.7H36.5V19.6Q36.5 21.6 37.6 22.8Q38.6 23.9 40.4 23.9Q42.2 23.9 43.2 22.8Q44.3 21.6 44.3 19.6V8.7ZM73.7 20.2H59.8Q59.9 22.1 61 23.1Q62 24.1 63.6 24.1Q65.9 24.1 66.8 22.1H73.3Q72.8 24.1 71.5 25.7Q70.2 27.3 68.2 28.2Q66.2 29.1 63.8 29.1Q60.8 29.1 58.5 27.8Q56.2 26.6 54.9 24.2Q53.6 21.9 53.6 18.8Q53.6 15.6 54.9 13.3Q56.2 10.9 58.5 9.7Q60.8 8.4 63.8 8.4Q66.7 8.4 69 9.6Q71.2 10.9 72.5 13.1Q73.8 15.4 73.8 18.4Q73.8 19.3 73.7 20.2ZM67.5 16.8Q67.5 15.2 66.4 14.3Q65.3 13.4 63.7 13.4Q62.2 13.4 61.1 14.3Q60 15.2 59.8 16.8ZM88.2 23.6V28.8H85.1Q81.8 28.8 79.9 27.2Q78 25.5 78 21.8V13.8H75.6V8.7H78V3.8H84.2V8.7H88.2V13.8H84.2V21.9Q84.2 22.8 84.6 23.2Q85 23.6 86 23.6ZM97.4 23.7H106.1V28.8H90.5V23.9L98.9 13.8H90.6V8.7H105.9V13.6ZM117.1 8.4Q119.3 8.4 120.9 9.3Q122.5 10.2 123.3 11.6V8.7H129.5V28.8H123.3V26Q122.4 27.4 120.8 28.2Q119.2 29.1 117.1 29.1Q114.7 29.1 112.6 27.8Q110.6 26.5 109.5 24.2Q108.3 21.8 108.3 18.7Q108.3 15.6 109.5 13.3Q110.6 10.9 112.6 9.7Q114.7 8.4 117.1 8.4ZM118.9 13.8Q117.1 13.8 115.8 15.1Q114.6 16.4 114.6 18.7Q114.6 21 115.8 22.4Q117.1 23.7 118.9 23.7Q120.8 23.7 122.1 22.4Q123.3 21.1 123.3 18.8Q123.3 16.5 122.1 15.1Q120.8 13.8 118.9 13.8ZM140.1 2.2V28.8H134V2.2Z"
TEXTO_ANCHO = 142.3


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------
import os
import re
import sys
import glob

FF = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "firefox")
QZ = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(__file__))
FENIX = os.path.join(FF, "mobile/android/fenix/app")
errores = []


def leer(ruta):
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def escribir(ruta, texto):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto)


def cambiar(ruta, patron, nuevo, veces=1, desc=""):
    """Reemplaza un patron (regex) y exige que aparezca exactamente `veces` veces."""
    texto = leer(ruta)
    hallados = len(re.findall(patron, texto, flags=re.M))
    if hallados != veces:
        errores.append(f"{desc}: se esperaban {veces} coincidencias y hubo {hallados} en {ruta}")
        return
    escribir(ruta, re.sub(patron, nuevo, texto, flags=re.M))
    print(f"  OK  {desc}")


# ---------------------------------------------------------------------------
# 1. Nombre, ID del paquete y esquema de enlaces
# ---------------------------------------------------------------------------
print("1. Nombre e ID")
gradle = os.path.join(FENIX, "build.gradle")
cambiar(gradle, r'applicationId "org\.mozilla"', 'applicationId "gonzalo"', desc="applicationId base")
cambiar(gradle, r'applicationIdSuffix "\.firefox"\n', 'applicationIdSuffix ".quetzal"\n', desc="sufijo release -> gonzalo.quetzal")
cambiar(gradle, r'def deepLinkSchemeValue = "fenix"\n', 'def deepLinkSchemeValue = "quetzal"\n', desc="esquema de enlaces")
cambiar(gradle, r'"org\.mozilla\.firefox\.sharedID"', '"gonzalo.quetzal.sharedID"', veces=2, desc="sharedUserId")
cambiar(os.path.join(FENIX, "src/release/res/values/static_strings.xml"),
        r'(<string name="app_name"[^>]*>)Firefox(</string>)', r'\1Quetzal\2', desc="nombre de la app")

# ---------------------------------------------------------------------------
# 2. Ajustes por defecto (privacidad)
# ---------------------------------------------------------------------------
print("2. Ajustes por defecto")
st = os.path.join(FENIX, "src/main/java/org/mozilla/fenix/utils/Settings.kt")
cambiar(st, r'(R\.string\.pref_key_telemetry\),\s*default = )true,', r'\1false,', desc="telemetria apagada")
cambiar(st, r'(R\.string\.pref_key_enable_contile\),\s*default = )true,', r'\1false,', desc="accesos patrocinados apagados")
cambiar(st, r'defaultValue = \{ homescreenSections\[HomeScreenSection\.POCKET\] == true \},',
        'defaultValue = { false },', desc="historias de Pocket apagadas")
cambiar(st, r'defaultValue = \{ homescreenSections\[HomeScreenSection\.POCKET_SPONSORED_STORIES\] == true \},',
        'defaultValue = { false },', desc="historias patrocinadas apagadas")
cambiar(st, r'(R\.string\.pref_key_show_sponsored_suggestions\),\s*defaultValue = )\{ enableFxSuggest \},',
        r'\1{ false },', desc="sugerencias patrocinadas apagadas")
cambiar(st, r'(R\.string\.pref_key_https_only\),\s*default = )false,', r'\1true,', desc="solo HTTPS encendido")

# ---------------------------------------------------------------------------
# 3. uBlock Origin: se instala solo la primera vez que abre Quetzal
# ---------------------------------------------------------------------------
print("3. uBlock Origin")
app = os.path.join(FENIX, "src/main/java/org/mozilla/fenix/FenixApplication.kt")
cambiar(app,
        r'(\n(\s*)subscribeForNewAddonsIfNeeded\(components\.supportedAddonsChecker, extensions\)\n)',
        r'\1\2quetzalInstalarUBlock(extensions)\n', desc="llamada al instalar uBlock")
FUNCION_UBO = '''
    // Quetzal: instala uBlock Origin una sola vez. Si el usuario lo quita, no se vuelve a instalar.
    private fun quetzalInstalarUBlock(extensions: List<WebExtension>) {
        val prefs = getSharedPreferences("quetzal", android.content.Context.MODE_PRIVATE)
        if (prefs.getBoolean("ubo_listo", false)) return
        if (extensions.any { it.id == "uBlock0@raymondhill.net" }) {
            prefs.edit().putBoolean("ubo_listo", true).apply()
            return
        }
        android.os.Handler(android.os.Looper.getMainLooper()).post {
            components.addonManager.installAddon(
                url = "https://addons.mozilla.org/firefox/downloads/latest/uBlock0@raymondhill.net/latest.xpi",
                installationMethod = mozilla.components.concept.engine.webextension.InstallationMethod.MANAGER,
                onSuccess = { prefs.edit().putBoolean("ubo_listo", true).apply() },
                onError = { e -> logger.error("Quetzal: no se pudo instalar uBlock Origin", e) },
            )
        }
    }

'''
cambiar(app, r'(\n    @VisibleForTesting\n    internal fun subscribeForNewAddonsIfNeeded\()',
        lambda m: "\n" + FUNCION_UBO + m.group(1).lstrip("\n"), desc="funcion que instala uBlock")

# ---------------------------------------------------------------------------
# 4. Ajustes del motor (Gecko)
# ---------------------------------------------------------------------------
print("4. Ajustes del motor")
prefs_gv = os.path.join(FF, "mobile/android/app/geckoview-prefs.js")
if not os.path.exists(prefs_gv):
    errores.append(f"No existe {prefs_gv}")
else:
    extra = leer(os.path.join(QZ, "quetzal-prefs.js"))
    escribir(prefs_gv, leer(prefs_gv).rstrip("\n") + "\n\n" + extra)
    print("  OK  quetzal-prefs.js agregado")

# ---------------------------------------------------------------------------
# 5. Icono y logotipos (sin marcas de Mozilla)
# ---------------------------------------------------------------------------
print("5. Icono y logotipos")
CAB = '<?xml version="1.0" encoding="utf-8"?>\n<!-- Quetzal -->\n'


def caminos(color_unico=None, sangria="        "):
    out = []
    for color, d in FORMAS_QUETZAL:
        if color_unico and color in ("#111111", "#FFFFFF", "#F5B700"):
            continue  # en el icono monocromo solo va la silueta
        out.append(f'{sangria}<path android:fillColor="{color_unico or color}" android:pathData="{d}"/>')
    return "\n".join(out)


def vector(ancho, alto, vw, vh, cuerpo):
    return (CAB + '<vector xmlns:android="http://schemas.android.com/apk/res/android"\n'
            f'    android:width="{ancho}dp" android:height="{alto}dp"\n'
            f'    android:viewportWidth="{vw}" android:viewportHeight="{vh}">\n{cuerpo}\n</vector>\n')


AJUSTE = '<group android:translateX="-4" android:translateY="1">'
primer_plano = vector(108, 108, 108, 108, f"    {AJUSTE}\n{caminos()}\n    </group>")
monocromo = vector(108, 108, 108, 108, f"    {AJUSTE}\n{caminos('#000000')}\n    </group>")
insignia = (f'    <path android:fillColor="{FONDO}" android:pathData="M54,0 A54,54 0 1 1 54,108 A54,54 0 1 1 54,0 Z"/>\n'
            f"    {AJUSTE}\n{caminos()}\n    </group>")
logo = vector(40, 40, 108, 108, insignia)


def texto(color):
    return vector(round(TEXTO_ANCHO), 36, TEXTO_ANCHO, 36,
                  f'    <path android:fillColor="{color}" android:pathData="{TEXTO_QUETZAL}"/>')


def logo_y_texto(color):
    ancho = 48 + TEXTO_ANCHO
    cuerpo = (f'    <group android:scaleX="{40/108:.5f}" android:scaleY="{40/108:.5f}">\n{insignia}\n    </group>\n'
              f'    <group android:translateX="48" android:translateY="2" android:scaleX="1.0" android:scaleY="1.0">\n'
              f'        <path android:fillColor="{color}" android:pathData="{TEXTO_QUETZAL}"/>\n    </group>')
    return vector(round(ancho), 40, round(48 + TEXTO_ANCHO, 1), 40, cuerpo)


res_main = os.path.join(FENIX, "src/main/res")
res_rel = os.path.join(FENIX, "src/release/res")
# Quitar imagenes con el logotipo de Firefox
nombres = ["ic_logo_wordmark_normal", "ic_logo_wordmark_private", "ic_wordmark_logo",
           "ic_wordmark_text_normal", "ic_wordmark_text_private"]
for base in (res_main, res_rel):
    for n in nombres:
        for f in glob.glob(os.path.join(base, "drawable*", n + ".webp")):
            os.remove(f)
for n in ("ic_wordmark_text_normal", "ic_wordmark_text_private"):
    f = os.path.join(res_main, "drawable-nodpi", n + ".xml")
    if os.path.exists(f):
        os.remove(f)
for f in glob.glob(os.path.join(res_rel, "mipmap-*", "ic_launcher*.webp")):
    os.remove(f)

OSCURO, CLARO = "#20123A", "#FBFBFE"
escribir(os.path.join(res_rel, "drawable/ic_launcher_foreground.xml"), primer_plano)
escribir(os.path.join(res_rel, "drawable/ic_launcher_monochrome.xml"), monocromo)
cambiar(os.path.join(res_rel, "values/colors.xml"),
        r'(<color name="ic_launcher_background">)[^<]*(</color>)', r'\1' + FONDO + r'\2', desc="color de fondo del icono")
escribir(os.path.join(res_main, "drawable/ic_wordmark_logo.xml"), logo)
escribir(os.path.join(res_main, "drawable/ic_wordmark_text_normal.xml"), texto(OSCURO))
escribir(os.path.join(res_main, "drawable/ic_wordmark_text_private.xml"), texto(CLARO))
escribir(os.path.join(res_main, "drawable/ic_logo_wordmark_normal.xml"), logo_y_texto(OSCURO))
escribir(os.path.join(res_main, "drawable/ic_logo_wordmark_private.xml"), logo_y_texto(CLARO))
print("  OK  icono y logotipos escritos")

# ---------------------------------------------------------------------------
if errores:
    print("\nFALLARON estos cambios (el codigo de Firefox cambio y hay que ajustar preparar.py):")
    for e in errores:
        print("  - " + e)
    sys.exit(1)
print("\nTodos los cambios de Quetzal se aplicaron.")
