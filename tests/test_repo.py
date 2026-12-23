# Copyright (c) 2026 Enrique Rocha (@soyenriquerocha)
# SPDX-License-Identifier: MIT
# id: er-5c360d91
"""python3 -m unittest discover tests"""
import json, pathlib, re, shutil, subprocess, sys, tempfile, unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SKILL = RAIZ / 'skills' / 'game-creator'
DOCE = ['--own', 'doce pedidos', '--own', 'doce-pedidos', '--own', '__doce']


def revisar(carpeta, *extra):
    r = subprocess.run([sys.executable, str(SKILL / 'scripts' / 'check.py'), str(carpeta), *extra], capture_output=True, text=True)
    return r.returncode, r.stdout


class Revisor(unittest.TestCase):
    def copia(self, cambios=(), borrar=()):
        tmp = pathlib.Path(self.enterContext(tempfile.TemporaryDirectory())) / 'juego'
        shutil.copytree(SKILL / 'examples' / 'doce-pedidos', tmp)
        for archivo, viejo, nuevo in cambios:
            texto = (tmp / archivo).read_text('utf-8')
            self.assertIn(viejo, texto)
            (tmp / archivo).write_text(texto.replace(viejo, nuevo), 'utf-8')
        for archivo in borrar:
            (tmp / archivo).unlink()
        return revisar(tmp, *DOCE)

    def test_los_ejemplos_pasan(self):
        self.assertEqual(revisar(SKILL / 'assets' / 'starter', '--own', 'leeward')[0], 0)
        self.assertEqual(self.copia()[0], 0)

    def test_avisa_si_quedan_restos_del_ejemplo(self):
        codigo, texto = revisar(SKILL / 'assets' / 'starter')
        self.assertEqual(codigo, 1)
        self.assertIn('leeward', texto)

    def test_avisa_si_falta_un_archivo(self):
        for archivo in ('city.js', 'puffs.webp'):
            codigo, texto = self.copia(borrar=[archivo])
            self.assertEqual(codigo, 1, archivo)
            self.assertIn(archivo, texto)

    def test_avisa_si_carga_de_otro_sitio(self):
        codigo, texto = self.copia([('index.html', 'https://cdn.jsdelivr.net/npm/three', 'https://unpkg.com/three')])
        self.assertEqual(codigo, 1)
        self.assertIn('unpkg.com', texto)

    def test_avisa_si_no_hay_boton_de_silencio(self):
        codigo, texto = self.copia([('game.js', 'sound.mute()', 'false')])
        self.assertEqual(codigo, 1)
        self.assertIn('sound', texto)

    def test_avisa_si_no_se_puede_jugar_con_el_dedo(self):
        codigo, texto = self.copia([('game.js', 'createInput(canvas)', 'teclas'), ('game.js', 'pointerdown', 'x')])
        self.assertEqual(codigo, 1)
        self.assertIn('finger', texto)

    def test_ve_sonidos_datos_y_mayusculas(self):
        for codigo_js in ("new Audio('choque.mp3');", "fetch('niveles.json');", "world.texture('Puffs.webp');", "window.alert('hola');"):
            codigo, texto = self.copia([('game.js', 'const GOAL = 12', codigo_js + ' const GOAL = 12')])
            self.assertEqual(codigo, 1, codigo_js)

    def test_deja_pasar_lo_normal(self):
        codigo, texto = self.copia([('index.html', '</body>', '<a href="https://threejs.org">three.js</a><p>Entrega doce pedidos antes de las diez</p></body>')])
        self.assertEqual(codigo, 0, texto)

    def test_avisa_si_los_modelos_son_del_ejemplo(self):
        self.assertIn('LOOK', self.copia()[1])

    def test_carpeta_que_no_existe(self):
        self.assertEqual(revisar(RAIZ / 'no-existe')[0], 2)


class Plugin(unittest.TestCase):
    def test_manifiestos(self):
        plugin = json.loads((RAIZ / '.claude-plugin/plugin.json').read_text('utf-8'))
        tienda = json.loads((RAIZ / '.claude-plugin/marketplace.json').read_text('utf-8'))
        self.assertEqual(plugin['name'], tienda['plugins'][0]['name'])
        self.assertIn(f"## {plugin['version']}", (RAIZ / 'CHANGELOG.md').read_text('utf-8'))

    def test_skills(self):
        for md in (RAIZ / 'skills').glob('*/SKILL.md'):
            texto = md.read_text('utf-8')
            self.assertRegex(texto, rf'\A---\nname: {md.parent.name}\n')
            self.assertLessEqual(len(re.search(r'^description: (.*)$', texto, re.M)[1]), 1024)

    def test_archivos_citados_existen(self):
        citas = r'`((?:references|scripts|assets|examples)/[\w./-]+)`'
        for md in [SKILL / 'SKILL.md', *(SKILL / 'references').glob('*.md')]:
            for ruta in re.findall(citas, md.read_text('utf-8')):
                self.assertTrue((SKILL / ruta).exists(), f'{md.name}: {ruta}')
        for md in RAIZ.glob('*.md'):
            for ruta in re.findall(r'(?:src|srcset|href)="([^"#:]+)"|\]\(([^)#:]+)\)', md.read_text('utf-8')):
                ruta = ruta[0] or ruta[1]
                self.assertTrue((RAIZ / ruta).exists(), f'{md.name}: {ruta}')

    def test_paquete(self):
        subprocess.run([sys.executable, str(RAIZ / 'scripts' / 'empaquetar.py')], check=True, capture_output=True)
        import zipfile
        nombres = zipfile.ZipFile(RAIZ / 'dist' / 'game-creator.skill').namelist()
        self.assertIn('game-creator/SKILL.md', nombres)
        self.assertTrue(all(n.startswith('game-creator/') for n in nombres))
        self.assertEqual((RAIZ / 'dist/game-creator.skill').read_bytes(), (RAIZ / 'dist/game-creator.zip').read_bytes())


if __name__ == '__main__':
    unittest.main()
