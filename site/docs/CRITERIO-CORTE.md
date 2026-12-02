# Criterio de corte · N20 (propuesta [inferencia], Jeremy debe aprobarlo antes de la primera entrevista)

Se decide **después de 5 entrevistas**, nunca antes, y los umbrales no se cambian a mitad del experimento. La lógica está en `validacion/criterio.py` y en el tablero de la página (los tests comprueban que dan lo mismo).

| Decisión | Condición (de 5 entrevistas) | Qué se hace |
|---|---|---|
| **Seguir** | ≥ 3 con dolor ≥ 2 **y** ≥ 2 aceptan un piloto con fecha (con dolor ≥ 2) **y** ≥ 1 dice que hay presupuesto | Construir la versión privada mínima sobre PP15 y hacer los pilotos antes del 1 de junio de 2027. Solo entonces fijar precio (instalación + mensualidad de temporada), con lo que dijeron que les costó la última temporada. |
| **Ajustar** | ≥ 2 con dolor ≥ 2, pero no se cumple «seguir» | Cambiar una sola cosa (segmento con más dolor, o la oferta: solo checklist y estado de instalaciones, o solo avisos) y hacer 5 entrevistas más. Máximo una ronda de ajuste. |
| **Cortar** | < 2 con dolor ≥ 2 | Parar la versión privada. PP15 queda como portafolio de impacto y la vía de licitaciones sigue su propio calendario (`LICITACIONES-DESPUES.md`). |

**Fecha límite para decidir: 31 de marzo de 2027** [inferencia]. Si para esa fecha no hay 5 entrevistas, la decisión es «cortar» para la temporada 2027: un piloto que empiece en junio llega tarde.

## Por qué estos números
- 3 de 5 con dolor real es la mayoría: con menos, el problema existe pero no es general.
- 2 pilotos con fecha separan el interés educado del compromiso.
- 1 presupuesto con dueño basta para saber que alguien puede pagar; el precio se fija después, no antes.
- Son umbrales razonables para una muestra pequeña, no estadística: una propuesta para aprobar.
