from __future__ import annotations

from LSP.plugin import LspPlugin
from LSP.plugin import OnPreStartContext
from LSP.plugin import PluginStartError
from lsp_utils import NodeManager
from pathlib import Path
from sublime_lib import ResourcePath
from typing import final
from typing_extensions import override


def plugin_loaded() -> None:
    LspAstGrep.register()


def plugin_unloaded() -> None:
    LspAstGrep.unregister()


@final
class LspAstGrep(LspPlugin):

    @classmethod
    @override
    def on_pre_start_async(cls, context: OnPreStartContext) -> None:
        config_name = context.configuration.settings.get('astGrep.configurationPath') or 'sgconfig.yml'
        if not context.workspace_folders or not find_config(context.workspace_folders[0].path, config_name):
            raise PluginStartError(f"[LSP-ast-grep] Not started because {config_name} was not found.")
        package_name = cls.plugin_storage_path.name
        NodeManager.on_pre_start_async(
            context,
            cls.plugin_storage_path,
            ResourcePath('Packages', package_name, 'server'),
            Path('node_modules', '@ast-grep', 'cli', 'ast-grep'),
            node_version_requirement='>=18',
        )


def find_config(start_path: str, config_name: str) -> Path | None:
    """
    Traverses up the directory tree starting from start_path to find config_name.
    Returns the Path object if found, otherwise None.
    """
    current = Path(start_path).resolve()
    while True:
        target = (current / config_name).resolve()
        if target.is_file():
            return target
        parent = current.parent
        if parent == current:
            break
        current = parent
    return None
