"""Main CLI application for VoxTools."""

from __future__ import annotations

import json
from typing import Any, Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from vox_tools import __version__
from vox_tools.core.operations import OPERATIONS, load_plugin
from vox_tools.core.plugin import registry
from vox_tools.core.settings import Settings

# Initialize console
console = Console()

# Create the main Typer app
app = typer.Typer(
    name="voxtools",
    help="Cross-platform Swiss-army developer toolkit with CLI, TUI, GUI, and plugins",
    no_args_is_help=True,
    rich_markup_mode="rich",
)

# Global settings
settings = Settings.load_from_file()


@app.command()
def version() -> None:
    """Show version information."""
    console.print(f"VoxTools v{__version__}")


@app.command()
def list_plugins() -> None:
    """List all available plugins."""
    # Discover and register plugins
    registry.discover_plugins()
    plugins = registry.list_plugins()

    if not plugins:
        console.print("[yellow]No plugins found[/yellow]")
        return

    console.print("\n[bold]Available Plugins:[/bold]\n")

    for plugin in plugins:
        panel = Panel(
            f"[bold]{plugin.name}[/bold] v{plugin.version}\n{plugin.summary}",
            title=f"Plugin: {plugin.name}",
            border_style="blue",
        )
        console.print(panel)


def _emit(payload: dict[str, Any], as_json: bool, code: int = 0) -> None:
    if as_json:
        typer.echo(json.dumps(payload, ensure_ascii=False))
    elif payload["ok"]:
        data = payload.get("data")
        if isinstance(data, str):
            typer.echo(data)
        else:
            console.print_json(json.dumps(payload.get("data", payload), default=str))
    else:
        console.print(f"[red]{payload['reason']}[/red]")
        console.print(f"Next: [bold]{payload['next']}[/bold]")
    if code:
        raise typer.Exit(code)


RUN_ARGS = typer.Argument(None, help="Operation arguments")


@app.command()
def run(
    plugin: Optional[str] = typer.Argument(None, help="Plugin name, e.g. crypto"),
    operation: Optional[str] = typer.Argument(None, help="Operation name, e.g. hash"),
    args: Optional[list[str]] = RUN_ARGS,
    as_json: bool = typer.Option(
        False, "--json", help="Emit one JSON object on stdout for scripts and agents"
    ),
) -> None:
    """Run a plugin operation, or list operations when none is given."""
    if plugin is None:
        catalog = {
            name: [op.usage() for op in ops.values()]
            for name, ops in OPERATIONS.items()
        }
        _emit({"ok": True, "data": catalog}, as_json)
        return

    ops = OPERATIONS.get(plugin)
    if ops is None:
        _emit(
            {
                "ok": False,
                "class": "unknown_plugin",
                "reason": f"No runnable plugin named '{plugin}'",
                "next": "voxtools run",
            },
            as_json,
            2,
        )
        return

    if operation is None:
        listing = [{"usage": op.usage(), "summary": op.summary} for op in ops.values()]
        _emit({"ok": True, "plugin": plugin, "data": listing}, as_json)
        return

    op = ops.get(operation)
    values = list(args or [])
    if op is None or not op.accepts(len(values)):
        reason = (
            f"Unknown operation '{operation}' for plugin '{plugin}'"
            if op is None
            else f"Usage: voxtools run {plugin} {op.usage()}"
        )
        _emit(
            {
                "ok": False,
                "class": "bad_arguments",
                "reason": reason,
                "next": f"voxtools run {plugin}",
            },
            as_json,
            2,
        )
        return

    try:
        data = op.call(load_plugin(plugin), values)
    except Exception as e:
        _emit(
            {
                "ok": False,
                "class": "operation_failed",
                "reason": str(e),
                "next": f"voxtools run {plugin}",
            },
            as_json,
            1,
        )
        return

    _emit({"ok": True, "plugin": plugin, "operation": operation, "data": data}, as_json)


@app.command()
def info() -> None:
    """Show VoxTools information."""
    info_text = Text()
    info_text.append("VoxTools\n", style="bold blue")
    info_text.append(f"Version: {__version__}\n")
    info_text.append(
        "A modern, cross-platform Swiss-army toolkit for developers and makers\n\n"
    )

    info_text.append("Features:\n", style="bold")
    info_text.append("• CLI interface with rich output\n")
    info_text.append("• TUI dashboard (voxtools tui)\n")
    info_text.append("• GUI application (voxtools gui)\n")
    info_text.append("• Plugin architecture for extensibility\n")
    info_text.append("• Cross-platform support\n")
    info_text.append("• Theme support (system/light/dark)\n\n")

    info_text.append("Quick Start:\n", style="bold")
    info_text.append("voxtools list-plugins    # List available plugins\n")
    info_text.append("voxtools tui             # Launch TUI dashboard\n")
    info_text.append("voxtools gui             # Launch GUI application\n")

    panel = Panel(info_text, title="VoxTools Information", border_style="green")
    console.print(panel)


@app.command()
def tui() -> None:
    """Launch the TUI dashboard."""
    from apps.tui.main import main as tui_main

    tui_main()


@app.command()
def gui() -> None:
    """Launch the GUI application."""
    from apps.gui.main import main as gui_main

    gui_main()


if __name__ == "__main__":
    app()
