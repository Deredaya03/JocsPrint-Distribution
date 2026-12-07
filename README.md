# JocsPrint para LeviLauncher

Distribución oficial de compilados de JocsPrint para **Windows x64**, Minecraft Bedrock **1.26.60.05** y LeviLamina Client **26.60.5**.

Hologramas de archivos Java `.litematic`, proyectos persistentes con varias lites, coordenadas independientes, capas, validación, materiales faltantes, visor 3D y Easy Place asistido por el jugador.

## Estado

Paquete **0.1.10**, basado en el mod **0.1.0-dev.144**. La numeración del paquete de distribución es independiente de la compilación de desarrollo. Es experimental: Easy Place en servidores externos y la cobertura de algunos estados siguen pendientes de validación. No se garantiza compatibilidad con otras versiones de Minecraft ni soporte Android en este paquete.

Este repositorio contiene metadatos, instrucciones y compilados en Releases. No publica el repositorio privado de desarrollo ni contiene mundos, litemáticas personales, controles o credenciales.

## Instalar y actualizar desde LeviLauncher

La incorporación a **LeviMC Mods** está solicitada y depende de sus mantenedores. Cuando el catálogo incluya JocsPrint:

1. Cierra Minecraft y abre LeviLauncher actualizado.
2. Selecciona una instancia compatible y busca **JocsPrint** en LeviMC Mods.
3. Instala el paquete `Deredaya03/JocsPrint-Distribution`.
4. Para las siguientes versiones utiliza **Actualizar** en el gestor de mods.

[Instalar con LeviLauncher](levilauncher://install/github.com/Deredaya03/JocsPrint-Distribution?version=0.1.10)

El enlace requiere un LeviLauncher compatible y que el catálogo ya haya incorporado el paquete. La publicación de un release por sí sola no confirma que el mod aparezca en el catálogo.

La instalación registra automáticamente los materiales del holograma usando Windows PowerShell incluido en Windows. No requiere PowerShell 7.

## Si ya lo instalaste copiando el ZIP

Haz un respaldo de `mods/JocsPrint` antes de la primera migración. Una copia manual no queda registrada automáticamente como paquete. Instala la versión del catálogo una vez para que el launcher gestione sus actualizaciones. No borres `projects`, `schematics`, `controls.cfg` ni `ui-theme.cfg`. Si el launcher detecta archivos existentes y rechaza la migración, conserva el respaldo, instala el paquete en una instancia compatible limpia y restaura solo esas carpetas/archivos personales.

## Conservación de datos

`lip.toml` declara explícitamente la conservación de proyectos, lites, configuración, teclas y tema. El ZIP no incluye datos personales ni usa una orden de borrado de la carpeta del mod. Los materiales originales se respaldan la primera vez que se registran.

## Descarga manual temporal

[Releases](https://github.com/Deredaya03/JocsPrint-Distribution/releases) contiene `JocsPrint-client-windows-x64.zip` y `SHA256SUMS.txt`. Copiar el ZIP manualmente permite usar el mod, pero **no habilita** el seguimiento de actualizaciones por paquete. Para registrar materiales desde la raíz de la instancia:

```bat
powershell.exe -NoProfile -NonInteractive -ExecutionPolicy Bypass -File mods/JocsPrint/scripts/install-launcher-materials.ps1 -Instance .
```

## Avisos

No es un producto oficial de Minecraft, Mojang, Microsoft ni LeviMC. El paquete incluye los avisos de zlib y GeyserMC. No incluye texturas ni archivos del juego. El uso de colocación asistida puede estar sujeto a las reglas de cada servidor.
