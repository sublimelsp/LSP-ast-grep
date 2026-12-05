from __future__ import annotations

from .right_pane import RightPane
from html import escape
from pathlib import Path
import sublime

PATTERN_IN_FOLDER = 'lsp_ast_grep_pattern_in_folder'
IGNORE_PATTERN_IN_FOLDER = 'lsp_ast_grep_ignore_pattern_in_folder'
PHANTOM_KEY = 'lsp_ast_grep_where_phantom'


def get_folders(window: sublime.Window, key: str) -> list[str]:
    folders = window.settings().get(key) or []
    return [str(f) for f in folders] if isinstance(folders, list) else []


def relative_folder_name(folder: str, window_folders: list[str]) -> str:
    for window_folder in window_folders:
        try:
            return str(Path(folder).relative_to(Path(window_folder).parent))
        except ValueError:
            pass
    return folder


def ignore_globs(window: sublime.Window) -> list[str]:
    globs: list[str] = []
    for folder in get_folders(window, IGNORE_PATTERN_IN_FOLDER):
        name = relative_folder_name(folder, window.folders()).lstrip('/')
        globs.extend(['--globs', f'!**/{name}/**'])
    return globs


def update_folder_phantoms(window: sublime.Window) -> None:
    pattern_view = RightPane.pattern_view(window)
    if not pattern_view:
        return
    pattern_view.erase_phantoms(PHANTOM_KEY)
    rows = [
        _phantom_row(window, 'Pattern in Folder', PATTERN_IN_FOLDER),
        _phantom_row(window, 'Ignore Pattern in Folder', IGNORE_PATTERN_IN_FOLDER),
    ]
    html = ''.join(row for row in rows if row)
    if not html:
        return

    def on_navigate(href: str) -> None:
        key, folder = href.split(':', 1)
        window.run_command('lsp_ast_grep_pattern_remove_folder', {'key': key, 'folder': folder})

    pattern_view.add_phantom(PHANTOM_KEY, sublime.Region(0, 0), html, sublime.LAYOUT_BLOCK, on_navigate)


def _phantom_row(window: sublime.Window, label: str, key: str) -> str:
    folders = get_folders(window, key)
    if not folders:
        return ''
    chips = " ".join(
        f'<span style="background-color: color(var(--foreground) alpha(0.20)); color: var(--foreground); '
        f'padding: 4px; border-radius: 10px; margin-right: 5px;">'
        f'{escape(relative_folder_name(f, window.folders()))} '
        f'<a href="{escape(key + ":" + f)}" style="color: var(--foreground); text-decoration: none;">×</a></span>'
        for f in folders
    )
    return f"<div style='color: color(var(--foreground) alpha(0.50)); padding: 4px 0; margin-bottom: 4px;'>{label}: {chips}</div>"
