# AI Prompt Generator

A comprehensive GUI application for generating AI prompts across various categories with enhanced functionality, error handling, and extensibility.

## Features

- **Multiple Prompt Types**: Creative Writing, Educational, Business Analysis, Research Questions, Debate Topics, Problem Solving, Interview Questions, Discussion Starters, Technical Explanations, and Comparison Analysis
- **Smart Topic Suggestions**: Random topic generator and recent topic history
- **Enhanced Templates**: Advanced prompt templates with multiple variables for rich, contextual prompts
- **History Management**: Automatic saving and retrieval of prompt generation history
- **Configuration Management**: Persistent settings with customizable defaults
- **Export Functionality**: Save prompts to text or markdown files
- **Responsive UI**: Clean, modern interface with keyboard shortcuts
- **Logging**: Comprehensive error logging and debugging support

## Requirements

- Python 3.7+
- tkinter (usually included with Python)
- Standard library modules: json, logging, random, datetime, pathlib, threading

## Installation

1. Clone this repository:
```bash
git clone https://github.com/your-username/ai-prompt-generator.git
cd ai-prompt-generator
```

2. Install dependencies (if any):
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python enhanced_prompt_generator.py
```

## Usage

### Basic Usage

1. **Enter a Topic**: Type your desired topic in the input field or click "Random Topic" for inspiration
2. **Select Prompt Type**: Choose from 10 different prompt categories
3. **Generate**: Click "Generate Prompt" or press Ctrl+G
4. **Export**: Copy to clipboard, save to file, or access from history

### Keyboard Shortcuts

- `Ctrl+G`: Generate prompt
- `Ctrl+S`: Save to file
- `Ctrl+C`: Copy to clipboard
- `Enter`: Generate prompt (when topic field is focused)

### Advanced Features

- **Recent Topics**: Quick access to previously used topics
- **History**: View and reload previous prompts
- **Settings**: Customize default values, themes, and behavior
- **Auto-save**: Optional automatic saving of generated prompts

## Configuration

The application automatically creates configuration files:

- `config.json`: Application settings
- `prompt_history.json`: Generated prompt history
- `prompt_generator.log`: Application logs

## Project Structure

```
ai-prompt-generator/
├── enhanced_prompt_generator.py    # Main application
├── Prompt_Generator.py            # Legacy version
├── requirements.txt               # Python dependencies
├── README.md                      # This file
├── LICENSE                        # MIT License
└── .gitignore                     # Git ignore rules
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Testing

Since the test files have been removed for simplicity, you can test the application by running it directly:

```bash
python enhanced_prompt_generator.py
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Changelog

### Version 2.0.0 (Current)
- Enhanced template system with more variables
- Added history management
- Improved configuration system
- Better error handling and logging
- Modern UI with keyboard shortcuts
- Settings dialog for customization

### Version 1.0.0
- Basic prompt generation
- Simple GUI interface
- Template-based prompts

## Support

If you encounter any issues or have suggestions for improvements, please:

1. Check the [Issues](https://github.com/your-username/ai-prompt-generator/issues) page
2. Create a new issue with detailed information
3. Contact the maintainer

## Acknowledgments

- Built with Python's tkinter for cross-platform compatibility
- Inspired by the need for creative and educational prompt generation
- Thanks to the open-source community for inspiration and tools
