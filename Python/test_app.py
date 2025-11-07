"""
Simple test script to verify the To-Do Console functionality.
This script tests the core features without requiring user interaction.
"""

from models import Task, Board, Priority, TaskStatus
from data_manager import DataManager
import os


def test_basic_functionality():
    """Test basic functionality of the To-Do Console"""
    print("🧪 Testing To-Do Console functionality...")
    
    # Clean up any existing test data
    test_file = "test_todo_data.json"
    if os.path.exists(test_file):
        os.remove(test_file)
    
    # Initialize data manager with test file
    dm = DataManager(test_file)
    
    # Test 1: Create a board
    print("\n1. Testing board creation...")
    board = dm.create_board("Test Project")
    assert board.name == "Test Project"
    assert len(dm.get_active_boards()) == 1
    print("✅ Board creation successful!")
    
    # Test 2: Create tasks
    print("\n2. Testing task creation...")
    task1 = Task("Write documentation", "Create comprehensive README", Priority.HIGH, TaskStatus.TODO)
    task2 = Task("Implement feature", "Add new functionality", Priority.MEDIUM, TaskStatus.IN_PROGRESS)
    task3 = Task("Fix bug", "Resolve critical issue", Priority.HIGHEST, TaskStatus.COMPLETE)
    
    dm.add_task_to_board(board.id, task1)
    dm.add_task_to_board(board.id, task2)
    dm.add_task_to_board(board.id, task3)
    
    assert len(board.get_active_tasks()) == 3
    print("✅ Task creation successful!")
    
    # Test 3: Test task status filtering
    print("\n3. Testing task filtering...")
    todo_tasks = board.get_tasks_by_status(TaskStatus.TODO)
    progress_tasks = board.get_tasks_by_status(TaskStatus.IN_PROGRESS)
    complete_tasks = board.get_tasks_by_status(TaskStatus.COMPLETE)
    
    assert len(todo_tasks) == 1
    assert len(progress_tasks) == 1
    assert len(complete_tasks) == 1
    print("✅ Task filtering successful!")
    
    # Test 4: Update task
    print("\n4. Testing task updates...")
    dm.update_task(board.id, task1.id, status=TaskStatus.IN_PROGRESS, priority=Priority.HIGHEST)
    updated_task = dm.get_task(board.id, task1.id)
    
    assert updated_task.status == TaskStatus.IN_PROGRESS
    assert updated_task.priority == Priority.HIGHEST
    print("✅ Task update successful!")
    
    # Test 5: Archive task
    print("\n5. Testing task archiving...")
    dm.archive_task(board.id, task2.id)
    active_tasks = board.get_active_tasks()
    archived_tasks = board.get_archived_tasks()
    
    assert len(active_tasks) == 2
    assert len(archived_tasks) == 1
    print("✅ Task archiving successful!")
    
    # Test 6: Data persistence
    print("\n6. Testing data persistence...")
    dm.save_data()
    
    # Create new data manager to test loading
    dm2 = DataManager(test_file)
    loaded_boards = dm2.get_active_boards()
    
    assert len(loaded_boards) == 1
    assert loaded_boards[0].name == "Test Project"
    assert len(loaded_boards[0].get_active_tasks()) == 2
    assert len(loaded_boards[0].get_archived_tasks()) == 1
    print("✅ Data persistence successful!")
    
    # Test 7: Board archiving
    print("\n7. Testing board archiving...")
    dm2.archive_board(board.id)
    active_boards = dm2.get_active_boards()
    archived_boards = dm2.get_archived_boards()
    
    assert len(active_boards) == 0
    assert len(archived_boards) == 1
    print("✅ Board archiving successful!")
    
    # Clean up test file
    if os.path.exists(test_file):
        os.remove(test_file)
    
    print("\n🎉 All tests passed! The To-Do Console is working correctly.")
    return True


def test_priority_and_status_enums():
    """Test priority and status enumerations"""
    print("\n🧪 Testing enumerations...")
    
    # Test Priority enum
    priorities = [Priority.LOWEST, Priority.LOW, Priority.MEDIUM, Priority.HIGH, Priority.HIGHEST]
    priority_values = [p.value for p in priorities]
    expected_values = ["Lowest", "Low", "Medium", "High", "Highest"]
    
    assert priority_values == expected_values
    print("✅ Priority enumeration working correctly!")
    
    # Test TaskStatus enum
    statuses = [TaskStatus.TODO, TaskStatus.IN_PROGRESS, TaskStatus.COMPLETE]
    status_values = [s.value for s in statuses]
    expected_status_values = ["To Do", "In Progress", "Complete"]
    
    assert status_values == expected_status_values
    print("✅ TaskStatus enumeration working correctly!")


def test_json_serialization():
    """Test JSON serialization and deserialization"""
    print("\n🧪 Testing JSON serialization...")
    
    # Create test objects
    task = Task("Test Task", "Test Description", Priority.HIGH, TaskStatus.IN_PROGRESS)
    board = Board("Test Board")
    board.add_task(task)
    
    # Test task serialization
    task_dict = task.to_dict()
    task_from_dict = Task.from_dict(task_dict)
    
    assert task_from_dict.title == task.title
    assert task_from_dict.description == task.description
    assert task_from_dict.priority == task.priority
    assert task_from_dict.status == task.status
    print("✅ Task serialization working correctly!")
    
    # Test board serialization
    board_dict = board.to_dict()
    board_from_dict = Board.from_dict(board_dict)
    
    assert board_from_dict.name == board.name
    assert len(board_from_dict.tasks) == len(board.tasks)
    assert board_from_dict.tasks[0].title == board.tasks[0].title
    print("✅ Board serialization working correctly!")


if __name__ == "__main__":
    print("🎯 To-Do Console - Test Suite")
    print("=" * 50)
    
    try:
        test_priority_and_status_enums()
        test_json_serialization()
        test_basic_functionality()
        
        print("\n" + "=" * 50)
        print("🎉 ALL TESTS PASSED! 🎉")
        print("The To-Do Console application is ready to use!")
        print("\nTo run the application:")
        print("python main.py")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()