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

ANTIFAZ = {
 "mozac_ic_private_mode_24": "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<!-- Quetzal: antifaz con plumas de quetzal (reemplaza el antifaz con orejas de zorro) -->\n<vector xmlns:android=\"http://schemas.android.com/apk/res/android\"\n    android:width=\"24dp\" android:height=\"24dp\"\n    android:viewportWidth=\"24\" android:viewportHeight=\"24\">\n    <path android:fillColor=\"#00000000\" android:strokeColor=\"@color/mozac_ui_icons_fill\" android:strokeWidth=\"1.6\" android:strokeLineJoin=\"round\" android:pathData=\"M 2.2,12.6 C 2.2,10.6 4,9.7 6.4,9.9 C 8.9,10.1 10.5,11.3 12,11.3 C 13.5,11.3 15.1,10.1 17.6,9.9 C 20,9.7 21.8,10.6 21.8,12.6 C 21.8,15.8 19.8,18.7 16.9,18.7 C 14.8,18.7 13.6,16.9 12,16.9 C 10.4,16.9 9.2,18.7 7.1,18.7 C 4.2,18.7 2.2,15.8 2.2,12.6 Z\"/>\n    <path android:fillColor=\"@color/mozac_ui_icons_fill\" android:fillType=\"evenOdd\" android:pathData=\"M 4.7,13.8 A 2.5,1.5 0 1,0 9.7,13.8 A 2.5,1.5 0 1,0 4.7,13.8 Z M 14.3,13.8 A 2.5,1.5 0 0,0 19.3,13.8 A 2.5,1.5 0 0,0 14.3,13.8 Z M 11.4,10.9 C 10.6,8.7 11.3,6.2 13.5,4.7 C 13.1,6.8 13.2,8.8 12.7,10.9 Z M 12.9,10.8 C 13.2,9 14.6,7.5 16.6,7 C 15.6,8.2 14.7,9.5 14.3,10.7 Z\"/>\n</vector>\n",
 "mozac_ic_private_mode_circle_fill_20": "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<!-- Quetzal: antifaz con plumas de quetzal (reemplaza el antifaz con orejas de zorro) -->\n<vector xmlns:android=\"http://schemas.android.com/apk/res/android\"\n    android:width=\"20dp\" android:height=\"20dp\"\n    android:viewportWidth=\"20\" android:viewportHeight=\"20\">\n    <path android:fillColor=\"@color/mozac_ui_icons_fill\" android:pathData=\"M10,18C5.589,18 2,14.411 2,10C2,5.589 5.589,2 10,2C14.411,2 18,5.589 18,10C18,14.411 14.411,18 10,18Z\"/>\n    <path android:fillColor=\"#ffffff\" android:fillType=\"evenOdd\" android:pathData=\"M 4.56,10.7395918367 C 4.56,9.6293877551 5.55918367347,9.12979591837 6.89142857143,9.24081632653 C 8.27918367347,9.35183673469 9.16734693878,10.0179591837 10,10.0179591837 C 10.8326530612,10.0179591837 11.7208163265,9.35183673469 13.1085714286,9.24081632653 C 14.4408163265,9.12979591837 15.44,9.6293877551 15.44,10.7395918367 C 15.44,12.5159183673 14.3297959184,14.1257142857 12.72,14.1257142857 C 11.5542857143,14.1257142857 10.8881632653,13.1265306122 10,13.1265306122 C 9.11183673469,13.1265306122 8.44571428571,14.1257142857 7.28,14.1257142857 C 5.67020408163,14.1257142857 4.56,12.5159183673 4.56,10.7395918367 Z M 5.94775510204,11.4057142857 A 1.38776,0.832653 0 1,0 8.72326530612,11.4057142857 A 1.38776,0.832653 0 1,0 5.94775510204,11.4057142857 Z M 11.2767346939,11.4057142857 A 1.38776,0.832653 0 0,0 14.052244898,11.4057142857 A 1.38776,0.832653 0 0,0 11.2767346939,11.4057142857 Z M 9.66693877551,9.79591836735 C 9.22285714286,8.57469387755 9.61142857143,7.18693877551 10.8326530612,6.35428571429 C 10.6106122449,7.52 10.666122449,8.63020408163 10.3885714286,9.79591836735 Z M 10.4995918367,9.74040816327 C 10.666122449,8.7412244898 11.4432653061,7.90857142857 12.5534693878,7.63102040816 C 11.9983673469,8.29714285714 11.4987755102,9.0187755102 11.2767346939,9.68489795918 Z\"/>\n</vector>\n",
 "mozac_ic_private_mode_circle_fill_24": "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<!-- Quetzal: antifaz con plumas de quetzal (reemplaza el antifaz con orejas de zorro) -->\n<vector xmlns:android=\"http://schemas.android.com/apk/res/android\"\n    android:width=\"24dp\" android:height=\"24dp\"\n    android:viewportWidth=\"24\" android:viewportHeight=\"24\">\n    <path android:fillColor=\"@color/mozac_ui_icons_fill\" android:fillType=\"evenOdd\" android:pathData=\"M12,2 A10,10 0 1,1 12,22 A10,10 0 1,1 12,2 Z M 5.2,12.9244897959 C 5.2,11.5367346939 6.44897959184,10.912244898 8.11428571429,11.0510204082 C 9.84897959184,11.1897959184 10.9591836735,12.0224489796 12,12.0224489796 C 13.0408163265,12.0224489796 14.1510204082,11.1897959184 15.8857142857,11.0510204082 C 17.5510204082,10.912244898 18.8,11.5367346939 18.8,12.9244897959 C 18.8,15.1448979592 17.412244898,17.1571428571 15.4,17.1571428571 C 13.9428571429,17.1571428571 13.1102040816,15.9081632653 12,15.9081632653 C 10.8897959184,15.9081632653 10.0571428571,17.1571428571 8.6,17.1571428571 C 6.58775510204,17.1571428571 5.2,15.1448979592 5.2,12.9244897959 Z M 11.5836734694,11.7448979592 C 11.0285714286,10.2183673469 11.5142857143,8.48367346939 13.0408163265,7.44285714286 C 12.7632653061,8.9 12.8326530612,10.287755102 12.4857142857,11.7448979592 Z M 12.6244897959,11.6755102041 C 12.8326530612,10.4265306122 13.8040816327,9.38571428571 15.1918367347,9.0387755102 C 14.4979591837,9.87142857143 13.8734693878,10.7734693878 13.5959183673,11.606122449 Z\"/>\n    <path android:fillColor=\"@color/mozac_ui_icons_fill\" android:fillType=\"evenOdd\" android:pathData=\"M 6.93469387755,13.7571428571 A 1.73469,1.04082 0 1,0 10.4040816327,13.7571428571 A 1.73469,1.04082 0 1,0 6.93469387755,13.7571428571 Z M 13.5959183673,13.7571428571 A 1.73469,1.04082 0 0,0 17.0653061224,13.7571428571 A 1.73469,1.04082 0 0,0 13.5959183673,13.7571428571 Z\"/>\n</vector>\n",
 "mozac_ic_private_mode_circle_fill_48": "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<!-- Quetzal: antifaz con plumas de quetzal (reemplaza el antifaz con orejas de zorro) -->\n<vector xmlns:android=\"http://schemas.android.com/apk/res/android\"\n    android:width=\"48dp\" android:height=\"48dp\"\n    android:viewportWidth=\"48\" android:viewportHeight=\"48\">\n    <path android:fillColor=\"@color/mozac_ic_private_mode_circle_fill_48_background_color\" android:pathData=\"M24,24m-20,0a20,20 0,1 1,40 0a20,20 0,1 1,-40 0\"/>\n    <path android:fillColor=\"@color/mozac_ic_private_mode_circle_fill_48_icon_color\" android:fillType=\"evenOdd\" android:pathData=\"M 10.4,25.8489795918 C 10.4,23.0734693878 12.8979591837,21.8244897959 16.2285714286,22.1020408163 C 19.6979591837,22.3795918367 21.9183673469,24.0448979592 24,24.0448979592 C 26.0816326531,24.0448979592 28.3020408163,22.3795918367 31.7714285714,22.1020408163 C 35.1020408163,21.8244897959 37.6,23.0734693878 37.6,25.8489795918 C 37.6,30.2897959184 34.8244897959,34.3142857143 30.8,34.3142857143 C 27.8857142857,34.3142857143 26.2204081633,31.8163265306 24,31.8163265306 C 21.7795918367,31.8163265306 20.1142857143,34.3142857143 17.2,34.3142857143 C 13.1755102041,34.3142857143 10.4,30.2897959184 10.4,25.8489795918 Z M 13.8693877551,27.5142857143 A 3.46939,2.08163 0 1,0 20.8081632653,27.5142857143 A 3.46939,2.08163 0 1,0 13.8693877551,27.5142857143 Z M 27.1918367347,27.5142857143 A 3.46939,2.08163 0 0,0 34.1306122449,27.5142857143 A 3.46939,2.08163 0 0,0 27.1918367347,27.5142857143 Z M 23.1673469388,23.4897959184 C 22.0571428571,20.4367346939 23.0285714286,16.9673469388 26.0816326531,14.8857142857 C 25.5265306122,17.8 25.6653061224,20.5755102041 24.9714285714,23.4897959184 Z M 25.2489795918,23.3510204082 C 25.6653061224,20.8530612245 27.6081632653,18.7714285714 30.3836734694,18.0775510204 C 28.9959183673,19.7428571429 27.7469387755,21.5469387755 27.1918367347,23.212244898 Z\"/>\n</vector>\n",
 "mozac_ic_private_mode_circle_fill_72": "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<!-- Quetzal: antifaz con plumas de quetzal (reemplaza el antifaz con orejas de zorro) -->\n<vector xmlns:android=\"http://schemas.android.com/apk/res/android\"\n    android:width=\"72dp\" android:height=\"72dp\"\n    android:viewportWidth=\"72\" android:viewportHeight=\"72\">\n    <path android:fillColor=\"@color/mozac_ic_private_mode_circle_fill_72_background_color\" android:pathData=\"M36,36m-36,0a36,36 0,1 1,72 0a36,36 0,1 1,-72 0\"/>\n    <path android:fillColor=\"@color/mozac_ic_private_mode_circle_fill_72_icon_color\" android:fillType=\"evenOdd\" android:pathData=\"M 11.52,39.3281632653 C 11.52,34.332244898 16.0163265306,32.0840816327 22.0114285714,32.5836734694 C 28.2563265306,33.0832653061 32.2530612245,36.0808163265 36,36.0808163265 C 39.7469387755,36.0808163265 43.7436734694,33.0832653061 49.9885714286,32.5836734694 C 55.9836734694,32.0840816327 60.48,34.332244898 60.48,39.3281632653 C 60.48,47.3216326531 55.4840816327,54.5657142857 48.24,54.5657142857 C 42.9942857143,54.5657142857 39.9967346939,50.0693877551 36,50.0693877551 C 32.0032653061,50.0693877551 29.0057142857,54.5657142857 23.76,54.5657142857 C 16.5159183673,54.5657142857 11.52,47.3216326531 11.52,39.3281632653 Z M 17.7648979592,42.3257142857 A 6.2449,3.74694 0 1,0 30.2546938776,42.3257142857 A 6.2449,3.74694 0 1,0 17.7648979592,42.3257142857 Z M 41.7453061224,42.3257142857 A 6.2449,3.74694 0 0,0 54.2351020408,42.3257142857 A 6.2449,3.74694 0 0,0 41.7453061224,42.3257142857 Z M 34.5012244898,35.0816326531 C 32.5028571429,29.586122449 34.2514285714,23.3412244898 39.7469387755,19.5942857143 C 38.747755102,24.84 38.9975510204,29.8359183673 37.7485714286,35.0816326531 Z M 38.2481632653,34.8318367347 C 38.9975510204,30.3355102041 42.4946938776,26.5885714286 47.4906122449,25.3395918367 C 44.9926530612,28.3371428571 42.7444897959,31.5844897959 41.7453061224,34.5820408163 Z\"/>\n</vector>\n",
 "mozac_ic_private_mode_circle_fill_multicolor_20": "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<!-- Quetzal: antifaz con plumas de quetzal (reemplaza el antifaz con orejas de zorro) -->\n<vector xmlns:android=\"http://schemas.android.com/apk/res/android\"\n    android:width=\"16dp\" android:height=\"16dp\"\n    android:viewportWidth=\"16\" android:viewportHeight=\"16\">\n    <path android:fillColor=\"@color/mozac_ic_private_mode_circle_fill\" android:pathData=\"M8,16C12.418,16 16,12.418 16,8C16,3.582 12.418,0 8,0C3.582,0 0,3.582 0,8C0,12.418 3.582,16 8,16Z\"/>\n    <path android:fillColor=\"@color/mozac_ic_private_mode_mask_fill\" android:fillType=\"evenOdd\" android:pathData=\"M 2.56,8.73959183673 C 2.56,7.6293877551 3.55918367347,7.12979591837 4.89142857143,7.24081632653 C 6.27918367347,7.35183673469 7.16734693878,8.01795918367 8,8.01795918367 C 8.83265306122,8.01795918367 9.72081632653,7.35183673469 11.1085714286,7.24081632653 C 12.4408163265,7.12979591837 13.44,7.6293877551 13.44,8.73959183673 C 13.44,10.5159183673 12.3297959184,12.1257142857 10.72,12.1257142857 C 9.55428571429,12.1257142857 8.88816326531,11.1265306122 8,11.1265306122 C 7.11183673469,11.1265306122 6.44571428571,12.1257142857 5.28,12.1257142857 C 3.67020408163,12.1257142857 2.56,10.5159183673 2.56,8.73959183673 Z M 3.94775510204,9.40571428571 A 1.38776,0.832653 0 1,0 6.72326530612,9.40571428571 A 1.38776,0.832653 0 1,0 3.94775510204,9.40571428571 Z M 9.27673469388,9.40571428571 A 1.38776,0.832653 0 0,0 12.052244898,9.40571428571 A 1.38776,0.832653 0 0,0 9.27673469388,9.40571428571 Z M 7.66693877551,7.79591836735 C 7.22285714286,6.57469387755 7.61142857143,5.18693877551 8.83265306122,4.35428571429 C 8.6106122449,5.52 8.66612244898,6.63020408163 8.38857142857,7.79591836735 Z M 8.49959183673,7.74040816327 C 8.66612244898,6.7412244898 9.44326530612,5.90857142857 10.5534693878,5.63102040816 C 9.99836734694,6.29714285714 9.4987755102,7.0187755102 9.27673469388,7.68489795918 Z\"/>\n</vector>\n",
 "mozac_ic_private_mode_circle_fill_stroke_20": "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<!-- Quetzal: antifaz con plumas de quetzal (reemplaza el antifaz con orejas de zorro) -->\n<vector xmlns:android=\"http://schemas.android.com/apk/res/android\"\n    android:width=\"20dp\" android:height=\"20dp\"\n    android:viewportWidth=\"20\" android:viewportHeight=\"20\">\n    <path android:fillColor=\"@color/mozac_ic_private_mode_circle_fill\" android:pathData=\"M10,1.5C14.687,1.5 18.5,5.313 18.5,10C18.5,14.687 14.687,18.5 10,18.5C5.313,18.5 1.5,14.687 1.5,10C1.5,5.313 5.313,1.5 10,1.5Z\" android:strokeWidth=\"1\" android:strokeColor=\"@color/mozac_ic_private_mode_circle_stroke_fill\"/>\n    <path android:fillColor=\"@color/mozac_ic_private_mode_mask_fill\" android:fillType=\"evenOdd\" android:pathData=\"M 4.22,10.7858163265 C 4.22,9.6062244898 5.28163265306,9.07540816327 6.69714285714,9.19336734694 C 8.17163265306,9.31132653061 9.11530612245,10.0190816327 10,10.0190816327 C 10.8846938776,10.0190816327 11.8283673469,9.31132653061 13.3028571429,9.19336734694 C 14.7183673469,9.07540816327 15.78,9.6062244898 15.78,10.7858163265 C 15.78,12.6731632653 14.6004081633,14.3835714286 12.89,14.3835714286 C 11.6514285714,14.3835714286 10.9436734694,13.3219387755 10,13.3219387755 C 9.05632653061,13.3219387755 8.34857142857,14.3835714286 7.11,14.3835714286 C 5.39959183673,14.3835714286 4.22,12.6731632653 4.22,10.7858163265 Z M 5.69448979592,11.4935714286 A 1.47449,0.884694 0 1,0 8.64346938776,11.4935714286 A 1.47449,0.884694 0 1,0 5.69448979592,11.4935714286 Z M 11.3565306122,11.4935714286 A 1.47449,0.884694 0 0,0 14.3055102041,11.4935714286 A 1.47449,0.884694 0 0,0 11.3565306122,11.4935714286 Z M 9.64612244898,9.78316326531 C 9.17428571429,8.4856122449 9.58714285714,7.01112244898 10.8846938776,6.12642857143 C 10.6487755102,7.365 10.707755102,8.54459183673 10.4128571429,9.78316326531 Z M 10.5308163265,9.72418367347 C 10.707755102,8.66255102041 11.5334693878,7.77785714286 12.7130612245,7.48295918367 C 12.1232653061,8.19071428571 11.5924489796,8.95744897959 11.3565306122,9.66520408163 Z\"/>\n</vector>\n",
 "mozac_ic_private_mode_fill_24": "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<!-- Quetzal: antifaz con plumas de quetzal (reemplaza el antifaz con orejas de zorro) -->\n<vector xmlns:android=\"http://schemas.android.com/apk/res/android\"\n    android:width=\"24dp\" android:height=\"24dp\"\n    android:viewportWidth=\"24\" android:viewportHeight=\"24\">\n    <path android:fillColor=\"@color/mozac_ui_icons_fill\" android:fillType=\"evenOdd\" android:pathData=\"M 2.2,12.6 C 2.2,10.6 4,9.7 6.4,9.9 C 8.9,10.1 10.5,11.3 12,11.3 C 13.5,11.3 15.1,10.1 17.6,9.9 C 20,9.7 21.8,10.6 21.8,12.6 C 21.8,15.8 19.8,18.7 16.9,18.7 C 14.8,18.7 13.6,16.9 12,16.9 C 10.4,16.9 9.2,18.7 7.1,18.7 C 4.2,18.7 2.2,15.8 2.2,12.6 Z M 4.7,13.8 A 2.5,1.5 0 1,0 9.7,13.8 A 2.5,1.5 0 1,0 4.7,13.8 Z M 14.3,13.8 A 2.5,1.5 0 0,0 19.3,13.8 A 2.5,1.5 0 0,0 14.3,13.8 Z M 11.4,10.9 C 10.6,8.7 11.3,6.2 13.5,4.7 C 13.1,6.8 13.2,8.8 12.7,10.9 Z M 12.9,10.8 C 13.2,9 14.6,7.5 16.6,7 C 15.6,8.2 14.7,9.5 14.3,10.7 Z\"/>\n</vector>\n",
 "mozac_ic_private_mode_fill_72": "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<!-- Quetzal: antifaz con plumas de quetzal (reemplaza el antifaz con orejas de zorro) -->\n<vector xmlns:android=\"http://schemas.android.com/apk/res/android\"\n    android:width=\"72dp\" android:height=\"72dp\"\n    android:viewportWidth=\"72\" android:viewportHeight=\"72\">\n    <path android:fillColor=\"@color/mozac_ui_icons_fill\" android:fillType=\"evenOdd\" android:pathData=\"M 6.6,37.8 C 6.6,31.8 12,29.1 19.2,29.7 C 26.7,30.3 31.5,33.9 36,33.9 C 40.5,33.9 45.3,30.3 52.8,29.7 C 60,29.1 65.4,31.8 65.4,37.8 C 65.4,47.4 59.4,56.1 50.7,56.1 C 44.4,56.1 40.8,50.7 36,50.7 C 31.2,50.7 27.6,56.1 21.3,56.1 C 12.6,56.1 6.6,47.4 6.6,37.8 Z M 14.1,41.4 A 7.5,4.5 0 1,0 29.1,41.4 A 7.5,4.5 0 1,0 14.1,41.4 Z M 42.9,41.4 A 7.5,4.5 0 0,0 57.9,41.4 A 7.5,4.5 0 0,0 42.9,41.4 Z M 34.2,32.7 C 31.8,26.1 33.9,18.6 40.5,14.1 C 39.3,20.4 39.6,26.4 38.1,32.7 Z M 38.7,32.4 C 39.6,27 43.8,22.5 49.8,21 C 46.8,24.6 44.1,28.5 42.9,32.1 Z\"/>\n</vector>\n"
}

