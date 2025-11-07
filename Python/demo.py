"""
Demo script to show the To-Do Console interface without user interaction.
This creates sample data and displays the interface elements.
"""

from models import Task, Board, Priority, TaskStatus
from data_manager import DataManager
from console_utils import *
import os


def create_demo_data():
    """Create sample data for demonstration"""
    # Clean up any existing demo data
    demo_file = "demo_todo_data.json"
    if os.path.exists(demo_file):
        os.remove(demo_file)
    
    dm = DataManager(demo_file)
    
    # Create sample boards
    work_board = dm.create_board("Work Projects")
    personal_board = dm.create_board("Personal Tasks")
    study_board = dm.create_board("Study Schedule")
    
    # Add tasks to work board
    work_tasks = [
        Task("Complete quarterly report", "Finish Q4 analytics report", Priority.HIGH, TaskStatus.IN_PROGRESS),
        Task("Team meeting preparation", "Prepare slides for Monday meeting", Priority.MEDIUM, TaskStatus.TODO),
        Task("Code review", "Review pull requests from team", Priority.MEDIUM, TaskStatus.TODO),
        Task("Deploy new feature", "Push latest updates to production", Priority.HIGHEST, TaskStatus.COMPLETE),
        Task("Update documentation", "Update API documentation", Priority.LOW, TaskStatus.COMPLETE),
    ]
    
    for task in work_tasks:
        dm.add_task_to_board(work_board.id, task)
    
    # Add tasks to personal board
    personal_tasks = [
        Task("Grocery shopping", "Buy ingredients for the week", Priority.MEDIUM, TaskStatus.TODO),
        Task("Exercise routine", "Complete 30-min workout", Priority.HIGH, TaskStatus.IN_PROGRESS),
        Task("Read book", "Finish 'Clean Code' chapter 5", Priority.LOW, TaskStatus.TODO),
        Task("Call family", "Weekly check-in call", Priority.MEDIUM, TaskStatus.COMPLETE),
    ]
    
    for task in personal_tasks:
        dm.add_task_to_board(personal_board.id, task)
    
    # Add tasks to study board
    study_tasks = [
        Task("Python project", "Complete To-Do Console application", Priority.HIGHEST, TaskStatus.COMPLETE),
        Task("Database theory", "Study normalization concepts", Priority.HIGH, TaskStatus.IN_PROGRESS),
        Task("Math homework", "Complete calculus assignment", Priority.MEDIUM, TaskStatus.TODO),
        Task("Research paper", "Start research on AI applications", Priority.LOW, TaskStatus.TODO),
    ]
    
    for task in study_tasks:
        dm.add_task_to_board(study_board.id, task)
    
    # Archive some tasks for demo
    dm.archive_task(work_board.id, work_tasks[4].id)
    dm.archive_task(personal_board.id, personal_tasks[3].id)
    
    return dm


def show_demo_interface():
    """Display the demo interface"""
    enable_ansi_colors()
    clear_screen()
    
    # Create demo data
    dm = create_demo_data()
    boards = dm.get_active_boards()
    
    # Show main header
    print_header("🎯 TO-DO CONSOLE - TRELLO CLONE DEMO")
    print_colored("This is a demonstration of the To-Do Console interface", Colors.BRIGHT_WHITE)
    print()
    
    # Show boards overview
    print_subheader("📋 Active Boards Overview")
    for board in boards:
        print_board_summary(board)
    print()
    
    # Show detailed view of the first board
    if boards:
        work_board = boards[0]
        print_header(f"📋 DETAILED VIEW: {work_board.name}")
        print_board_columns(work_board)
        print()
        
        # Show task details
        print_subheader("📝 Task Details Example")
        active_tasks = work_board.get_active_tasks()
        if active_tasks:
            print_colored("Sample task with full details:", Colors.BRIGHT_CYAN)
            print_task(active_tasks[0], show_details=True)
        print()
        
        # Show archived tasks
        archived_tasks = work_board.get_archived_tasks()
        if archived_tasks:
            print_subheader("📦 Archived Tasks")
            for task in archived_tasks:
                print_task(task)
            print()
    
    # Show color legend
    print_subheader("🎨 Priority Color Legend")
    priorities = [Priority.HIGHEST, Priority.HIGH, Priority.MEDIUM, Priority.LOW, Priority.LOWEST]
    for priority in priorities:
        color = get_priority_color(priority)
        indicator = "🔴" if priority == Priority.HIGHEST else \
                   "🟠" if priority == Priority.HIGH else \
                   "🟡" if priority == Priority.MEDIUM else \
                   "🟢" if priority == Priority.LOW else "⚪"
        print_colored(f"  {indicator} {priority.value}", color)
    print()
    
    # Show status legend
    print_subheader("📊 Status Color Legend")
    statuses = [TaskStatus.TODO, TaskStatus.IN_PROGRESS, TaskStatus.COMPLETE]
    for status in statuses:
        color = get_status_color(status)
        print_colored(f"  • {status.value}", color)
    print()
    
    # Show features summary
    print_header("✨ FEATURES DEMONSTRATED")
    features = [
        "📋 Multiple boards with different subjects",
        "📝 Tasks with titles, descriptions, and priorities",
        "🎨 Color-coded priorities and status indicators",
        "📊 Three-column layout (To Do, In Progress, Complete)",
        "📦 Archive functionality for completed items",
        "💾 JSON data persistence",
        "🎯 Comprehensive task management",
        "🔧 Full CRUD operations for boards and tasks"
    ]
    
    for feature in features:
        print_colored(f"  ✅ {feature}", Colors.BRIGHT_GREEN)
    print()
    
    print_colored("🚀 To run the interactive application:", Colors.BRIGHT_CYAN, Colors.BOLD)
    print_colored("   python main.py", Colors.BRIGHT_WHITE)
    print()
    
    # Clean up demo data
    demo_file = "demo_todo_data.json"
    if os.path.exists(demo_file):
        os.remove(demo_file)
    
    print_success("Demo completed! The application is ready for use.")


if __name__ == "__main__":
    show_demo_interface()