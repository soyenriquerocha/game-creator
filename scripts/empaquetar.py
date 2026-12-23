#!/usr/bin/env python3
# Copyright (c) 2026 Enrique Rocha (@soyenriquerocha)
# SPDX-License-Identifier: MIT
# id: er-5c360d91
"""Arma dist/game-creator.skill y dist/game-creator.zip (el mismo archivo) para subirlos a claude.ai."""
import pathlib, shutil, zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ORIGEN, DIST = RAIZ / 'skills' / 'game-creator', RAIZ / 'dist'


def archivos():
    return [p for p in sorted(ORIGEN.rglob('*')) if p.is_file() and p.name != '.DS_Store' and '__pycache__' not in p.parts]


def main():
    DIST.mkdir(exist_ok=True)
    salida = DIST / 'game-creator.skill'
    with zipfile.ZipFile(salida, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in archivos():
            info = zipfile.ZipInfo('game-creator/' + p.relative_to(ORIGEN).as_posix(), (2026, 1, 1, 0, 0, 0))
            info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
            z.writestr(info, p.read_bytes())
    shutil.copyfile(salida, DIST / 'game-creator.zip')
    print(f'{salida.relative_to(RAIZ)}: {salida.stat().st_size / 1e6:.1f} MB, {len(archivos())} archivos')


if __name__ == '__main__':
    main()