INSIGNIA_PNG = (
    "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"
)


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
# 6. Importar de Chrome (marcadores HTML o zip de Takeout, contraseñas CSV)
#    Firefox 162 ya trae estas funciones escondidas; aquí se encienden.
# ---------------------------------------------------------------------------
print("6. Importar de Chrome")
cambiar(st, r'default = \{ FxNimbus\.features\.importBookmarks\.value\(\)\.enabled \},',
        'default = { true },', desc="importar marcadores visible")
cambiar(st, r'get\(\) = FxNimbus\.features\.importPasswords\.value\(\)\.enabled \|\| overrideImportPasswordsEnabled',
        'get() = true', desc="importar contraseñas visible")

AC = os.path.join(FF, "mobile/android/android-components/components")
html_imp = os.path.join(AC, "lib/bookmarks-file/src/main/java/mozilla/components/lib/bookmarks/file/HtmlBookmarksFileImporter.kt")
cambiar(html_imp, r'override val mimeType = "text/html"', 'override val mimeType = "*/*"',
        desc="selector de archivos acepta .html y .zip")
cambiar(html_imp, r'requireNotNull\(context\.contentResolver\.openInputStream\(uri\)\)',
        'quetzalAbrirHtml(requireNotNull(context.contentResolver.openInputStream(uri)))',
        desc="leer el archivo de marcadores dentro del zip")
