"""Avgrenset sRGB-kontrastkontroll av konfigurerte tekst-/bakgrunnspar.

Caption-opasitet 0,6 er kontrollert i installert Streamlit 1.67.0.
Dette tester ikke andre komponenter, diagramfarger eller faktisk CSS.
"""
from pathlib import Path
from importlib.metadata import version
import tomllib


def rgb(value):
    return tuple(int(value[i:i + 2], 16) / 255 for i in (1, 3, 5))


def luminance(color):
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
              for c in color]
    return sum(c * weight for c, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(foreground, background):
    light, dark = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def main():
    installed = version('streamlit')
    if installed != '1.67.0':
        raise SystemExit(
            f'Streamlit {installed}: kontroller caption-opasitet i denne '
            'versjonen før beregningen brukes. Verifisert versjon: 1.67.0.'
        )
    config = Path(__file__).resolve().parents[1] / '.streamlit' / 'config.toml'
    themes = tomllib.loads(config.read_text(encoding='utf-8'))['theme']
    for name in ('light', 'dark'):
        foreground = rgb(themes[name]['textColor'])
        background = rgb(themes[name]['backgroundColor'])
        for label, opacity in (('body', 1.0), ('caption', 0.6)):
            composed = tuple(f * opacity + b * (1 - opacity)
                             for f, b in zip(foreground, background))
            ratio = contrast(composed, background)
            print(f'{name} {label}: {ratio:.2f}:1')
            if ratio < 4.5:
                raise SystemExit(f'{name} {label} is below 4.5:1')


if __name__ == '__main__':
    main()
