# Contributing to AI Prompt Generator

Thank you for your interest in contributing to the AI Prompt Generator project! We welcome contributions from everyone.

## How to Contribute

### Reporting Issues

1. **Search existing issues** first to avoid duplicates
2. **Use a clear and descriptive title** for the issue
3. **Describe the steps to reproduce** the problem
4. **Include screenshots** if applicable
5. **Mention your operating system** and Python version

### Suggesting Features

1. **Check if the feature already exists** or has been suggested
2. **Describe the feature** and why it would be useful
3. **Provide examples** of how it would work
4. **Consider the scope** - keep it focused and achievable

### Code Contributions

#### Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/your-username/ai-prompt-generator.git
   cd ai-prompt-generator
   ```
3. **Create a new branch** for your feature:
   ```bash
   git checkout -b feature/your-feature-name
   ```

#### Making Changes

1. **Follow the existing code style**
2. **Add comments** for complex logic
3. **Test your changes** thoroughly
4. **Update documentation** if needed

#### Code Style Guidelines

- Use **4 spaces** for indentation
- Follow **PEP 8** Python style guidelines
- Use **descriptive variable names**
- Add **docstrings** to functions and classes
- Keep **lines under 100 characters** when possible

#### Example Code Style

```python
def generate_prompt(topic: str, prompt_type: str) -> str:
    """
    Generate a prompt based on topic and type.
    
    Args:
        topic (str): The main topic for the prompt
        prompt_type (str): The type of prompt to generate
    
    Returns:
        str: The generated prompt
    """
    # Your code here
    pass
```

#### Submitting Changes

1. **Commit your changes** with clear messages:
   ```bash
   git commit -m "Add feature: description of what you added"
   ```
2. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```
3. **Create a Pull Request** on GitHub

### Pull Request Guidelines

- **Use a clear title** that describes the change
- **Reference any related issues** (e.g., "Fixes #123")
- **Describe what you changed** and why
- **Include screenshots** for UI changes
- **Test your changes** before submitting

## Development Setup

### Prerequisites

- Python 3.7 or higher
- Git
- A text editor or IDE

### Quick Start

1. Clone the repository
2. Run the setup script:
   ```bash
   python setup.py
   ```
3. Start making changes!

### Testing

Since this project doesn't have automated tests yet, please test manually:

1. **Run the application**: `python enhanced_prompt_generator.py`
2. **Test all features** you modified
3. **Try different scenarios** and edge cases
4. **Check for error handling**

## Types of Contributions We're Looking For

### 🎨 UI/UX Improvements
- Better styling and themes
- Improved layout and responsiveness
- Accessibility enhancements

### 🚀 New Features
- Additional prompt types
- Export formats (PDF, HTML, etc.)
- Prompt templates and categories
- User preferences and customization

### 🔧 Technical Improvements
- Code refactoring and optimization
- Better error handling
- Performance improvements
- Cross-platform compatibility

### 📚 Documentation
- Improved README
- Code comments and docstrings
- User guides and tutorials
- API documentation

### 🐛 Bug Fixes
- Fix existing issues
- Improve error handling
- Edge case handling

## Community Guidelines

### Be Respectful
- Use welcoming and inclusive language
- Be respectful of differing viewpoints
- Focus on what's best for the community
- Show empathy towards other members

### Be Constructive
- Provide helpful feedback
- Suggest improvements, not just problems
- Help others learn and grow
- Share knowledge and resources

## Questions?

If you have questions about contributing, feel free to:

1. **Open an issue** with the "question" label
2. **Check existing discussions** for similar questions
3. **Review the README** for basic information

## Recognition

Contributors will be acknowledged in:
- The project README
- Release notes for significant contributions
- GitHub's contributor graph

Thank you for helping make AI Prompt Generator better! 🎉
