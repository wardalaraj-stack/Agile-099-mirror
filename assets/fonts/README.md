# UI font

Put the exact Google font file from the reference design in this folder.

The active filename will be stored once in `src/viewer/ui_style.py`, in the
`Fonts` class. The Pygame UI files should call `Fonts.get(size)` instead of
loading font files directly.

During implementation:

1. Add the exact reference `.ttf` file here.
2. Replace the placeholder font filename in `Fonts`.
3. Do not copy the font path into menu, widget, or game files.
