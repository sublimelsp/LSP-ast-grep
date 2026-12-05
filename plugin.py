from __future__ import annotations

from LSP.plugin import IsApplicableContext
from LSP.plugin import LspPlugin
from LSP.plugin import OnPreStartContext
from lsp_utils import NodeManager
from pathlib import Path
from sublime_lib import ResourcePath


def plugin_loaded() -> None:
    LspAstGrep.register()


def plugin_unloaded() -> None:
    LspAstGrep.unregister()


SERVER_BINARY = Path('node_modules', '@ast-grep', 'cli', 'ast-grep')


class LspAstGrep(LspPlugin):
    _binary_path: str | None = None

    @classmethod
    def is_applicable_async(cls, context: IsApplicableContext) -> bool:
        if not super().is_applicable_async(context) or not context.workspace_folders:
            return False
        config_name = context.configuration.settings.get('astGrep.configurationPath') or 'sgconfig.yml'
        return find_config(context.workspace_folders[0].path, config_name) is not None

    @classmethod
    def on_pre_start_async(cls, context: OnPreStartContext) -> None:
        NodeManager.on_pre_start_async(
            context,
            cls.plugin_storage_path,
            cls._server_resource_path(),
            SERVER_BINARY,
            node_version_requirement='*',
        )
        cls._binary_path = context.variables['server_path']

    @classmethod
    def binary_path(cls) -> str:
        """
        Path to the ast-grep binary used by the CLI features.

        Installs the server on first use if the language server hasn't started yet. Blocking, call off the main thread.
        """
        if not cls._binary_path:
            node_runner = NodeManager.resolve(cls.plugin_storage_path.name, '*')
            server_directory = node_runner.install_versioned_project_dependencies(
                cls._server_resource_path(), cls.plugin_storage_path)
            cls._binary_path = str(server_directory / SERVER_BINARY)
        return cls._binary_path

    @classmethod
    def _server_resource_path(cls) -> ResourcePath:
        return ResourcePath('Packages', cls.plugin_storage_path.name, 'server')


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
