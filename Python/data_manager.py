"""
Data persistence layer for the To-Do Console application.
Handles loading and saving data to JSON files.
"""

import json
import os
from typing import Dict, List
from models import Board, Task


class DataManager:
    """Manages data persistence for boards and tasks"""
    
    def __init__(self, data_file: str = "todo_data.json"):
        self.data_file = data_file
        self.boards: Dict[str, Board] = {}
        self.load_data()
    
    def load_data(self):
        """Load data from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.boards = {
                        board_id: Board.from_dict(board_data)
                        for board_id, board_data in data.get('boards', {}).items()
                    }
            except (json.JSONDecodeError, KeyError, ValueError) as e:
                print(f"Error loading data: {e}")
                print("Starting with empty data...")
                self.boards = {}
        else:
            # Create empty data structure
            self.boards = {}
    
    def save_data(self):
        """Save data to JSON file"""
        try:
            data = {
                'boards': {
                    board_id: board.to_dict()
                    for board_id, board in self.boards.items()
                }
            }
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving data: {e}")
            return False
    
    def create_board(self, name: str) -> Board:
        """Create a new board"""
        board = Board(name)
        self.boards[board.id] = board
        self.save_data()
        return board
    
    def get_board(self, board_id: str) -> Board:
        """Get a board by ID"""
        return self.boards.get(board_id)
    
    def get_all_boards(self, include_archived: bool = False) -> List[Board]:
        """Get all boards"""
        return [board for board in self.boards.values() 
                if include_archived or not board.archived]
    
    def get_active_boards(self) -> List[Board]:
        """Get all non-archived boards"""
        return [board for board in self.boards.values() if not board.archived]
    
    def get_archived_boards(self) -> List[Board]:
        """Get all archived boards"""
        return [board for board in self.boards.values() if board.archived]
    
    def update_board_name(self, board_id: str, new_name: str) -> bool:
        """Update a board's name"""
        board = self.get_board(board_id)
        if board:
            board.update_name(new_name)
            self.save_data()
            return True
        return False
    
    def archive_board(self, board_id: str) -> bool:
        """Archive a board"""
        board = self.get_board(board_id)
        if board:
            board.archive()
            self.save_data()
            return True
        return False
    
    def unarchive_board(self, board_id: str) -> bool:
        """Unarchive a board"""
        board = self.get_board(board_id)
        if board:
            board.unarchive()
            self.save_data()
            return True
        return False
    
    def delete_board(self, board_id: str) -> bool:
        """Permanently delete a board"""
        if board_id in self.boards:
            del self.boards[board_id]
            self.save_data()
            return True
        return False
    
    def add_task_to_board(self, board_id: str, task: Task) -> bool:
        """Add a task to a board"""
        board = self.get_board(board_id)
        if board:
            board.add_task(task)
            self.save_data()
            return True
        return False
    
    def remove_task_from_board(self, board_id: str, task_id: str) -> bool:
        """Remove a task from a board"""
        board = self.get_board(board_id)
        if board:
            if board.remove_task(task_id):
                self.save_data()
                return True
        return False
    
    def update_task(self, board_id: str, task_id: str, **kwargs) -> bool:
        """Update a task"""
        board = self.get_board(board_id)
        if board:
            task = board.get_task(task_id)
            if task:
                task.update(**kwargs)
                self.save_data()
                return True
        return False
    
    def archive_task(self, board_id: str, task_id: str) -> bool:
        """Archive a task"""
        board = self.get_board(board_id)
        if board:
            task = board.get_task(task_id)
            if task:
                task.archive()
                self.save_data()
                return True
        return False
    
    def unarchive_task(self, board_id: str, task_id: str) -> bool:
        """Unarchive a task"""
        board = self.get_board(board_id)
        if board:
            task = board.get_task(task_id)
            if task:
                task.unarchive()
                self.save_data()
                return True
        return False
    
    def get_task(self, board_id: str, task_id: str) -> Task:
        """Get a specific task from a board"""
        board = self.get_board(board_id)
        if board:
            return board.get_task(task_id)
        return None