ABRIR_HTML = """

// Quetzal: acepta el archivo de marcadores suelto o el .zip de Google Takeout.
// Dentro del zip busca cualquier .html que sea un archivo de marcadores (Bookmarks.html,
// Marcadores.html, etc.), revisando su contenido y no su nombre, sin extraer nada.
internal fun quetzalAbrirHtml(original: InputStream): InputStream {
    val entrada = java.io.BufferedInputStream(original)
    entrada.mark(8)
    val firma = ByteArray(2)
    val leidos = entrada.read(firma)
    entrada.reset()
    if (leidos < 2 || firma[0] != 'P'.code.toByte() || firma[1] != 'K'.code.toByte()) {
        return entrada
    }
    java.util.zip.ZipInputStream(entrada).use { zip ->
        while (true) {
            val elemento = zip.nextEntry ?: break
            val nombre = elemento.name.lowercase()
            if (elemento.isDirectory || !(nombre.endsWith(".html") || nombre.endsWith(".htm"))) continue
            val datos = zip.readBytes()
            val inicio = String(datos, 0, minOf(datos.size, 4096), Charsets.UTF_8)
            if (inicio.contains("NETSCAPE-Bookmark-file", ignoreCase = true)) {
                return java.io.ByteArrayInputStream(datos)
            }
        }
    }
    throw java.io.FileNotFoundException("El zip no contiene un archivo de marcadores")
}
"""
escribir(html_imp, leer(html_imp).rstrip("\n") + "\n" + ABRIR_HTML)
print("  OK  funcion quetzalAbrirHtml agregada")

