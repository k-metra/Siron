"""
Main application for the To-Do Console program.
Provides a complete Trello-like interface for managing boards and tasks.
"""

import sys
from typing import Optional
from models import Priority, TaskStatus, Task, Board
from data_manager import DataManager
from console_utils import *


class ToDoConsoleApp:
    """Main application class for the To-Do Console"""
    
    def __init__(self):
        enable_ansi_colors()
        self.data_manager = DataManager()
        self.current_board: Optional[Board] = None
    
    def run(self):
        """Main application loop"""
        clear_screen()
        print_header("🎯 TO-DO CONSOLE - TRELLO CLONE")
        print_colored("Welcome to your personal task management system!", Colors.BRIGHT_WHITE)
        print()
        
        while True:
            try:
                self.show_main_menu()
            except KeyboardInterrupt:
                print_info("\nExiting application...")
                break
            except Exception as e:
                print_error(f"An unexpected error occurred: {e}")
                pause()
    
    def show_main_menu(self):
        """Display and handle main menu"""
        clear_screen()
        print_header("🏠 MAIN MENU")
        
        # Show boards summary
        active_boards = self.data_manager.get_active_boards()
        archived_boards = self.data_manager.get_archived_boards()
        
        if active_boards:
            print_subheader("📋 Active Boards")
            for board in active_boards:
                print_board_summary(board)
        else:
            print_info("No boards found. Create your first board!")
        
        if archived_boards:
            print_colored(f"\n📦 {len(archived_boards)} archived board(s)", Colors.BRIGHT_BLACK)
        
        print()
        
        # Menu options
        choices = [
            "View Board",
            "Create New Board",
            "Manage Boards",
            "View Archived Items",
            "Exit"
        ]
        
        choice = get_user_choice("What would you like to do?", choices)
        
        if choice == 1:
            self.select_and_view_board()
        elif choice == 2:
            self.create_board()
        elif choice == 3:
            self.manage_boards()
        elif choice == 4:
            self.view_archived_items()
        elif choice == 5:
            self.exit_application()
    
    def select_and_view_board(self):
        """Let user select and view a board"""
        boards = self.data_manager.get_active_boards()
        
        if not boards:
            print_warning("No boards available. Create a board first!")
            pause()
            return
        
        clear_screen()
        print_header("📋 SELECT BOARD")
        
        board_choices = [f"{board.name}" for board in boards]
        board_choices.append("← Back to Main Menu")
        
        choice = get_user_choice("Select a board to view:", board_choices)
        
        if choice <= len(boards):
            self.current_board = boards[choice - 1]
            self.show_board_view()
    
    def show_board_view(self):
        """Display board with tasks in three columns"""
        if not self.current_board:
            return
        
        while True:
            clear_screen()
            print_header(f"📋 {self.current_board.name}")
            
            # Show board in columns
            print_board_columns(self.current_board)
            print()
            
            # Quick stats
            active_tasks = self.current_board.get_active_tasks()
            archived_tasks = self.current_board.get_archived_tasks()
            print_colored(f"📊 Active Tasks: {len(active_tasks)}", Colors.BRIGHT_BLUE, end="")
            if archived_tasks:
                print_colored(f" | Archived: {len(archived_tasks)}", Colors.BRIGHT_BLACK)
            else:
                print()
            print()
            
            # Menu options
            choices = [
                "Add New Task",
                "Manage Tasks",
                "View Task Details",
                "Move Task",
                "View Archived Tasks",
                "← Back to Main Menu"
            ]
            
            choice = get_user_choice("What would you like to do?", choices)
            
            if choice == 1:
                self.add_task()
            elif choice == 2:
                self.manage_tasks()
            elif choice == 3:
                self.view_task_details()
            elif choice == 4:
                self.move_task()
            elif choice == 5:
                self.view_archived_tasks()
            elif choice == 6:
                self.current_board = None
                break
    
    def add_task(self):
        """Add a new task to the current board"""
        clear_screen()
        print_header("➕ ADD NEW TASK")
        
        # Get task details
        title = get_user_input("Task title")
        if not title:
            print_error("Task title cannot be empty!")
            pause()
            return
        
        description = get_user_input("Task description (optional)")
        
        # Priority selection
        priority_choices = [p.value for p in Priority]
        priority_choice = get_user_choice("Select priority:", priority_choices, default=3)  # Medium default
        priority = list(Priority)[priority_choice - 1]
        
        # Status selection
        status_choices = [s.value for s in TaskStatus]
        status_choice = get_user_choice("Select initial status:", status_choices, default=1)  # To Do default
        status = list(TaskStatus)[status_choice - 1]
        
        # Create and add task
        task = Task(title=title, description=description, priority=priority, status=status)
        
        if self.data_manager.add_task_to_board(self.current_board.id, task):
            print_success(f"Task '{title}' added successfully!")
        else:
            print_error("Failed to add task!")
        
        pause()
    
    def manage_tasks(self):
        """Manage tasks in the current board"""
        while True:
            clear_screen()
            print_header(f"🔧 MANAGE TASKS - {self.current_board.name}")
            
            active_tasks = self.current_board.get_active_tasks()
            
            if not active_tasks:
                print_info("No active tasks in this board.")
                pause()
                return
            
            # List tasks
            print_subheader("Active Tasks")
            for i, task in enumerate(active_tasks, 1):
                print_colored(f"{i}. ", Colors.BRIGHT_WHITE, end="")
                print_task(task)
            print()
            
            choices = [
                "Edit Task",
                "Archive Task",
                "Delete Task",
                "← Back"
            ]
            
            choice = get_user_choice("What would you like to do?", choices)
            
            if choice == 1:
                self.edit_task(active_tasks)
            elif choice == 2:
                self.archive_task(active_tasks)
            elif choice == 3:
                self.delete_task(active_tasks)
            elif choice == 4:
                break
    
    def edit_task(self, tasks):
        """Edit a task"""
        if not tasks:
            return
        
        task_choice = get_user_choice("Select task to edit:", [f"{task.title}" for task in tasks])
        task = tasks[task_choice - 1]
        
        clear_screen()
        print_header(f"✏️ EDIT TASK: {task.title}")
        
        # Current values
        print_colored("Current values:", Colors.BRIGHT_CYAN)
        print_task(task, show_details=True)
        print()
        
        # Edit options
        new_title = get_user_input("New title", task.title)
        new_description = get_user_input("New description", task.description)
        
        # Priority
        priority_choices = [p.value for p in Priority]
        current_priority_index = list(Priority).index(task.priority) + 1
        priority_choice = get_user_choice("Select new priority:", priority_choices, default=current_priority_index)
        new_priority = list(Priority)[priority_choice - 1]
        
        # Status
        status_choices = [s.value for s in TaskStatus]
        current_status_index = list(TaskStatus).index(task.status) + 1
        status_choice = get_user_choice("Select new status:", status_choices, default=current_status_index)
        new_status = list(TaskStatus)[status_choice - 1]
        
        # Update task
        if self.data_manager.update_task(
            self.current_board.id, task.id,
            title=new_title, description=new_description,
            priority=new_priority, status=new_status
        ):
            print_success("Task updated successfully!")
        else:
            print_error("Failed to update task!")
        
        pause()
    
    def archive_task(self, tasks):
        """Archive a task"""
        if not tasks:
            return
        
        task_choice = get_user_choice("Select task to archive:", [f"{task.title}" for task in tasks])
        task = tasks[task_choice - 1]
        
        if confirm_action(f"Archive task '{task.title}'?"):
            if self.data_manager.archive_task(self.current_board.id, task.id):
                print_success(f"Task '{task.title}' archived!")
            else:
                print_error("Failed to archive task!")
            pause()
    
    def delete_task(self, tasks):
        """Delete a task permanently"""
        if not tasks:
            return
        
        task_choice = get_user_choice("Select task to delete:", [f"{task.title}" for task in tasks])
        task = tasks[task_choice - 1]
        
        print_warning("This action cannot be undone!")
        if confirm_action(f"Permanently delete task '{task.title}'?"):
            if self.data_manager.remove_task_from_board(self.current_board.id, task.id):
                print_success(f"Task '{task.title}' deleted!")
            else:
                print_error("Failed to delete task!")
            pause()
    
    def view_task_details(self):
        """View detailed information about a task"""
        active_tasks = self.current_board.get_active_tasks()
        
        if not active_tasks:
            print_info("No active tasks in this board.")
            pause()
            return
        
        task_choice = get_user_choice("Select task to view:", [f"{task.title}" for task in active_tasks])
        task = active_tasks[task_choice - 1]
        
        clear_screen()
        print_header(f"📄 TASK DETAILS")
        
        print_colored(f"Title: {task.title}", Colors.BRIGHT_WHITE, Colors.BOLD)
        print_colored(f"Description: {task.description or 'No description'}", Colors.WHITE)
        print_colored(f"Priority: {task.priority.value}", get_priority_color(task.priority))
        print_colored(f"Status: {task.status.value}", get_status_color(task.status))
        print_colored(f"Created: {task.created_at[:19].replace('T', ' ')}", Colors.BRIGHT_BLACK)
        print_colored(f"Updated: {task.updated_at[:19].replace('T', ' ')}", Colors.BRIGHT_BLACK)
        print_colored(f"ID: {task.id}", Colors.BRIGHT_BLACK)
        
        pause()
    
    def move_task(self):
        """Move a task between columns"""
        active_tasks = self.current_board.get_active_tasks()
        
        if not active_tasks:
            print_info("No active tasks in this board.")
            pause()
            return
        
        task_choice = get_user_choice("Select task to move:", [f"{task.title} ({task.status.value})" for task in active_tasks])
        task = active_tasks[task_choice - 1]
        
        status_choices = [s.value for s in TaskStatus]
        new_status_choice = get_user_choice(f"Move '{task.title}' to:", status_choices)
        new_status = list(TaskStatus)[new_status_choice - 1]
        
        if new_status != task.status:
            if self.data_manager.update_task(self.current_board.id, task.id, status=new_status):
                print_success(f"Task moved to '{new_status.value}'!")
            else:
                print_error("Failed to move task!")
            pause()
    
    def view_archived_tasks(self):
        """View archived tasks in the current board"""
        archived_tasks = self.current_board.get_archived_tasks()
        
        if not archived_tasks:
            print_info("No archived tasks in this board.")
            pause()
            return
        
        clear_screen()
        print_header(f"📦 ARCHIVED TASKS - {self.current_board.name}")
        
        for task in archived_tasks:
            print_task(task, show_details=True)
        
        print()
        if confirm_action("Would you like to unarchive any tasks?"):
            self.unarchive_task(archived_tasks)
        else:
            pause()
    
    def unarchive_task(self, archived_tasks):
        """Unarchive a task"""
        task_choice = get_user_choice("Select task to unarchive:", [f"{task.title}" for task in archived_tasks])
        task = archived_tasks[task_choice - 1]
        
        if self.data_manager.unarchive_task(self.current_board.id, task.id):
            print_success(f"Task '{task.title}' unarchived!")
        else:
            print_error("Failed to unarchive task!")
        pause()
    
    def create_board(self):
        """Create a new board"""
        clear_screen()
        print_header("➕ CREATE NEW BOARD")
        
        name = get_user_input("Board name")
        if not name:
            print_error("Board name cannot be empty!")
            pause()
            return
        
        board = self.data_manager.create_board(name)
        print_success(f"Board '{name}' created successfully!")
        
        if confirm_action("Would you like to view the new board?"):
            self.current_board = board
            self.show_board_view()
        else:
            pause()
    
    def manage_boards(self):
        """Manage existing boards"""
        while True:
            clear_screen()
            print_header("🔧 MANAGE BOARDS")
            
            boards = self.data_manager.get_active_boards()
            
            if not boards:
                print_info("No boards to manage.")
                pause()
                return
            
            # List boards
            for i, board in enumerate(boards, 1):
                print_colored(f"{i}. ", Colors.BRIGHT_WHITE, end="")
                print_board_summary(board)
            print()
            
            choices = [
                "Edit Board Name",
                "Archive Board",
                "Delete Board",
                "← Back"
            ]
            
            choice = get_user_choice("What would you like to do?", choices)
            
            if choice == 1:
                self.edit_board_name(boards)
            elif choice == 2:
                self.archive_board(boards)
            elif choice == 3:
                self.delete_board(boards)
            elif choice == 4:
                break
    
    def edit_board_name(self, boards):
        """Edit a board's name"""
        board_choice = get_user_choice("Select board to rename:", [board.name for board in boards])
        board = boards[board_choice - 1]
        
        new_name = get_user_input("New board name", board.name)
        
        if self.data_manager.update_board_name(board.id, new_name):
            print_success(f"Board renamed to '{new_name}'!")
        else:
            print_error("Failed to rename board!")
        pause()
    
    def archive_board(self, boards):
        """Archive a board"""
        board_choice = get_user_choice("Select board to archive:", [board.name for board in boards])
        board = boards[board_choice - 1]
        
        if confirm_action(f"Archive board '{board.name}'? (All tasks will be archived too)"):
            if self.data_manager.archive_board(board.id):
                print_success(f"Board '{board.name}' archived!")
            else:
                print_error("Failed to archive board!")
            pause()
    
    def delete_board(self, boards):
        """Delete a board permanently"""
        board_choice = get_user_choice("Select board to delete:", [board.name for board in boards])
        board = boards[board_choice - 1]
        
        print_warning("This action cannot be undone! All tasks in this board will be permanently deleted!")
        if confirm_action(f"Permanently delete board '{board.name}'?"):
            if self.data_manager.delete_board(board.id):
                print_success(f"Board '{board.name}' deleted!")
            else:
                print_error("Failed to delete board!")
            pause()
    
    def view_archived_items(self):
        """View all archived boards and tasks"""
        clear_screen()
        print_header("📦 ARCHIVED ITEMS")
        
        archived_boards = self.data_manager.get_archived_boards()
        
        if not archived_boards:
            print_info("No archived items found.")
            pause()
            return
        
        # Show archived boards
        for board in archived_boards:
            print_board_summary(board)
            archived_tasks = board.get_archived_tasks()
            if archived_tasks:
                for task in archived_tasks[:3]:  # Show first 3 tasks
                    print_colored("    ", end="")
                    print_task(task)
                if len(archived_tasks) > 3:
                    print_colored(f"    ... and {len(archived_tasks) - 3} more tasks", Colors.BRIGHT_BLACK)
        
        print()
        if confirm_action("Would you like to unarchive any boards?"):
            self.unarchive_board(archived_boards)
        else:
            pause()
    
    def unarchive_board(self, archived_boards):
        """Unarchive a board"""
        board_choice = get_user_choice("Select board to unarchive:", [board.name for board in archived_boards])
        board = archived_boards[board_choice - 1]
        
        if self.data_manager.unarchive_board(board.id):
            print_success(f"Board '{board.name}' unarchived!")
        else:
            print_error("Failed to unarchive board!")
        pause()
    
    def exit_application(self):
        """Exit the application"""
        clear_screen()
        print_header("👋 GOODBYE!")
        print_colored("Thank you for using To-Do Console!", Colors.BRIGHT_CYAN)
        print_colored("Your data has been saved automatically.", Colors.GREEN)
        sys.exit(0)


def main():
    """Entry point for the application"""
    app = ToDoConsoleApp()
    app.run()


if __name__ == "__main__":
    main()