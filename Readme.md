\# URL Threat Analyzer



\## Descripción general



\*\*URL Threat Analyzer\*\* es una herramienta desarrollada en Python orientada a la detección temprana de URLs potencialmente maliciosas, con foco en campañas de phishing. El proyecto está diseñado con una mentalidad \*\*Purple Team\*\*, combinando técnicas ofensivas (entender cómo se construyen URLs maliciosas) con capacidades defensivas (detección, priorización de riesgo y explicabilidad).



El objetivo principal no es solo identificar URLs sospechosas, sino \*\*explicar por qué lo son\*\* y \*\*priorizar el riesgo de forma operativa\*\*, de manera que los resultados puedan ser consumidos por analistas SOC, motores SIEM o procesos de respuesta a incidentes.



---



\## Objetivos del proyecto



\* Simular patrones reales utilizados en ataques de phishing.

\* Extraer indicadores técnicos relevantes desde URLs.

\* Aplicar heurísticas explicables para detección temprana.

\* Calcular un nivel de riesgo entendible y accionable.

\* Diseñar una arquitectura modular, extensible y orientada a seguridad.

\* Priorizar la reducción de falsos positivos y la explicabilidad por sobre una detección agresiva.



---



\## Enfoque Purple Team



Este proyecto fue construido siguiendo el flujo:



\*\*Ataque\*\* → comprender cómo los atacantes construyen URLs engañosas. (RED TEAM)

\*\*Defensa\*\* → detectar patrones sospechosos mediante análisis técnico. (BLUE TEAM)

\*\*Mejora continua\*\* → generar señales claras, explicables y priorizadas. (PURPLE TEAM)



Cada módulo cumple un rol específico dentro de este enfoque.



---



\## Arquitectura del proyecto



```

url-threat-analyzer/

├── main.py

├── src/

│   ├── parser/

│   │   └── url\_parser.py

│   ├── analysis/

│   │   └── lexical.py

│   └── scoring/

│       └── risk\_score.py

├── README.md



\### main.py – Orquestador



Coordina el flujo completo del análisis:



1\. Recibe la URL a analizar.

2\. Ejecuta el parsing.

3\. Lanza los motores de análisis.

4\. Calcula el riesgo final.

5\. Presenta un resultado estructurado.



---



\### url\_parser.py – Extracción de indicadores (Red Team mindset)



Se encarga de descomponer la URL y extraer señales técnicas relevantes, tales como:



\* Esquema (HTTP/HTTPS)

\* Dominio, subdominio y TLD

\* Uso de direcciones IP

\* Longitud de la URL

\* Caracteres sospechosos y patrones de evasión



Estos indicadores son la base para los análisis posteriores.



---



\### lexical.py – Análisis heurístico (Purple)



Aplica heurísticas basadas en patrones reales de phishing, generando \*\*señales independientes y explicables\*\*:



\* Uso de TLDs sospechosos

\* Presencia de palabras clave de ingeniería social

\* URLs largas o engañosas

\* Uso de IP en lugar de dominios legítimos

\* \*\*Análisis de entropía del dominio\*\* para identificar patrones artificiales o algorítmicos



> La entropía se utiliza como \*\*señal de apoyo\*\*, no determinante por sí sola, ya que dominios ricos en palabras clave pueden incrementar su valor sin ser necesariamente maliciosos. El riesgo emerge al correlacionar esta señal con otras heurísticas.



El resultado incluye:



\* Puntaje léxico

\* Indicadores detallados (signal, weight, category, reason)

\* Enfoque en explicabilidad para análisis SOC

\* Mapeo conceptual a MITRE ATT\&CK (T1566.002 – Phishing: Spearphishing Link)



---



\### risk\_score.py – Priorización de riesgo (Blue Team)



Consolida los resultados de los distintos análisis para:



\* Calcular un puntaje total

\* Asignar un nivel de riesgo (LOW / MEDIUM / HIGH)

\* Mostrar qué análisis contribuyó al riesgo final



Este enfoque permite reducir ruido y facilitar la toma de decisiones operativas.



---



\## Ejemplo de salida



El resultado del análisis se entrega en formato estructurado (JSON), lo que facilita su integración con otras herramientas:



```json

{

&nbsp;   "url": "http://login-secure-bank.xyz/account",

&nbsp;   "risk": {

&nbsp;       "total\_score": 75,

&nbsp;       "risk\_level": "HIGH",

&nbsp;       "contributors": \[

&nbsp;           {

&nbsp;               "type": "lexical",

&nbsp;               "score": 75

&nbsp;           }

&nbsp;       ]

&nbsp;   }

}

```



---



\## Tecnologías utilizadas



\* Python 3

\* urllib.parse

\* tldextract

\* Heurísticas de seguridad basadas en ataques reales

\* MITRE ATT\&CK



---



\## Posibles mejoras futuras (Roadmap v2)



\* Integración con reputación de dominios/IPs.

\* Análisis de entropía de dominios.

\* Enriquecimiento con DNS y WHOIS.

\* Exportación directa a SIEM.

\* Automatización como microservicio.



---



\## Qué demuestra este proyecto



\* Comprensión de vectores de ataque reales.

\* Capacidad para traducir ataques en detecciones.

\* Diseño modular y escalable.

\* Mentalidad Purple Team aplicada.

\* Enfoque práctico orientado a reducir riesgos reales.



---



\## Autor



\*\*Ricardo Cordova\*\*

Perfil orientado a ciberseguridad aplicada y Purple Team, con foco en desarrollo de herramientas, detección temprana y mejora continua de defensas.