csv_imp = os.path.join(AC, "lib/passwords-file/src/main/java/mozilla/components/lib/passwords/file/CsvPasswordsFileImporter.kt")
cambiar(csv_imp, r'override val mimeType = "text/comma-separated-values"', 'override val mimeType = "*/*"',
        desc="selector de archivos acepta cualquier .csv")

# ---------------------------------------------------------------------------
# 7. uBlock Origin con listas de avisos de cookies (solo la primera vez;
#    despues puedes cambiar las listas y se respetan)
# ---------------------------------------------------------------------------
print("7. Listas de uBlock Origin")
ext_storage = os.path.join(FF, "toolkit/components/extensions/parent/ext-storage.js")
UBO_JS = """\\1            // Quetzal: listas iniciales de uBlock Origin (incluye avisos de cookies y español)
            if (
              extension.id == "uBlock0@raymondhill.net" &&
              !Services.prefs.getBoolPref("quetzal.ubo.configurado", false)
            ) {
              Services.prefs.setBoolPref("quetzal.ubo.configurado", true);
              return {
                toOverwrite: {
                  filterLists: [
                    "user-filters",
                    "ublock-filters",
                    "ublock-badware",
                    "ublock-privacy",
                    "ublock-unbreak",
                    "ublock-quick-fixes",
                    "easylist",
                    "easyprivacy",
                    "urlhaus-1",
                    "plowe-0",
                    "spa-0",
                    "fanboy-cookiemonster",
                    "ublock-cookies-easylist",
                  ],
                },
              };
            }
"""
cambiar(ext_storage,
        r'(managed: \{\n\s*async get\(keys\) \{\n\s*enforceNoTemporaryAddon\(extension\.id\);\n)',
        UBO_JS, desc="configuracion inicial de uBlock Origin")

