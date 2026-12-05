from __future__ import annotations

import sublime
import sublime_plugin


class LspAstGrepSetPatternStrictnessSmartCommand(sublime_plugin.WindowCommand):
    def __init__(self, window: sublime.Window) -> None:
        super().__init__(window)
        window.settings().setdefault('lsp_ast_grep_strictness', 'smart')

    def run(self):
        self.window.settings().set('lsp_ast_grep_strictness', 'smart')

    def is_checked(self) -> bool:
        return self.window.settings().get('lsp_ast_grep_strictness') == 'smart'


class LspAstGrepSetPatternStrictnessCstCommand(sublime_plugin.WindowCommand):
    def run(self):
        self.window.settings().set('lsp_ast_grep_strictness', 'cst')

    def is_checked(self) -> bool:
        return self.window.settings().get('lsp_ast_grep_strictness') == 'cst'


class LspAstGrepSetPatternStrictnessAstCommand(sublime_plugin.WindowCommand):
    def run(self):
        self.window.settings().set('lsp_ast_grep_strictness', 'ast')

    def is_checked(self) -> bool:
        return self.window.settings().get('lsp_ast_grep_strictness') == 'ast'

class LspAstGrepSetPatternStrictnessRelaxedCommand(sublime_plugin.WindowCommand):
    def run(self):
        self.window.settings().set('lsp_ast_grep_strictness', 'relaxed')

    def is_checked(self) -> bool:
        return self.window.settings().get('lsp_ast_grep_strictness') == 'relaxed'

class LspAstGrepSetPatternStrictnessSignatureCommand(sublime_plugin.WindowCommand):
    def run(self):
        self.window.settings().set('lsp_ast_grep_strictness', 'signature')

    def is_checked(self) -> bool:
        return self.window.settings().get('lsp_ast_grep_strictness') == 'signature'
