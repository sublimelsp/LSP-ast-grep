from __future__ import annotations

from .ast_grep.folders import get_folders
from .ast_grep.folders import IGNORE_PATTERN_IN_FOLDER
from .ast_grep.folders import PATTERN_IN_FOLDER
from .ast_grep.folders import update_folder_phantoms
import sublime
import sublime_plugin


def plugin_loaded() -> None:
    for window in sublime.windows():
        update_folder_phantoms(window)


class LspAstGrepPatternInFolderCommand(sublime_plugin.WindowCommand):
    def run(self, dirs: list[str] | None = None) -> None:
        if not dirs:
            return
        old = get_folders(self.window, PATTERN_IN_FOLDER)
        self.window.settings().set(PATTERN_IN_FOLDER, list(set([*old, *dirs])))
        self.window.run_command('lsp_ast_grep_open')


class LspAstGrepIgnorePatternInFolderCommand(sublime_plugin.WindowCommand):
    def run(self, dirs: list[str] | None = None) -> None:
        if not dirs:
            return
        old = get_folders(self.window, IGNORE_PATTERN_IN_FOLDER)
        self.window.settings().set(IGNORE_PATTERN_IN_FOLDER, list(set([*old, *dirs])))
        self.window.run_command('lsp_ast_grep_open')


class LspAstGrepPatternRemoveFolderCommand(sublime_plugin.WindowCommand):
    def run(self, key: str, folder: str) -> None:
        folders = [f for f in get_folders(self.window, key) if f != folder]
        self.window.settings().set(key, folders)
        update_folder_phantoms(self.window)


class LspAstGrepPatternClearFoldersCommand(sublime_plugin.WindowCommand):
    def run(self) -> None:
        self.window.settings().set(PATTERN_IN_FOLDER, [])
        update_folder_phantoms(self.window)

    def is_visible(self):
        return len(get_folders(self.window, PATTERN_IN_FOLDER)) > 0


class LspAstGrepIgnorePatternClearFoldersCommand(sublime_plugin.WindowCommand):
    def run(self) -> None:
        self.window.settings().set(IGNORE_PATTERN_IN_FOLDER, [])
        update_folder_phantoms(self.window)

    def is_visible(self):
        return len(get_folders(self.window, IGNORE_PATTERN_IN_FOLDER)) > 0