# ---------------------------------------------------------------------------
# 8. Antifaz de navegacion privada propio (sin orejas de zorro, con plumas de quetzal)
# ---------------------------------------------------------------------------
print("8. Antifaz de navegacion privada")
ICONOS = os.path.join(AC, "ui/icons/src/main/res/drawable")
for nombre, xml in ANTIFAZ.items():
    ruta = os.path.join(ICONOS, nombre + ".xml")
    if not os.path.exists(ruta):
        errores.append(f"No existe el icono {ruta}")
        continue
    escribir(ruta, xml)
print(f"  OK  {len(ANTIFAZ)} iconos de antifaz reemplazados")

# ---------------------------------------------------------------------------
# 9. Bloqueo de pestanas privadas activado (una sola vez, si el telefono tiene bloqueo de pantalla)
# ---------------------------------------------------------------------------
print("9. Bloqueo de pestanas privadas")
cambiar(st, r'default = \{ FxNimbus\.features\.privateBrowsingLock\.value\(\)\.enabled \},',
        'default = { true },', desc="opcion de bloqueo siempre disponible")
cambiar(app, r'(\n(\s*)quetzalInstalarUBlock\(extensions\)\n)',
        r'\1\2quetzalBloqueoPrivadoInicial()\n', desc="llamada al bloqueo inicial")
