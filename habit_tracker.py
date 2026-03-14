#!/usr/bin/env python3

import json
import os
import calendar
from datetime import datetime, timedelta
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()

DATA_FILE = os.path.expanduser("~/.habit_tracker.json")


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"habits": []}


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def get_week_dates():
    today = datetime.now().date()
    return [(today - timedelta(days=6 - i)) for i in range(7)]


def get_month_dates():
    today = datetime.now().date()
    num_days = calendar.monthrange(today.year, today.month)[1]
    return [today.replace(day=d) for d in range(1, num_days + 1)]


def date_key(date):
    return date.strftime("%Y-%m-%d")


def display_tracker(data):
    dates = get_week_dates()
    today = datetime.now().date()

    console.clear()
    console.print(Panel("[bold magenta]  HABIT TRACKER  [/bold magenta]", expand=False))

    if not data["habits"]:
        console.print("[dim]No habits yet. Type [bold]add[/bold] to create your first one.[/dim]\n")
        return

    table = Table(box=box.ROUNDED, show_header=True, header_style="bold cyan", expand=False)
    table.add_column("Habit", style="bold white", min_width=22)

    for date in dates:
        day_name = date.strftime("%a")
        day_num = date.strftime("%d")
        label = f"{day_name}\n{day_num}"
        style = "bold yellow" if date == today else "cyan"
        table.add_column(label, justify="center", style=style, min_width=5)

    for habit in data["habits"]:
        row = [habit["name"]]
        for date in dates:
            key = date_key(date)
            done = habit.get("completions", {}).get(key, False)
            row.append("[green]✓[/green]" if done else "[dim][ ][/dim]")
        table.add_row(*row)

    console.print(table)
    console.print("\n[dim]Type [bold white]help[/bold white] for a list of commands | [bold white]month[/bold white] for monthly view[/dim]\n")


def display_month(data):
    dates = get_month_dates()
    today = datetime.now().date()
    month_label = today.strftime("%B %Y")

    console.clear()
    console.print(Panel(
        f"[bold magenta]  HABIT TRACKER  [/bold magenta]  [dim]|  {month_label}[/dim]",
        expand=False
    ))

    if not data["habits"]:
        console.print("[dim]No habits yet. Type [bold]add[/bold] to create your first one.[/dim]\n")
        return

    table = Table(box=box.SIMPLE, show_header=True, header_style="bold cyan",
                  expand=False, padding=(0, 0))
    table.add_column("Habit", style="bold white", min_width=20, no_wrap=True)

    for date in dates:
        day_num = str(date.day)
        if date == today:
            style = "bold yellow"
        elif date > today:
            style = "dim"
        else:
            style = "cyan"
        table.add_column(day_num, justify="center", style=style, min_width=2, max_width=2)

    for habit in data["habits"]:
        row = [habit["name"]]
        for date in dates:
            key = date_key(date)
            done = habit.get("completions", {}).get(key, False)
            if date > today:
                row.append("[dim]·[/dim]")
            elif done:
                row.append("[green]✓[/green]")
            else:
                row.append("[dim]·[/dim]")
        table.add_row(*row)

    console.print(table)
    console.print("\n[dim]Type [bold white]help[/bold white] for a list of commands | [bold white]month[/bold white] to go back to week view[/dim]\n")


def refresh(data, view):
    if view == "month":
        display_month(data)
    else:
        display_tracker(data)


def show_help():
    console.print(Panel(
        "[bold cyan]COMMANDS[/bold cyan]\n\n"
        "[bold yellow]add[/bold yellow]          Add a new habit\n"
        "[bold yellow]delete[/bold yellow]       Delete a habit\n"
        "[bold yellow]check[/bold yellow]        Mark a habit as done today\n"
        "[bold yellow]uncheck[/bold yellow]      Unmark a habit for today\n"
        "[bold yellow]month[/bold yellow]        Toggle between week and month view\n"
        "[bold yellow]export[/bold yellow]       Export your data to a file\n"
        "[bold yellow]import[/bold yellow]       Import data from a file\n"
        "[bold yellow]help[/bold yellow]         Show this help menu\n"
        "[bold yellow]quit[/bold yellow]         Exit the app",
        title="Help",
        expand=False
    ))


