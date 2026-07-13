from rich import print
from rich.panel import Panel
from state import ConversationState


def print_title(title: str):
    """Print a formatted section title."""
    print(f"\n[bold cyan]{'=' * 60}[/bold cyan]")
    print(f"[bold yellow]{title}[/bold yellow]")
    print(f"[bold cyan]{'=' * 60}[/bold cyan]\n")


def print_speaker(name: str, message: str):
    """Print a speaker's message inside a panel."""

    colors = {
        "Boyfriend": "blue",
        "Girlfriend": "magenta",
        "Judge": "green",
        "Analyzer": "yellow",
    }

    print(
        Panel(
            message,
            title=name,
            border_style=colors.get(name, "white"),
            expand=False,
        )
    )


def print_analyzer_result(state: ConversationState):
    """Display the analyzer's decision."""

    print_title("Situation Analysis")

    print(f"[bold]Situation:[/bold] {state.situation}")
    print(f"[bold]Starter:[/bold] {state.starter}")
    print(f"[bold]Issue Owner:[/bold] {state.issue_owner}")
    print(f"[bold]Summary:[/bold] {state.summary}")


def print_final_report(state: ConversationState):
    """Display the final result."""

    print_title("Final Verdict")

    print(f"[bold]Status:[/bold] {state.status}")
    print(f"[bold]Verdict:[/bold] {state.verdict}")