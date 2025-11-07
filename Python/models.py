"""
Data models for the To-Do Console application.
Contains Task and Board classes with JSON serialization support.
"""

from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional
import uuid


class Priority(Enum):
    """Task priority levels"""
    LOWEST = "Lowest"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    HIGHEST = "Highest"


class TaskStatus(Enum):
    """Task status columns"""
    TODO = "To Do"
    IN_PROGRESS = "In Progress"
    COMPLETE = "Complete"


class Task:
    """Represents a task within a board"""
    
    def __init__(self, title: str, description: str = "", priority: Priority = Priority.MEDIUM, 
                 status: TaskStatus = TaskStatus.TODO, task_id: str = None):
        self.id = task_id or str(uuid.uuid4())
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status
        self.created_at = datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
        self.archived = False
    
    def update(self, title: str = None, description: str = None, 
               priority: Priority = None, status: TaskStatus = None):
        """Update task properties"""
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        if priority is not None:
            self.priority = priority
        if status is not None:
            self.status = status
        self.updated_at = datetime.now().isoformat()
    
    def archive(self):
        """Archive the task"""
        self.archived = True
        self.updated_at = datetime.now().isoformat()
    
    def unarchive(self):
        """Unarchive the task"""
        self.archived = False
        self.updated_at = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        """Convert task to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority.value,
            'status': self.status.value,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'archived': self.archived
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Task':
        """Create task from dictionary"""
        task = cls(
            title=data['title'],
            description=data.get('description', ''),
            priority=Priority(data.get('priority', Priority.MEDIUM.value)),
            status=TaskStatus(data.get('status', TaskStatus.TODO.value)),
            task_id=data.get('id')
        )
        task.created_at = data.get('created_at', task.created_at)
        task.updated_at = data.get('updated_at', task.updated_at)
        task.archived = data.get('archived', False)
        return task


class Board:
    """Represents a subject/board containing tasks"""
    
    def __init__(self, name: str, board_id: str = None):
        self.id = board_id or str(uuid.uuid4())
        self.name = name
        self.tasks: List[Task] = []
        self.created_at = datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
        self.archived = False
    
    def add_task(self, task: Task):
        """Add a task to the board"""
        self.tasks.append(task)
        self.updated_at = datetime.now().isoformat()
    
    def remove_task(self, task_id: str) -> bool:
        """Remove a task from the board"""
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                self.updated_at = datetime.now().isoformat()
                return True
        return False
    
    def get_task(self, task_id: str) -> Optional[Task]:
        """Get a task by ID"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_tasks_by_status(self, status: TaskStatus, include_archived: bool = False) -> List[Task]:
        """Get all tasks with a specific status"""
        return [task for task in self.tasks 
                if task.status == status and (include_archived or not task.archived)]
    
    def get_active_tasks(self) -> List[Task]:
        """Get all non-archived tasks"""
        return [task for task in self.tasks if not task.archived]
    
    def get_archived_tasks(self) -> List[Task]:
        """Get all archived tasks"""
        return [task for task in self.tasks if task.archived]
    
    def update_name(self, name: str):
        """Update board name"""
        self.name = name
        self.updated_at = datetime.now().isoformat()
    
    def archive(self):
        """Archive the board"""
        self.archived = True
        self.updated_at = datetime.now().isoformat()
    
    def unarchive(self):
        """Unarchive the board"""
        self.archived = False
        self.updated_at = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        """Convert board to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'name': self.name,
            'tasks': [task.to_dict() for task in self.tasks],
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'archived': self.archived
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Board':
        """Create board from dictionary"""
        board = cls(
            name=data['name'],
            board_id=data.get('id')
        )
        board.tasks = [Task.from_dict(task_data) for task_data in data.get('tasks', [])]
        board.created_at = data.get('created_at', board.created_at)
        board.updated_at = data.get('updated_at', board.updated_at)
        board.archived = data.get('archived', False)
        return board