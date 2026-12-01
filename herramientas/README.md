# Herramientas del informe

Todo lo que se usó para corregir, verificar y publicar el informe, para que cualquiera pueda
reproducir el estado actual o auditarlo.

## `registro/`

- **`build.py`** — genera la landing del registro de cambios: cada corrección con qué decía, qué
  dice, por qué y con qué fuente. Salida: un `index.html` autocontenido.
  ```
  python3 build.py <carpeta_salida>
  ```
- **`registro-publicado.html`** — copia del registro que está en línea, para comparar.

El registro publicado: https://tarsterminal.duckdns.org/informe-ia-2026/cambios/

## `loop/`

El ciclo de evaluación que corrió diez iteraciones sobre el informe.

- **`validador.py`** — manda el texto visible del informe a dos evaluadores por API y junta los
  hallazgos. Si el modelo devuelve vacío (le pasa al pro con 118 KB: el razonamiento se come el
  presupuesto de tokens), reintenta partiendo el texto en tres bloques.
  ```
  python3 validador.py            # los dos evaluadores
  python3 validador.py --solo luna
  python3 validador.py --texto     # sólo imprime el texto que se envía
  ```
- **`rechazos.py`** — la memoria del equipo. Lee `falsos-positivos.json`, arma el bloque que se
  inyecta en el prompt de cada evaluador y filtra los hallazgos que repiten algo ya rechazado.
- **`falsos-positivos.json`** — los hallazgos evaluados y rechazados, con su motivo y su
  evidencia. Sin esto el loop no converge: cada ronda vuelve a proponer lo mismo.
- **`validador-claude.sh`** — el tercer evaluador, que corre el Claude Code oficial en la Mac con
  su propia sesión. Tres comandos: `lanzar`, `estado`, `recoger`. No pasa por ningún gateway: el
  proceso vive en la Mac y sólo se le entrega el texto.
- **`investigar.py`** — verificación de datos con Firecrawl. Baja la página, busca el patrón y
  muestra el contexto textual, sin modelos de por medio.

## `../tools/`

Los scripts de corrección, uno por tanda, todos idempotentes: si se corren dos veces no cambian
nada y fallan si el texto que esperan reemplazar no aparece.

- `corregir-30nov.py`, `corregir-validados.py`, `quitar-infinia.py` — datos contra fuente primaria.
- `reescribir-negaciones.py`, `corregir-defensa-muletillas.py`, `corregir-claridad.py`,
  `corregir-tanda-final.py` — redacción.
- `unificar-estilo.py` — «sólo»→«solo», «data center»→«centro de datos» (sin tocar títulos de
  obras), «UdelaR»→«Udelar» en prosa conservando las claves de cita.
- `reordenar-2-2.py` — reordena la sección 2.2 para que el relato vaya de lo nacional a lo
  internacional.
- `verificar.sh` — compara lo servido contra el repo y exige los centinelas.

## Cómo se publica

```
scp index.html root@<servidor>:/root/caddy/data/informe-ia-2026/index.html
curl -s -o /tmp/v.html -w "%{http_code}" https://tarsterminal.duckdns.org/informe-ia-2026/
md5sum /tmp/v.html index.html    # tienen que coincidir
```

Un `200` no prueba que el cambio entró: lo prueba el **md5 igual** y un centinela —una frase que
sólo existe si el parche se aplicó—.