FUNCION_PBM = """
    // Quetzal: activa una sola vez el bloqueo de pestanas privadas, solo si el telefono tiene bloqueo de pantalla.
    // Despues el usuario puede apagarlo en Ajustes y se respeta.
    private fun quetzalBloqueoPrivadoInicial() {
        val prefs = getSharedPreferences("quetzal", android.content.Context.MODE_PRIVATE)
        if (prefs.getBoolean("pbm_lock_listo", false)) return
        val keyguard = getSystemService(android.content.Context.KEYGUARD_SERVICE) as? android.app.KeyguardManager
        if (keyguard?.isDeviceSecure == true) {
            components.settings.privateBrowsingModeLocked = true
        }
        prefs.edit().putBoolean("pbm_lock_listo", true).apply()
    }
"""
cambiar(app, r'(\n    // Quetzal: instala uBlock Origin una sola vez)',
        lambda m: "\n" + FUNCION_PBM + m.group(1), desc="funcion de bloqueo inicial")

# ---------------------------------------------------------------------------
# 10. Ilustraciones del zorro (mascota "Kit") y logos de Firefox -> quetzal
#     Se conserva el nombre y el tamano de cada archivo para no romper pantallas.
# ---------------------------------------------------------------------------
print("10. Ilustraciones y logos")
DR = os.path.join(FENIX, "src/main/res")
INSIGNIA = [  # dibujos a color: se cambian por la insignia (circulo azul con el quetzal)
    "drawable/expressive_firefox", "drawable/fox_ai_on_state", "drawable/fox_exclamation_alert",
    "drawable/fox_expressive_face_tail", "drawable/ic_firefox", "drawable/ic_kit_heart",
    "drawable/ic_kit_plug_error", "drawable/ic_kit_shield_off_state", "drawable/ic_kit_shield_on_state",
    "drawable/ic_onboarding_welcome", "drawable/illustration_fox_box_inside_light", "drawable/kit_devices_sync",
    "drawable/kit_devices_sync_error", "drawable/kit_expressive_full", "drawable/kit_head_protection_blocker_banner",
    "drawable/kit_plug_error", "drawable/kit_search_error", "drawable/kit_sign_in_promo",
    "drawable/mozac_ic_kit_tab_groups", "drawable/mozac_ic_kit_tab_groups_list_view",
    "drawable/nova_onboarding_marketing", "drawable/nova_onboarding_notifications", "drawable/nova_onboarding_sync",
    "drawable/nova_onboarding_sync_qr", "drawable/nova_onboarding_tou", "drawable/nova_onboarding_tou_2",
    "drawable-nodpi/firefox_as_default_banner_illustration", "drawable/terms_of_use_hero",
    "drawable/microsurvey_success", "drawable/protection_panel_not_secure", "drawable/bookmarks_folder_illustration",
    "drawable/ic_kit_bookmarks_empty_state",
    AC + "/feature/protection-dashboard/src/main/res/drawable/delete_me",
]
SILUETA = [  # iconos de un solo color (se tinen): se cambian por la silueta del quetzal
    "drawable/ic_splash_logo", "drawable/ic_status_logo",
    AC + "/ui/icons/src/main/res/drawable/mozac_ic_logo_firefox_24",
    AC + "/lib/llm-mlpa/src/main/res/drawable/firefox_icon",
]


