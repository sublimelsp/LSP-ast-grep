from __future__ import annotations

from LSP.plugin import IsApplicableContext
from LSP.plugin import LspPlugin
from LSP.plugin import OnPreStartContext
from lsp_utils import NodeManager
from pathlib import Path
from sublime_lib import ResourcePath
from typing import final
from typing_extensions import override


def plugin_loaded() -> None:
    LspAstGrep.register()


def plugin_unloaded() -> None:
    LspAstGrep.unregister()


SERVER_BINARY = Path('node_modules', '@ast-grep', 'cli', 'ast-grep')


@final
class LspAstGrep(LspPlugin):
    _binary_path: str | None = None

    @classmethod
    @override
    def is_applicable_async(cls, context: IsApplicableContext) -> bool:
        if not super().is_applicable_async(context) or not context.workspace_folders:
            return False
        config_name = context.configuration.settings.get('astGrep.configurationPath') or 'sgconfig.yml'
        return find_config(context.workspace_folders[0].path, config_name) is not None

    @classmethod
    @override
    def on_pre_start_async(cls, context: OnPreStartContext) -> None:
        package_name = cls.plugin_storage_path.name
        NodeManager.on_pre_start_async(
            context,
            cls.plugin_storage_path,
            ResourcePath('Packages', package_name, 'server'),
            SERVER_BINARY,
            node_version_requirement='>=18',
        )
        cls._binary_path = context.variables['server_path']

    @classmethod
    def binary_path(cls) -> str:
        """Path to the ast-grep binary used by the CLI features."""
        if not cls._binary_path:
            raise RuntimeError("[LSP-ast-grep] ast-grep is not installed yet. Open a supported file to install it.")
        return cls._binary_path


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
