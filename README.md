# El Misterio de la Alquería Perdida

Aventura gráfica *point and click* al estilo SCUMM, adaptada del proyecto original para ZX Spectrum 48K (aventura isométrica en Boriel ZX Basic y Z80) al motor [TyCAPGE](https://github.com/tijuinem/TyCAPGE).

Isabel Alarcón, historiadora, llega a las ruinas de la Alquería de la Luna Menguante para terminar su tesis. Tendrá que descifrar el pacto del primer Marqués de Çela, encontrar un tesoro que no es de oro y apaciguar a su Espectro.

## Jugar

```bash
npm install
npm run dev       # servidor local
npm run build     # versión estática en dist/, lista para cualquier hosting
```

## Qué cambia respecto al diseño de Spectrum

| Diseño original (GDD) | Aventura gráfica |
|---|---|
| Una tecla de acción contextual | Los 9 verbos SCUMM |
| Inventario de un solo objeto | Inventario completo y combinación de objetos |
| Reloj día/noche en tiempo real | La noche es un puzle: el astrolabio de la torre |
| Espectro del que hay que huir | Espectro con el que se habla: árbol de diálogo |
| 40 o 50 habitaciones | 8 localizaciones con puzles encadenados |

Los fondos y los personajes son ilustraciones pintadas (en `tools/arte/`), recortadas e integradas con `tools/importar.py`, que también genera las versiones de noche, las máscaras de suelo, el título y las cinemáticas.

## Localizaciones

Patio, Biblioteca, Jardín de la fuente, Almazara, Torre de vigía y Cripta.

## Estructura

```text
src/scenes/scenes.ts     Escenas, objetos, puzles y diálogos
src/scenes/story.ts      Inventario, combinaciones, cinemáticas, mapa
src/scenes/variables.ts  Flags del juego
src/engine/              Motor TyCAPGE con pequeñas ampliaciones
tools/                   Importador de arte y generador de sonido (Python)
```

### Regenerar gráficos y sonido

```bash
pip install numpy pillow
python3 tools/importar.py   # fondos, noche, máscaras, personajes, título y cinemáticas desde tools/arte/
python3 tools/audio.py      # música y efectos (necesita ffmpeg)
```

Para cambiar un escenario basta con sustituir la imagen en `tools/arte/fondos.png` (rejilla 2x3) y volver a ejecutar el script.

### Ampliaciones al motor

- `showFlag` y `hideFlag` en las animaciones de ambiente (animales de día, luciérnagas de noche).
- `showFlag` en los hotspots (visible solo con un flag activo) y `flag` y `walkTo` en las salidas.
- `Scene.setBackground()` para cambiar el decorado en caliente (día/noche, sarcófago).
- `goTo()` y `hasItem()` en el contexto de las acciones.
- El contenido del juego sale de `story.ts` en lugar de estar escrito dentro del motor.

## Solución (destripe)

<details><summary>Ver los pasos</summary>

1. Biblioteca: mira el libro abierto, coge el plano del escritorio, tira del pendón (llave) y abre el cofre con la llave.
2. Jardín: coge el candil del banco.
3. Almazara: coge una cuerda y usa el candil con la tinaja de aceite. Combina el mechero con el candil.
4. Patio: usa el candil encendido con el pozo y después la cuerda: sale la barra de hierro.
5. Torre: coge el trinquete y usa la alidada con la esfera armilar. Cae la noche.
6. Patio, de noche: empuja granada, luna, olivo y estrella en el banco. Coge el pergamino.
7. Almazara: usa la barra y el trinquete con la prensa y empújala.
8. Jardín: baja por el pasadizo de la fuente.
9. Cripta: abre el sarcófago, coge el libro, da el pacto al Espectro y usa el libro con el altar.

</details>

## Créditos y licencia

- Idea, historia y diseño: Daniel López Mesa.
- Motor: TyCAPGE, de Garba (www.eduardogarbayo.com), portado de PyCAPGE. Apoyo técnico: www.zainder.com. Gráficos del motor original: www.riojawebs.com.
- Arte y sonido generados por código en `tools/`.
- Tipografía: VT323 (SIL Open Font License).
- Licencia: GPLv3, la misma del motor. Ver [LICENSE](LICENSE).

Los textos del juego están en español; la interfaz del motor conserva sus 57 idiomas.