def atributo(texto, nombre, defecto):
    m = re.search(r'android:' + nombre + r'="([^"]+)"', texto)
    return m.group(1) if m else defecto


def caja_original(texto):
    cab = texto[texto.find("<vector"):]
    cab = cab[:cab.find(">")]
    return (atributo(cab, "width", "200dp"), atributo(cab, "height", "200dp"),
            float(atributo(cab, "viewportWidth", "200")), float(atributo(cab, "viewportHeight", "200")))


def num(v):
    return f"{v:.4f}".rstrip("0").rstrip(".")


def dibujo_insignia(ancho, alto, vw, vh):
    lado = min(vw, vh) * 0.8
    s = lado / 108
    tx, ty = (vw - lado) / 2, (vh - lado) / 2
    cuerpo = (f'    <group android:translateX="{num(tx)}" android:translateY="{num(ty)}" '
              f'android:scaleX="{num(s)}" android:scaleY="{num(s)}">\n{insignia}\n    </group>')
    return vector(ancho, alto, num(vw), num(vh), cuerpo).replace('android:width="' + str(ancho) + 'dp"', f'android:width="{ancho}"').replace('android:height="' + str(alto) + 'dp"', f'android:height="{alto}"')


# La silueta del quetzal ocupa en su dibujo de 108 la caja x 20..82.5, y 22.9..101 (con el ajuste -4,+1)
SIL_CX, SIL_CY, SIL_LADO = 51.25, 61.95, 78.2


def dibujo_silueta(ancho, alto, vw, vh, color):
    s = min(vw, vh) * 0.94 / SIL_LADO
    tx, ty = vw / 2 - s * SIL_CX, vh / 2 - s * SIL_CY
    cuerpo = (f'    <group android:translateX="{num(tx)}" android:translateY="{num(ty)}" '
              f'android:scaleX="{num(s)}" android:scaleY="{num(s)}">\n'
              f'    {AJUSTE}\n{caminos(color)}\n    </group>\n    </group>')
    return vector(ancho, alto, num(vw), num(vh), cuerpo).replace('android:width="' + str(ancho) + 'dp"', f'android:width="{ancho}"').replace('android:height="' + str(alto) + 'dp"', f'android:height="{alto}"')


def ruta_res(r):
    return (r if r.startswith("/") else os.path.join(DR, r)) + ".xml"


cuenta = 0
for r in INSIGNIA:
    ruta = ruta_res(r)
    if not os.path.exists(ruta):
        print(f"  --  no existe {r} (se omite)")
        continue
    texto = leer(ruta)
    if "<vector" not in texto:
        print(f"  --  {r} no es un vector (se omite)")
        continue
    escribir(ruta, dibujo_insignia(*caja_original(texto)))
    cuenta += 1
for r in SILUETA:
    ruta = ruta_res(r)
    if not os.path.exists(ruta):
        print(f"  --  no existe {r} (se omite)")
        continue
    texto = leer(ruta)
    if "<vector" not in texto:
        print(f"  --  {r} no es un vector (se omite)")
        continue
    color = atributo(texto, "fillColor", "#FFFFFFFF")
    escribir(ruta, dibujo_silueta(*caja_original(texto), color))
    cuenta += 1
