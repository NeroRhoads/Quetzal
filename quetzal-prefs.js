// ---------------------------------------------------------------------------
// Quetzal: ajustes de privacidad del motor (se agregan a los de GeckoView)
// ---------------------------------------------------------------------------

// WebRTC: no mostrar tu IP local a las páginas
pref("media.peerconnection.ice.default_address_only", true);

// No precargar páginas ni resolver dominios por adelantado
pref("network.prefetch-next", false);
pref("network.dns.disablePrefetch", true);
pref("network.predictor.enabled", false);
pref("network.http.speculative-parallel-limit", 0);

// Quitar parámetros de rastreo de los enlaces (utm_, fbclid, etc.)
pref("privacy.query_stripping.enabled", true);
pref("privacy.query_stripping.enabled.pbmode", true);

// Avisar a las páginas que no vendan ni compartan tus datos (GPC)
pref("privacy.globalprivacycontrol.enabled", true);

// Enviar menos información a otros sitios al seguir un enlace
pref("network.http.referer.XOriginTrimmingPolicy", 2);

// Bloquear pings de rastreo en enlaces
pref("browser.send_pings", false);

// Sin medición de anuncios "privada" de Mozilla
pref("dom.private-attribution.submission.enabled", false);

// Protección contra huellas digitales del navegador
pref("privacy.fingerprintingProtection", true);
pref("privacy.fingerprintingProtection.pbmode", true);
