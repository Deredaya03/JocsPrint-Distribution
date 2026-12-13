# Historial de distribución

## 0.1.12

- Dev.146: exportacion propia a un unico .mcpack, con fragmentos de hasta 30x30x30, texturas, geometria, litematicas e instrucciones de colocacion.
- Seccion Exportar y accion reasignable; soportes de armadura JP 1, JP 2, etc. Importacion y revision visual nativas pendientes.

## 0.1.11

- Dev.145: creacion de lites hasta 262144 celdas (64x64x64 incluyendo aire), con exportacion y reapertura completas dentro del mismo presupuesto.
- Limites de holograma y visor alineados; pruebas de exportacion/relectura de cada celda. Revision nativa pendiente.

## 0.1.10

- Dev.144: campos, boton Ver 3D y gaps mas compactos en Litematicas, sin reducir fuentes.
- Panel mas estrecho con las mismas seis filas y controles. Revision visual pendiente.

## 0.1.9

- Dev.143: lista de litematicas en filas de una sola linea, seis por pagina, con coordenadas editables y botones alineados.
- Nombre, ojo, X/Y/Z, Ver 3D y eliminar compactos; revision visual pendiente.

## 0.1.8

- Dev.142: ojo de materiales con curvas suavizadas, iris y pupila, diagonal separada para oculto y tinte de boton adaptado al tema.
- Geometria cacheada y misma funcion de mostrar/ocultar. Revision visual pendiente.

## 0.1.7

- Dev.141: ojo por fila de materiales para mostrar/ocultar ese tipo en los hologramas.
- Mostrar todos / Ocultar todos en la lista, compatibles con capas y multiples lites, sin modificar conteos. Revision visual pendiente.

## 0.1.6

- Dev.140: selector Solo inventario / Inventario y shulkers para lista, ubicaciones y minivisor.
- Preferencia guardada dentro de config, sin reiniciar la cache de materiales. Revision visual pendiente.

## 0.1.5

- Dev.139: Reunir descuenta contenido de shulkers conocidas; ejemplo 1091 menos 1088 deja 3. Tienes suma inventario y cajas conocidas con asterisco de ultima vista.
- Lista y minivisor comparten el descuento; Total y Faltan de construccion se conservan. Revision visual pendiente.

## 0.1.4

- Dev.138: materiales precalculados por escena y capa; abrir lista y activar minivisor no vacian los conteos.
- Actualizacion incremental en frames UI aunque el mundo local este pausado, con presupuesto acotado; revision visual pendiente.

## 0.1.3

- Dev.137: tabla de materiales con inventario, shulkers transportadas y ubicaciones de cajas abiertas. Contenido recordado separado del porcentaje confirmado.
- Minivisor toggle con iconos y cantidades, capa o estructura completa; accion reasignable en Controles.
- Recuento incremental y memoria de cajas por sesion. Conteos nativos y revision visual pendientes del usuario.

## 0.1.2

- Compilado dev.136: captura de hojas con update_bit activo, incluidos pale_oak_leaves; conserva persistencia y agua y mantiene distancia Java como aproximada.
- Registro local de estados y coordenadas ante conversiones no soportadas; no se sustituyen bloques desconocidos por aire.
- Regresión de exportación/relectura de una selección de 39x38x41 (60762 celdas). Reproducción dentro de Minecraft pendiente.

## 0.1.1

- Compilado dev.135: puertas de valla con postes, travesaños y hojas abiertas, cuatro orientaciones y altura entre muros, con textura por madera.
- Cobertura automática de geometría; revisión visual dentro del juego pendiente. Alta en catálogo todavía pendiente.

## 0.1.0

- Primer paquete para LeviLauncher/lip, Windows x64.
- Compilado incluido: JocsPrint 0.1.0-dev.134.
- Dependencia fijada a LeviLamina Client 26.60.5 para Bedrock 1.26.60.05.
- Registro automático e idempotente de materiales, compatible con Windows PowerShell 5.1.
- Conservación explícita de proyectos, esquemas, configuración, teclas y tema.
- Sin cambios funcionales al mod ni nuevas afirmaciones de compatibilidad.

Pendiente: aceptación en el catálogo y prueba completa de instalación/actualización con el launcher, sin abrir automáticamente el juego.
