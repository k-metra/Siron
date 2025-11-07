# 🎯 To-Do Console - Trello Clone

A comprehensive console-based task management application that mirrors the functionality of Trello. Built for a 1st year BSIT research project with Python-only implementation and local data storage.

## ✨ Features

### 📋 Board Management
- **Create Boards**: Create new subject boards (like Trello boards)
- **Edit Board Names**: Rename existing boards
- **Archive Boards**: Archive boards while preserving data
- **Delete Boards**: Permanently remove boards and all tasks
- **Board Overview**: View all boards with task summaries

### 📝 Task Management
- **Three Columns**: Organize tasks in "To Do", "In Progress", and "Complete" columns
- **Create Tasks**: Add new tasks with titles and descriptions
- **Priority Levels**: Set priority from Lowest to Highest with visual indicators
- **Move Tasks**: Transfer tasks between columns (To Do → In Progress → Complete)
- **Edit Tasks**: Modify task details, priority, and status
- **Archive Tasks**: Archive completed or unnecessary tasks
- **Delete Tasks**: Permanently remove tasks

### 🎨 Visual Features
- **Colored Output**: Priority-based color coding and status indicators
- **Column Layout**: Visual three-column board display
- **Priority Indicators**: Emoji-based priority visualization (🔴🟠🟡🟢⚪)
- **Board Summary**: Quick overview of task counts per status
- **Detailed Views**: Comprehensive task and board information

### 💾 Data Persistence
- **JSON Storage**: All data saved to `todo_data.json`
- **Auto-Save**: Automatic data persistence on every change
- **Data Recovery**: Robust error handling for data loading

## 🚀 Getting Started

### Prerequisites
- Python 3.6 or higher
- No external dependencies required (uses only Python standard library)

### Installation
1. Clone or download the project files to your desired directory
2. Navigate to the Python folder:
   ```bash
   cd ToDoConsole/Python
   ```

### Running the Application
```bash
python main.py
```

## 📁 Project Structure

```
Python/
├── main.py              # Main application entry point
├── models.py            # Task and Board data models
├── data_manager.py      # Data persistence and management
├── console_utils.py     # Console interface utilities and colors
├── requirements.txt     # Project dependencies (optional)
├── README.md           # This file
└── todo_data.json      # Data storage file (created automatically)
```

## 🎮 How to Use

### Main Menu
1. **View Board**: Select and view a specific board
2. **Create New Board**: Add a new subject/board
3. **Manage Boards**: Edit, archive, or delete existing boards
4. **View Archived Items**: Access archived boards and tasks
5. **Exit**: Close the application

### Board View
- **Visual Layout**: See tasks organized in three columns
- **Add New Task**: Create tasks with priority and initial status
- **Manage Tasks**: Edit, archive, or delete existing tasks
- **View Task Details**: See comprehensive task information
- **Move Task**: Transfer tasks between columns
- **View Archived Tasks**: Access archived tasks in the current board

### Task Creation
1. Enter task title (required)
2. Add description (optional)
3. Select priority level:
   - Lowest ⚪
   - Low 🟢
   - Medium 🟡 (default)
   - High 🟠
   - Highest 🔴
4. Choose initial status (To Do, In Progress, Complete)

## 🎨 Visual Indicators

### Priority Colors
- **Highest**: Red 🔴
- **High**: Orange 🟠
- **Medium**: Yellow 🟡
- **Low**: Green 🟢
- **Lowest**: White ⚪

### Status Colors
- **To Do**: Red text
- **In Progress**: Yellow text
- **Complete**: Green text

## 💡 Features Overview

### Core Functionality
- ✅ Console-based interface only
- ✅ Local JSON file storage
- ✅ No external database dependencies
- ✅ Create/edit/delete/archive boards
- ✅ Create/edit/delete/move/archive tasks
- ✅ Priority levels (Lowest to Highest)
- ✅ Three-column task organization
- ✅ Colored console output
- ✅ Comprehensive task details
- ✅ Data persistence across sessions

### Advanced Features
- ✅ Visual board layouts with columns
- ✅ Priority-based color coding
- ✅ Archive/unarchive functionality
- ✅ Detailed task information display
- ✅ Automatic data saving
- ✅ Error handling and user feedback
- ✅ Intuitive navigation system

## 🔧 Technical Details

### Data Models
- **Task**: Represents individual tasks with title, description, priority, status, and timestamps
- **Board**: Represents subject boards containing multiple tasks
- **Priority**: Enum for task priority levels
- **TaskStatus**: Enum for task column status

### Architecture
- **Modular Design**: Separated concerns across multiple files
- **MVC Pattern**: Clear separation of data, business logic, and presentation
- **JSON Serialization**: Easy data persistence and portability
- **Error Handling**: Robust error management throughout the application

## 🎓 Educational Value

This project demonstrates:
- Object-oriented programming principles
- File I/O operations
- JSON data handling
- Console application development
- User interface design
- Data modeling and persistence
- Error handling and validation
- Modular code organization

## 🐛 Troubleshooting

### Colors Not Displaying
- On Windows, ensure your terminal supports ANSI color codes
- Try running from Command Prompt or PowerShell
- Windows 10/11 should support colors by default

### Data File Issues
- If `todo_data.json` becomes corrupted, delete it to start fresh
- The application will automatically create a new data file

### Python Version
- Ensure Python 3.6+ is installed
- Use `python --version` to check your Python version

## 📝 License

This project is created for educational purposes as part of a BSIT research project.

## 🤝 Contributing

This is a research project for educational purposes. Feel free to study, modify, and enhance the code for learning!

---

**Made with ❤️ for BSIT students learning Python development**