def add_habit(data):
    name = console.input("[bold green]Habit name:[/bold green] ").strip()
    if not name:
        console.print("[red]Name cannot be empty.[/red]")
        return
    for h in data["habits"]:
        if h["name"].lower() == name.lower():
            console.print("[red]That habit already exists.[/red]")
            return
    data["habits"].append({"name": name, "completions": {}})
    save_data(data)
    console.print(f"[green]✓ Added:[/green] {name}")


def delete_habit(data):
    if not data["habits"]:
        console.print("[yellow]No habits to delete.[/yellow]")
        return
    for i, h in enumerate(data["habits"], 1):
        console.print(f"  [bold]{i}.[/bold] {h['name']}")
    choice = console.input("[bold red]Enter number to delete (or 'cancel'):[/bold red] ").strip()
    if choice.lower() == "cancel":
        return
    try:
        idx = int(choice) - 1
        removed = data["habits"].pop(idx)
        save_data(data)
        console.print(f"[green]✓ Deleted:[/green] {removed['name']}")
    except (ValueError, IndexError):
        console.print("[red]Invalid selection.[/red]")


def toggle_habit(data, mark_done):
    if not data["habits"]:
        console.print("[yellow]No habits yet.[/yellow]")
        return
    today = date_key(datetime.now().date())
    for i, h in enumerate(data["habits"], 1):
        status = "[green]✓[/green]" if h.get("completions", {}).get(today) else "[dim][ ][/dim]"
        console.print(f"  [bold]{i}.[/bold] {status} {h['name']}")
    action = "check" if mark_done else "uncheck"
    choice = console.input(f"[bold]Enter number to {action} (or 'cancel'):[/bold] ").strip()
    if choice.lower() == "cancel":
        return
    try:
        idx = int(choice) - 1
        habit = data["habits"][idx]
        if "completions" not in habit:
            habit["completions"] = {}
        habit["completions"][today] = mark_done
        save_data(data)
        if mark_done:
            console.print(f"[green]✓ Done:[/green] {habit['name']}")
        else:
            console.print(f"[yellow]✗ Unmarked:[/yellow] {habit['name']}")
    except (ValueError, IndexError):
        console.print("[red]Invalid selection.[/red]")


def export_data(data):
    filename = console.input("[bold]Export filename (default: habits_export.json):[/bold] ").strip()
    if not filename:
        filename = "habits_export.json"
    if not filename.endswith(".json"):
        filename += ".json"
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    console.print(f"[green]✓ Exported to:[/green] {filename}")


def import_data(data):
    filename = console.input("[bold]Import filename:[/bold] ").strip()
    if not os.path.exists(filename):
        console.print(f"[red]File not found: {filename}[/red]")
        return
    try:
        with open(filename, "r") as f:
            imported = json.load(f)
        data["habits"] = imported.get("habits", [])
        save_data(data)
        console.print(f"[green]✓ Imported from:[/green] {filename}")
    except json.JSONDecodeError:
        console.print("[red]Invalid file format.[/red]")


def main():
    data = load_data()
    view = "week"
    refresh(data, view)

    while True:
        try:
            cmd = console.input("[bold cyan]>[/bold cyan] ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            console.print("\n[dim]Goodbye![/dim]")
            break

        if cmd in ("quit", "q", "exit"):
            console.print("[dim]Goodbye![/dim]")
            break
        elif cmd in ("help", "h", "?"):
            show_help()
        elif cmd in ("month", "m"):
            view = "month" if view == "week" else "week"
            refresh(data, view)
        elif cmd in ("add", "a"):
            add_habit(data)
            refresh(data, view)
        elif cmd in ("delete", "del", "d"):
            delete_habit(data)
            refresh(data, view)
        elif cmd in ("check", "c"):
            toggle_habit(data, mark_done=True)
            refresh(data, view)
        elif cmd in ("uncheck", "u"):
            toggle_habit(data, mark_done=False)
            refresh(data, view)
        elif cmd in ("export", "e"):
            export_data(data)
        elif cmd in ("import", "i"):
            import_data(data)
            refresh(data, view)
        elif cmd == "":
            refresh(data, view)
        else:
            console.print(f"[red]Unknown command:[/red] {cmd} — type [bold]help[/bold] for options")


if __name__ == "__main__":
    main()
