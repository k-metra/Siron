"""
Console interface utilities for the To-Do Console application.
Provides colored output and user input handling.
"""

import os
import sys
from typing import List, Optional
from models import Priority, TaskStatus, Board, Task


# Color codes for console output
class Colors:
    # Reset
    RESET = '\033[0m'
    
    # Text colors
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    # Bright colors
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'
    
    # Background colors
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'
    
    # Text styles
    BOLD = '\033[1m'
    DIM = '\033[2m'
    UNDERLINE = '\033[4m'
    BLINK = '\033[5m'
    REVERSE = '\033[7m'
    STRIKETHROUGH = '\033[9m'


def enable_ansi_colors():
    """Enable ANSI color codes on Windows"""
    if sys.platform == "win32":
        os.system("color")


def clear_screen():
    """Clear the console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_colored(text: str, color: str = Colors.WHITE, style: str = "", end: str = "\n"):
    """Print colored text to console"""
    print(f"{style}{color}{text}{Colors.RESET}", end=end)


def print_header(text: str):
    """Print a styled header"""
    print_colored("=" * 60, Colors.CYAN, Colors.BOLD)
    print_colored(text.center(60), Colors.BRIGHT_CYAN, Colors.BOLD)
    print_colored("=" * 60, Colors.CYAN, Colors.BOLD)


def print_subheader(text: str):
    """Print a styled subheader"""
    print_colored("-" * 40, Colors.BLUE)
    print_colored(text.center(40), Colors.BRIGHT_BLUE, Colors.BOLD)
    print_colored("-" * 40, Colors.BLUE)


def print_error(text: str):
    """Print an error message"""
    print_colored(f"❌ ERROR: {text}", Colors.BRIGHT_RED, Colors.BOLD)


def print_success(text: str):
    """Print a success message"""
    print_colored(f"✅ SUCCESS: {text}", Colors.BRIGHT_GREEN, Colors.BOLD)


def print_warning(text: str):
    """Print a warning message"""
    print_colored(f"⚠️  WARNING: {text}", Colors.BRIGHT_YELLOW, Colors.BOLD)


def print_info(text: str):
    """Print an info message"""
    print_colored(f"ℹ️  INFO: {text}", Colors.BRIGHT_BLUE)


def get_priority_color(priority: Priority) -> str:
    """Get color for priority level"""
    priority_colors = {
        Priority.LOWEST: Colors.BRIGHT_BLACK,
        Priority.LOW: Colors.GREEN,
        Priority.MEDIUM: Colors.YELLOW,
        Priority.HIGH: Colors.BRIGHT_YELLOW,
        Priority.HIGHEST: Colors.RED
    }
    return priority_colors.get(priority, Colors.WHITE)


def get_status_color(status: TaskStatus) -> str:
    """Get color for task status"""
    status_colors = {
        TaskStatus.TODO: Colors.RED,
        TaskStatus.IN_PROGRESS: Colors.YELLOW,
        TaskStatus.COMPLETE: Colors.GREEN
    }
    return status_colors.get(status, Colors.WHITE)


def print_task(task: Task, show_details: bool = False):
    """Print a formatted task"""
    priority_color = get_priority_color(task.priority)
    status_color = get_status_color(task.status)
    
    # Task title with priority indicator
    priority_indicator = "🔴" if task.priority == Priority.HIGHEST else \
                        "🟠" if task.priority == Priority.HIGH else \
                        "🟡" if task.priority == Priority.MEDIUM else \
                        "🟢" if task.priority == Priority.LOW else "⚪"
    
    archived_indicator = " [ARCHIVED]" if task.archived else ""
    
    print_colored(f"  {priority_indicator} ", end="")
    print_colored(f"{task.title}", Colors.BRIGHT_WHITE, Colors.BOLD, end="")
    print_colored(f" ({task.priority.value})", priority_color, end="")
    print_colored(archived_indicator, Colors.BRIGHT_BLACK)
    
    if show_details:
        if task.description:
            print_colored(f"    📝 {task.description}", Colors.BRIGHT_BLACK)
        print_colored(f"    📊 Status: {task.status.value}", status_color)
        print_colored(f"    🆔 ID: {task.id[:8]}...", Colors.BRIGHT_BLACK)


def print_board_summary(board: Board):
    """Print a summary of a board"""
    todo_count = len(board.get_tasks_by_status(TaskStatus.TODO))
    progress_count = len(board.get_tasks_by_status(TaskStatus.IN_PROGRESS))
    complete_count = len(board.get_tasks_by_status(TaskStatus.COMPLETE))
    archived_count = len(board.get_archived_tasks())
    
    archived_indicator = " [ARCHIVED]" if board.archived else ""
    
    print_colored(f"📋 {board.name}", Colors.BRIGHT_CYAN, Colors.BOLD, end="")
    print_colored(archived_indicator, Colors.BRIGHT_BLACK)
    print_colored(f"   📝 To Do: {todo_count}", Colors.RED, end="")
    print_colored(f" | ⏳ In Progress: {progress_count}", Colors.YELLOW, end="")
    print_colored(f" | ✅ Complete: {complete_count}", Colors.GREEN, end="")
    if archived_count > 0:
        print_colored(f" | 📦 Archived: {archived_count}", Colors.BRIGHT_BLACK)
    else:
        print()


def print_board_columns(board: Board):
    """Print board in three columns layout"""
    todo_tasks = board.get_tasks_by_status(TaskStatus.TODO)
    progress_tasks = board.get_tasks_by_status(TaskStatus.IN_PROGRESS)
    complete_tasks = board.get_tasks_by_status(TaskStatus.COMPLETE)
    
    # Column headers
    print_colored("┌─" + "─" * 18 + "─┬─" + "─" * 18 + "─┬─" + "─" * 18 + "─┐", Colors.CYAN)
    print_colored("│", Colors.CYAN, end="")
    print_colored("    TO DO".center(20), Colors.RED, Colors.BOLD, end="")
    print_colored("│", Colors.CYAN, end="")
    print_colored("  IN PROGRESS".center(20), Colors.YELLOW, Colors.BOLD, end="")
    print_colored("│", Colors.CYAN, end="")
    print_colored("   COMPLETE".center(20), Colors.GREEN, Colors.BOLD, end="")
    print_colored("│", Colors.CYAN)
    print_colored("├─" + "─" * 18 + "─┼─" + "─" * 18 + "─┼─" + "─" * 18 + "─┤", Colors.CYAN)
    
    # Find the maximum number of tasks in any column
    max_tasks = max(len(todo_tasks), len(progress_tasks), len(complete_tasks))
    
    # Print tasks in columns
    for i in range(max_tasks):
        print_colored("│", Colors.CYAN, end="")
        
        # To Do column
        if i < len(todo_tasks):
            task = todo_tasks[i]
            title = task.title[:16] + "..." if len(task.title) > 19 else task.title
            priority_color = get_priority_color(task.priority)
            print_colored(f" {title}".ljust(20), priority_color, end="")
        else:
            print(" " * 20, end="")
        
        print_colored("│", Colors.CYAN, end="")
        
        # In Progress column
        if i < len(progress_tasks):
            task = progress_tasks[i]
            title = task.title[:16] + "..." if len(task.title) > 19 else task.title
            priority_color = get_priority_color(task.priority)
            print_colored(f" {title}".ljust(20), priority_color, end="")
        else:
            print(" " * 20, end="")
        
        print_colored("│", Colors.CYAN, end="")
        
        # Complete column
        if i < len(complete_tasks):
            task = complete_tasks[i]
            title = task.title[:16] + "..." if len(task.title) > 19 else task.title
            priority_color = get_priority_color(task.priority)
            print_colored(f" {title}".ljust(20), priority_color, end="")
        else:
            print(" " * 20, end="")
        
        print_colored("│", Colors.CYAN)
    
    print_colored("└─" + "─" * 18 + "─┴─" + "─" * 18 + "─┴─" + "─" * 18 + "─┘", Colors.CYAN)


def get_user_input(prompt: str, default: str = None) -> str:
    """Get user input with optional default value"""
    if default:
        display_prompt = f"{prompt} [{default}]: "
    else:
        display_prompt = f"{prompt}: "
    
    print_colored(display_prompt, Colors.BRIGHT_WHITE, end="")
    user_input = input().strip()
    
    if not user_input and default:
        return default
    return user_input


def get_user_choice(prompt: str, choices: List[str], default: int = None) -> int:
    """Get user choice from a list of options"""
    while True:
        print_colored(prompt, Colors.BRIGHT_WHITE)
        for i, choice in enumerate(choices, 1):
            if default and i == default:
                print_colored(f"  {i}. {choice} (default)", Colors.BRIGHT_CYAN)
            else:
                print_colored(f"  {i}. {choice}", Colors.WHITE)
        
        try:
            choice_input = input("\nEnter your choice: ").strip()
            if not choice_input and default:
                return default
            
            choice_num = int(choice_input)
            if 1 <= choice_num <= len(choices):
                return choice_num
            else:
                print_error(f"Please enter a number between 1 and {len(choices)}")
        except ValueError:
            print_error("Please enter a valid number")


def confirm_action(prompt: str, default: bool = False) -> bool:
    """Get yes/no confirmation from user"""
    default_text = " [Y/n]" if default else " [y/N]"
    while True:
        print_colored(f"{prompt}{default_text}: ", Colors.BRIGHT_YELLOW, end="")
        response = input().strip().lower()
        
        if not response:
            return default
        elif response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        else:
            print_error("Please enter 'y' for yes or 'n' for no")


def pause():
    """Pause execution until user presses Enter"""
    print_colored("\nPress Enter to continue...", Colors.BRIGHT_BLACK, end="")
    input()