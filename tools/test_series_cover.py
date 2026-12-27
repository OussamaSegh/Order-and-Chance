"""Regression guards for the shared cover family and the retired wireframe model."""
import math
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

from check_cover_template import check_font_sizes
from cover_surfaces import binomial, height_mesh, symmetry_mesh, galton_lattice, projection_saddle, Scene
from cover_surface_renderer import render, visible_edges
from series_cover import ROOT, settings, check_sync, cover_notes
from check_cover_pdf import check_cover_log, check_back_copy


class SharedMasterTest(unittest.TestCase):
    def test_missing_back_text_or_substituted_font_cannot_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'cover.log'
            for message in ['Missing character: There is no L in font nullfont!',
                            'Some font shapes were not available', 'Overfull \\hbox (4pt too wide)']:
                path.write_text(message)
                with self.assertRaises(ValueError):check_cover_log(path)
            path.write_text('Output written on cover.pdf (1 page).')
            check_cover_log(path)

    def test_back_blurb_is_checked_separately_from_front_copy(self):
        with patch('check_cover_pdf.subprocess.check_output',return_value='ORDER AND CHANCE VOLUME 0'):
            with self.assertRaisesRegex(ValueError,'blurb is missing'):check_back_copy('wrap.pdf')
        with patch('check_cover_pdf.subprocess.check_output',return_value='Actual back blurb words. '*40):
            check_back_copy('wrap.pdf')

    def test_plates_notes_and_shared_rules_match_the_generator(self):
        check_sync()
        notes=cover_notes()
        self.assertEqual(set(notes), {str(n) for n in range(1,16)})
        for number, row in notes.items():
            words=len(row['about'].split())
            self.assertGreaterEqual(words, 80)
            self.assertLessEqual(words, 150)
            self.assertNotIn('TikZ cover generator', row['about'])
        lettering=(ROOT/'volume1-first-principles/cover-lettering.tex').read_text()
        self.assertIn('head-rule y=7.3600in', lettering)
        self.assertIn('fontsize{64}{64}', lettering)
        self.assertIn('PART I', lettering)

    def test_each_drawing_fits_its_window_and_each_part_has_one_accent(self):
        import json, re
        from series_cover import _front
        front=_front()
        catalog=json.loads((ROOT/'common/series-catalog.json').read_text())
        for number, book in catalog['volumes'].items():
            motif=(ROOT/book['stem']/'cover-motif.tex').read_text()
            lettering=(ROOT/book['stem']/'cover-lettering.tex').read_text()
            scale=float(re.search(r'ocMotifScale\{([\d.]+)\}', lettering)[1])
            limit, _=front.window(number)
            self.assertEqual(scale, front.fit(motif, limit))
            points=[(float(x), float(y)) for x, y in re.findall(r'\((-?[\d.]+)in,(-?[\d.]+)in\)', motif)]
            width=max(x for x, _ in points)-min(x for x, _ in points)
            height=max(y for _, y in points)-min(y for _, y in points)
            self.assertLessEqual(scale, front.MAX_SCALE)
            self.assertLessEqual(scale*width, front.WINDOW_W+.01)
            self.assertLessEqual(scale*height, limit+.01)
            self.assertEqual(' '.join(front.title_lines(number)), book['title'])
            self.assertIn('PART %s' % front.part_of(number)['roman'], lettering)
        colours=(ROOT/'tools/cover-colors.tex').read_text()
        accents=re.findall(r'ocCoverSetAccent\{([0-9A-F]{6})\}', colours)
        self.assertEqual(len(accents), len(catalog['parts']))
        self.assertEqual(len(set(accents)), len(accents))
        # The thresholds in \ocCoverAccentFor are the first volume of each later part.
        firsts=[int(part['volumes'][0]) for part in catalog['parts'][1:]]
        self.assertEqual([int(n) for n in re.findall(r'ifnum#1<(\d+)', colours)], firsts)

    def test_every_back_cover_has_a_two_line_hook(self):
        import json
        hooks=json.loads((ROOT/'common/cover-hooks.json').read_text())
        self.assertEqual(set(hooks), {str(n) for n in range(1,16)})
        for pair in hooks.values():
            self.assertEqual(len(pair), 2)
            self.assertTrue(all(8 <= len(line) <= 44 and '$' not in line for line in pair))

    def test_volume3_paley_plate_has_the_strongly_regular_parameters(self):
        import math as maths
        from series_cover import _front
        p = 13
        squares = {pow(i, 2, p) for i in range(1, p)}
        self.assertEqual(squares, {1, 3, 4, 9, 10, 12})
        self.assertIn(-1 % p, squares)

        def adjacent(i, j):
            return i != j and (i - j) % p in squares

        edges = [(i, j) for i in range(p) for j in range(i + 1, p) if adjacent(i, j)]
        self.assertEqual(len(edges), 39)
        self.assertTrue(all(sum(adjacent(i, j) for j in range(p)) == 6 for i in range(p)))
        for i, j in edges:
            common = sum(adjacent(i, k) and adjacent(j, k) for k in range(p))
            self.assertEqual(common, 2)
        nonedges = [(i, j) for i in range(p) for j in range(i + 1, p) if not adjacent(i, j)]
        for i, j in nonedges:
            common = sum(adjacent(i, k) and adjacent(j, k) for k in range(p))
            self.assertEqual(common, 3)
        scene, mode = _front().arts.v3()
        self.assertEqual(mode, 'bbox')
        self.assertEqual(scene.fill_frac, 0.86)
        lines = [item for item in scene.items if item[0] == 'line']
        dots = [item for item in scene.items if item[0] == 'dot']
        self.assertEqual(len(lines), 39)
        self.assertEqual(len(dots), 13)
        weights = {1: (0.78, 0.96, 0.75), 3: (0.40, 0.50, 0.20), 4: (0.30, 0.34, 0.0)}
        for (i, j), item in zip(edges, lines):
            step = min((i - j) % p, (j - i) % p)
            self.assertEqual((item[2], item[3], item[5]), weights[step])
        self.assertTrue(all(item[4] == 'ocCoverTitle' for item in dots))
        # The vertices are the thirteenth roots of unity, residue 0 at the top.
        angle = [maths.atan2(item[1][0, 1], item[1][0, 0]) for item in dots]
        self.assertAlmostEqual(angle[0], maths.pi / 2)

    def test_title_must_be_cormorant_semibold_at_64pt(self):
        class Font(dict):
            def get_object(self):return self
        class Contents:
            def __init__(self,size):self.size=size
            def get_data(self):return f'/F1 {self.size} Tf'.encode()
        class Page(dict):
            def __init__(self,size,font):
                super().__init__({'/Resources':{'/Font':{
                    '/F1':Font({'/BaseFont':font}),
                    '/F2':Font({'/BaseFont':'/CormorantGaramond-Regular'}),
                    '/F3':Font({'/BaseFont':'/CormorantGaramond-Medium'}),
                    '/F4':Font({'/BaseFont':'/FiraSans-Light'}),
                    '/F5':Font({'/BaseFont':'/FiraSans-Book'})}}})
                self.size=size
            def get_contents(self):return Contents(self.size)
        size=64*72/72.27
        check_font_sizes(Page(size,'/CormorantGaramond-SemiBold'))
        for font,size_ in [('/InterDisplay-Bold',size),('/CormorantGaramond-SemiBold',size*.9)]:
            with self.assertRaisesRegex(ValueError,'Cormorant Garamond SemiBold'):
                check_font_sizes(Page(size_,font))