# Zorro dormido (imagen webp) -> vector con la insignia
for f in glob.glob(os.path.join(DR, "drawable*", "kit_sleeping_under_laptop.webp")):
    os.remove(f)
    escribir(os.path.join(DR, "drawable-nodpi", "kit_sleeping_under_laptop.xml"), dibujo_insignia("160dp", "160dp", 160.0, 160.0))
    cuenta += 1
print(f"  OK  {cuenta} ilustraciones y logos reemplazados")

# ---------------------------------------------------------------------------
# 11. Vistas previas del widget de busqueda: tapar el logo de Firefox con la insignia
# ---------------------------------------------------------------------------
print("11. Vistas previas de widgets")
try:
    from PIL import Image
except ImportError:
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "--quiet", "--user", "--break-system-packages", "pillow"], check=False)
    try:
        import site, importlib
        importlib.reload(site)
        from PIL import Image
    except ImportError:
        Image = None
if Image is None:
    print("  --  Pillow no disponible: las vistas previas de widgets se quedan igual")
else:
    import base64, io, colorsys
    insignia_png = Image.open(io.BytesIO(base64.b64decode(INSIGNIA_PNG))).convert("RGBA")
    nombres_prev = ["compact_search_bar_widget_preview", "search_bar_widget_preview",
                    "search_bar_with_lens_widget_preview", "fenix_search_widget"]
    hechos = 0
    for n in nombres_prev:
        for f in glob.glob(os.path.join(DR, "drawable*", n + ".webp")) + glob.glob(os.path.join(res_rel, "drawable*", n + ".webp")):
            im = Image.open(f).convert("RGBA")
            px = im.load()
            xs, ys = [], []
            for y in range(im.height):
                for x in range(im.width):
                    r, g, b, a = px[x, y]
                    if a < 128:
                        continue
                    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
                    if s > 0.45 and v > 0.45:
                        xs.append(x)
                        ys.append(y)
            if len(xs) < 20:
                continue
            x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
            if (x1 - x0) > im.width * 0.4:
                continue  # no parece un logo
            fondo = px[max(0, x0 - 3), (y0 + y1) // 2]
            from PIL import ImageDraw
            ImageDraw.Draw(im).rectangle([x0 - 1, y0 - 1, x1 + 1, y1 + 1], fill=fondo)
            lado = max(x1 - x0, y1 - y0) + 2
            ins = insignia_png.resize((lado, lado), Image.LANCZOS)
            im.alpha_composite(ins, (x0 + (x1 - x0) // 2 - lado // 2, y0 + (y1 - y0) // 2 - lado // 2))
            im.save(f, "WEBP", lossless=True)
            hechos += 1
    print(f"  OK  {hechos} vistas previas actualizadas")

# ---------------------------------------------------------------------------
# 12. Ocultar el selector de iconos de la app (todos los iconos alternativos son de Firefox)
# ---------------------------------------------------------------------------
print("12. Selector de iconos")
cambiar(os.path.join(DR, "xml/customization_preferences.xml"),
        r'(android:key="@string/pref_key_customization_category_app_icon"\n)',
        r'\1        app:isPreferenceVisible="false"\n', desc="selector de iconos oculto")

# ---------------------------------------------------------------------------
# 13. Textos: "Firefox" -> "Quetzal" donde se refiere a esta app
#     Se deja "Firefox" donde habla de Firefox de verdad (computadora, sincronizacion,
#     terminos de Mozilla, Firefox Suggest, Relay, Monitor).
# ---------------------------------------------------------------------------
print("13. Textos")
NO_TOCAR = re.compile(r"tou|terms|privacy_notice|sign_in|sync|fxa|suggest|relay|monitor|desktop|pair", re.I)
CADENA = re.compile(r'(<string name="([^"]+)"[^>]*>)(.*?)(</string>)', re.S)


def cambiar_textos(ruta):
    if not os.path.exists(ruta):
        return 0
    texto = leer(ruta)
    total = [0]

    def rep(m):
        if NO_TOCAR.search(m.group(2)) or "Firefox" not in m.group(3):
            return m.group(0)
        total[0] += m.group(3).count("Firefox")
        return m.group(1) + m.group(3).replace("Firefox", "Quetzal") + m.group(4)

    escribir(ruta, CADENA.sub(rep, texto))
    return total[0]


n_textos = 0
for carpeta in ("values", "values-es", "values-es-rMX", "values-es-rES", "values-es-rAR", "values-es-rCL"):
    for archivo in ("strings.xml", "static_strings.xml"):
        n_textos += cambiar_textos(os.path.join(DR, carpeta, archivo))
print(f"  OK  {n_textos} menciones de Firefox cambiadas a Quetzal")

# ---------------------------------------------------------------------------
if errores:
    print("\nFALLARON estos cambios (el codigo de Firefox cambio y hay que ajustar preparar.py):")
    for e in errores:
        print("  - " + e)
    sys.exit(1)
print("\nTodos los cambios de Quetzal se aplicaron.")
