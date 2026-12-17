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

El arte sigue la escuela de las aventuras de LucasArts: escenarios densos pintados en vista lateral con punto de fuga, primeros planos que enmarcan la escena, animaciones de ambiente (fuego, agua, pájaros, polvo en la luz, niebla, luciérnagas) y decenas de detalles examinables, paleta limitada con tramado, personaje grande con ciclos de andar, hablar y actuar en cuatro direcciones, escalado por profundidad y música con síntesis FM.

## Localizaciones

Patio, Biblioteca, Aposentos del Marqués, Almazara, Torre de vigía, Jardín, Pozo seco y Cripta.

## Estructura

```text
src/scenes/scenes.ts     Escenas, objetos, puzles y diálogos
src/scenes/detalles.ts   Textos de los rincones examinables de cada escenario
src/scenes/story.ts      Inventario, combinaciones, cinemáticas, mapa
src/scenes/variables.ts  Flags del juego
src/scenes/layout.ts     Coordenadas (generado, no editar)
src/engine/              Motor TyCAPGE con pequeñas ampliaciones
tools/                   Generadores de gráficos y sonido (Python)
```

### Regenerar gráficos y sonido

Todos los gráficos se pintan por código (`paint.py`, `deco.py`, `escenas.py`, `personajes.py`, `objetos.py`): se dibuja a 4x, se reduce a 400x225, se limita la paleta y se amplía x2. Las coordenadas de objetos, puertas y zonas salen de los mismos datos con los que se pinta cada escenario, así que nunca se desajustan del dibujo.

```bash
pip install numpy pillow
python3 tools/build.py   # fondos, máscaras, sprites, iconos y src/scenes/layout.ts
python3 tools/audio.py   # música y efectos (necesita ffmpeg)
```

### Ampliaciones al motor

- `showFlag` y `hideFlag` en las animaciones de ambiente (animales de día, luciérnagas de noche).
- `showFlag` en los hotspots (visible solo con un flag activo) y `flag` y `walkTo` en las salidas.
- `Scene.setBackground()` para cambiar el decorado en caliente (día/noche, sarcófago).
- `goTo()` y `hasItem()` en el contexto de las acciones.
- El contenido del juego sale de `story.ts` en lugar de estar escrito dentro del motor.

## Solución (destripe)

<details><summary>Ver los pasos</summary>

1. Biblioteca: coge el candil y el plano, y mira los libros caídos.
2. Aposentos: tira del retrato y coge la llave.
3. Biblioteca: usa la llave con el cofre.
4. Almazara: coge la cuerda y usa el candil con las tinajas. Combina el mechero con el candil.
5. Torre: coge el engranaje y usa el astrolabio con el pedestal.
6. Aposentos, de noche: empuja granada, luna, olivo y estrella. Coge el pergamino.
7. Jardín: usa la cuerda con el pozo, baja y coge el husillo.
8. Almazara: usa el engranaje y el husillo con la prensa y tira de la palanca.
9. Cripta: abre el sarcófago, coge el libro, da el pacto al Espectro y usa el libro con el atril.

</details>

## Créditos y licencia

- Idea, historia y diseño: Daniel López Mesa.
- Motor: TyCAPGE, de Garba (www.eduardogarbayo.com), portado de PyCAPGE. Apoyo técnico: www.zainder.com. Gráficos del motor original: www.riojawebs.com.
- Arte y sonido generados por código en `tools/`.
- Tipografía: VT323 (SIL Open Font License).
- Licencia: GPLv3, la misma del motor. Ver [LICENSE](LICENSE).

Los textos del juego están en español; la interfaz del motor conserva sus 57 idiomas.
