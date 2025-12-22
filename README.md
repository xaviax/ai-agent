# AI Agent - Python Coding Assistant

A toy implementation of an AI coding agent similar to Claude Code or Cursor's agent mode, built as part of the Boot.dev guided project. This agent uses the Google Gemini API to read, write, and execute Python code within a project directory.

## ⚠️ Warning

**This agent can run arbitrary Python code. It is for learning purposes only.** Do not use this in production environments or give it access to sensitive directories. The agent has basic safeguards but lacks the comprehensive security features required for production use.

## 🎯 Project Overview

This project demonstrates how AI coding agents work under the hood by implementing:
- **Tool Calling**: The LLM can invoke specific functions to interact with the file system
- **Agentic Loop**: Continuous interaction between the LLM and its environment
- **File Operations**: Reading, writing, listing, and executing Python files
- **Scoped Permissions**: Operations limited to a specific working directory

## 🚀 Features

- **List Files**: Get information about files and directories in the working directory
- **Read Files**: Read file contents (with a 10,000 character limit to prevent token overflow)
- **Write Files**: Create or overwrite files
- **Execute Python**: Run Python files with optional command-line arguments
- **Safety Guards**: 
  - Operations scoped to a specific working directory
  - 30-second timeout on code execution
  - File size limits on reading

## 📋 Prerequisites

- Python 3.8 or higher
- Google Gemini API key (free tier available, though rate limits apply)
- Basic understanding of Python and LLM concepts

## 🛠️ Installation

1. Clone the repository:
```bash
git clone https://github.com/xaviax/ai-agent.git
cd ai-agent
```

2. Install dependencies using uv (recommended) or pip:
```bash
# Using uv
uv sync

# Or using pip
pip install -r requirements.txt
```

3. Set up your Gemini API key:
   - Go to [Google AI Studio](https://aistudio.google.com/)
   - Create an API key
   - Create a `.env` file in the project root:
```env
GEMINI_API_KEY=your_api_key_here
```

4. Add `.env` to `.gitignore` (should already be included):
```bash
echo ".env" >> .gitignore
```

## 📖 Usage

Run the agent:
```bash
python main.py
```

The agent will:
1. Load your API key from the `.env` file
2. Initialize with the `calculator` directory as the working directory
3. Wait for your prompts to perform various coding tasks

### Example Prompts

```
"List all files in the current directory"
"Read the contents of main.py"
"Write 'Hello, World!' to hello.txt"
"Run main.py with arguments '3 + 5'"
"Fix the bug in calculator/main.py"
```

## 🏗️ Project Structure

```
ai-agent/
├── calculator/          # Sample project directory for the agent to work with
│   └── main.py         # Example calculator program
├── functions/          # Agent function implementations
│   ├── get_files_info.py
│   ├── get_file_content.py
│   ├── run_python_file.py
│   └── write_file.py
├── main.py            # Main entry point
├── call_function.py   # Function calling logic
├── config.py          # Configuration settings
├── prompts.py         # System prompts for the LLM
├── test_*.py          # Test files for each function
├── pyproject.toml     # Project dependencies
└── .env              # API keys (DO NOT COMMIT)
```

## 🧪 Testing

Run individual test files to verify functionality:

```bash
python test_get_files_info.py
python test_get_file_content.py
python test_run_python_file.py
python test_write_file.py
```

## 🔧 How It Works

1. **Function Declarations**: The agent has access to specific functions (tools) defined in the `functions/` directory
2. **System Prompt**: A system prompt instructs the LLM on its capabilities and constraints
3. **Tool Calling**: When you give the agent a task, it decides which functions to call
4. **Execution Loop**: The agent calls functions, receives results, and continues until the task is complete
5. **Safety Boundaries**: All operations are restricted to the configured working directory

## 📚 Learning Resources

This project is part of the [Boot.dev "Build an AI Agent in Python" course](https://www.boot.dev/courses/build-ai-agent-python). 

Additional resources:
- [FreeCodeCamp Video Tutorial](https://www.freecodecamp.org/news/build-an-ai-coding-agent-in-python/) (2-hour course)
- [Google Gemini API Documentation](https://ai.google.dev/docs)

## ⚡ API Rate Limits

**Important**: As of December 2025, Google has significantly reduced free-tier rate limits for the Gemini API. You may need to:
- Use a paid Google Cloud account (recommended)
- Expect to spend ~$1-2 to complete the full course
- Be mindful of rate limits during testing

## 🤝 Contributing

This is a learning project from a guided course. Feel free to:
- Fork it for your own learning
- Experiment with different prompts and functions
- Extend it with additional capabilities

## 📝 License

This project is for educational purposes as part of the Boot.dev curriculum.

## 🙏 Acknowledgments

- Created as part of the Boot.dev guided project
- Course by Lane Wagner
- Uses Google's Gemini API
- Inspired by tools like Claude Code and Cursor

## 🔐 Security Notes

- **Never commit your `.env` file** to version control
- **Only use this agent in isolated test directories**
- **Do not grant it access to important files or production code**
- **Review generated code before running it**

---

**Happy Learning! 🚀**
