"""Görünüm yardımcıları: renkli çıktı ve fonksiyonun büyüyen satırlarını gösterme.

Bu dosya LLM konusu değil; notebook'taki çıktıları okunaklı yapmak için var.
"""
import difflib
import html
import inspect

from IPython.display import HTML, display

# ── Renkli yazı (ANSI kodları; VS Code ve Jupyter çıktısında çalışır) ──
_CODES = {"gray": "90", "red": "31", "green": "32", "yellow": "33", "blue": "34", "magenta": "35", "cyan": "36"}


def color(text, name, bold=False):
    return f"\033[{_CODES[name]}{';1' if bold else ''}m{text}\033[0m"


def gray(t): return color(t, "gray")
def green(t): return color(t, "green", True)
def red(t): return color(t, "red", True)
def yellow(t): return color(t, "yellow", True)
def blue(t): return color(t, "blue", True)


def header(text):
    print(color(f"\n── {text} ──", "cyan", True))


# ── Mesaj listesini rollere göre renkli yazdırma ──
_ROLE_COLORS = {"system": "magenta", "user": "blue", "assistant": "green", "tool": "yellow"}


def show_messages(messages):
    for i, m in enumerate(messages):
        role = m["role"] if isinstance(m, dict) else m.role
        content = m["content"] if isinstance(m, dict) else m.content
        print(f"{i}. " + color(f"{role:<10}", _ROLE_COLORS.get(role, "gray"), True) + f" {content}")


# ── Fonksiyon büyüdükçe: yeni satırlar yeşil, değişen satırlar kırmızı, eskiler soluk ──
_PREVIOUS = {}


def diff(func):
    name = func.__name__
    try:
        source = inspect.getsource(func)
    except (OSError, TypeError):
        print(gray(f"({name}() kaynağı okunamadı)"))
        return
    previous = _PREVIOUS.get(name)
    _PREVIOUS[name] = source
    if previous is None:
        print(gray(f"{name}() ilk hali kaydedildi. Fonksiyon büyüdükçe yeni satırlar yeşil görünecek."))
        return

    lines, added, removed = [], 0, 0
    for s in difflib.ndiff(previous.splitlines(), source.splitlines()):
        code, text = s[:2], html.escape(s[2:]) or " "
        if code == "? ":
            continue
        if code == "+ ":
            added += 1
            lines.append(f'<div style="background:#1E5A3C;color:#DDF7E8">+ {text}</div>')
        elif code == "- ":
            removed += 1
            lines.append(f'<div style="background:#5A1E25;color:#F2C2C8;text-decoration:line-through">- {text}</div>')
        else:
            lines.append(f'<div style="color:#7F8BA6">  {text}</div>')

    top = (f'<div style="color:#F7A766;font-weight:bold;margin-bottom:8px;font-family:inherit">'
           f'{name}() büyüdü · <span style="color:#7EE2A8">+{added} yeni</span> · '
           f'<span style="color:#F59AA5">−{removed} değişen</span> · <span style="color:#7F8BA6">soluk: aynı kalan</span></div>')
    display(HTML(
        '<div style="font-family:Consolas,\'JetBrains Mono\',monospace;font-size:13px;line-height:1.55;'
        'background:#13203A;border-radius:10px;padding:12px 14px;white-space:pre;overflow-x:auto">'
        + top + "".join(lines) + "</div>"))
