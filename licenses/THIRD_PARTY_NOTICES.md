# Referencias de terceros

El registro del mod en `src/client`, la plantilla de `manifest.json` y la configuración de integración xmake se basan en la plantilla oficial:

- Proyecto: LiteLDev/levilamina-mod-template.
- Fuente: https://github.com/LiteLDev/levilamina-mod-template
- Commit consultado: `3df96f2d43ee8805457850fd8b430dedf3e6010d`.
- Licencia de la plantilla: CC0-1.0.
- Referencia de licencia: https://creativecommons.org/publicdomain/zero/1.0/

El núcleo se implementó para este proyecto; no contiene código Java copiado de Litematica. Las dependencias del SDK conservan sus propias licencias. La distribución de un futuro binario deberá incluir los avisos que correspondan a los componentes realmente incorporados.

La licencia pública del código propio todavía no se ha elegido. El repositorio inicial se destina a respaldo privado.

La validación opcional usa Litemapy 0.11.0b0 y nbtlib 2.0.4 en un entorno de Python separado. Los cuatro fixtures externos de SmylerMC/litemapy se referencian por URL y SHA256 en `tests/external-fixtures.json`; no se redistribuyen. Su licencia y procedimiento de descarga se describen en [docs/external-validation.md](docs/external-validation.md). Ninguna fuente de estas bibliotecas se enlaza ni incorpora al núcleo nativo.

## zlib 1.3.2

Se incorporan fuentes sin modificar del subconjunto de descompresión de zlib en `third_party/zlib`, con su [licencia íntegra](third_party/zlib/LICENSE). Copyright 1995–2026 Jean-loup Gailly y Mark Adler. Compilación con `Z_PREFIX` para separar sus símbolos públicos del SDK.

- Archivo oficial: https://zlib.net/zlib-1.3.2.tar.gz
- SHA256 del archivo descargado: `bb329a0a2cd0274d05519d61c667c062e06990d72e125ee2dfa8de64f0119d16`.
- Fuentes compiladas: adler32.c, crc32.c, inflate.c, inftrees.c, inffast.c y zutil.c. Se incluyen sus cabeceras necesarias.

El lector se escribió en C++ para JocsPrint consultando la estructura del formato en las clases `LitematicaSchematic`, `LitematicaBlockStateContainer` y `LitematicaBitArray` de [sakura-ryoko/litematica, rama 26.3](https://github.com/sakura-ryoko/litematica/tree/26.3/src/main/java/fi/dy/masa/litematica/schematic). No se incorporaron fuentes Java. Los fixtures son estructuras sintéticas propias generadas con la biblioteca estándar de Python.

## GeyserMC: catalogo de bloques para captura

La dev.55 incorpora tablas derivadas de fuentes MIT de GeyserMC. Los archivos de entrada, commits fijados, procedimiento de generacion y [licencia completa](third_party/geyser/LICENSE) se conservan en [third_party/geyser](third_party/geyser/README.md). El paquete nativo incluye `licenses/GeyserMC-MIT.txt`. No se redistribuyen texturas ni archivos del cliente de Minecraft.

## Edicion independiente alpha.2

- Motor y API AMML 26.70.3, de Alaydriem/amml, BSD-3-Clause; SDK fijado a 3534a016aeabe042d0e8432cdaad5d1416bbbdc3. Se integra el runtime standalone oficial, sin su launcher ni LeviLamina. Licencia en standalone/licenses/AMML-BSD-3-Clause.txt.
- Dependencias Rust fijadas en standalone/Cargo.lock; el empaquetador exige las licencias de los 27 paquetes de registry cacheados, reunidas por standalone/tests/collect_licenses.py y distribuidas en licenses/Rust.
- Lectura propia de PNG/TGA, metadatos del juego y su idioma local. Los archivos del juego no se incorporan al mod redistribuible.
- Observacion propia de campos de PlayerAuthInput y UpdateBlock a partir del formato documentado en https://github.com/CloudburstMC/protocol-docs. No se copiaron los serializadores Java ni codigo de LHolo/Stratum. Las recetas AMML se usan como referencia de firmas/layouts y se mantiene su licencia BSD.