class WireframeModelTest(unittest.TestCase):
    def test_smooth_binomial_surface_preserves_integer_probabilities(self):
        for n in (8,12,32):
            self.assertAlmostEqual(sum(binomial(n,k,.55) for k in range(n+1)),1.,places=12)
            for k in range(n+1):
                self.assertAlmostEqual(binomial(n,k,.55),math.comb(n,k)*.55**k*.45**(n-k),places=12)

    def test_hidden_surface_cells_and_renderer_stay_vector(self):
        scene=height_mesh(lambda x,y:math.exp(-3*(x*x+y*y)),n=7)
        text,info=render(scene)
        self.assertEqual(info['space'],'3D')
        self.assertEqual(info['opaque_surface_cells'],36)
        self.assertEqual(info['shared_camera'],settings()['camera'])
        self.assertEqual(info['hidden_lines'],'depth-tested-before-glow')
        self.assertEqual(info['glow'],'five-layer-vector-radiance')
        self.assertNotIn('includegraphics',text)
        self.assertNotIn('node[',text)

    def test_glow_cannot_restore_occluded_rear_wire(self):
        scene=Scene([[(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1),(-1,-1,1)],
                     [(-.5,0,0),(.5,0,0)]],faces=[0])
        segments,_=visible_edges(scene,lambda p:(10+10*p[0],10+10*p[1]),lambda p:p[2])
        self.assertTrue(segments)
        self.assertTrue(all(p[2]==1 for curve in segments for p in curve))

    def test_galton_lattice_has_real_probability_columns(self):
        galton=galton_lattice(n=10)
        self.assertEqual(len(galton.faces),55)
        # Galton's lattice is a branching triangle, not the former Gaussian-like hill.
        self.assertGreater(max(p[2] for c in galton for p in c),1.3)

    def test_symmetry_illustration_is_one_closed_icosahedral_mesh(self):
        scene=symmetry_mesh()
        self.assertEqual(len(scene),20*64)
        self.assertEqual(len(scene.faces),len(scene))
        self.assertTrue(all(curve[0]==curve[-1] for curve in scene))
        for curve in scene:
            for x,y,z in curve:self.assertLessEqual(math.sqrt(x*x+y*y+(z-.2)**2),.700001)


if __name__=='__main__':unittest.main()
