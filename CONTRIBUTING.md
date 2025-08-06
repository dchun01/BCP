# Contributing to BCP Command Reference

Thank you for your interest in contributing to BCP! This project aims to be the most comprehensive and user-friendly command-line reference tool available.

## How to Contribute

### 1. Reporting Issues
- Use the GitHub issue tracker to report bugs
- Include steps to reproduce the issue
- Mention your operating system and Python version
- Provide screenshots if applicable

### 2. Suggesting Features
- Check existing issues to avoid duplicates
- Clearly describe the feature and its benefits
- Provide examples of how it would be used

### 3. Contributing Code

#### Getting Started
1. Fork the repository
2. Clone your fork: `git clone https://github.com/dchun01/BCP.git`
3. Create a feature branch: `git checkout -b feature-name`
4. Make your changes
5. Test thoroughly
6. Commit with a clear message
7. Push to your fork
8. Create a pull request

#### Code Style Guidelines
- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions focused and small
- Maintain consistent formatting with the existing codebase

#### Adding New Commands

When adding new commands, follow this structure:

```python
show_command_details(
    "command_name",
    "command_name - Brief description",
    "Detailed description of what the command does and when to use it.",
    "command_name [OPTIONS] [ARGUMENTS]",
    [
        "example1                                 # Comment explaining example",
        "example2 -option                        # Another example",
        "example3 | pipe                         # More complex example"
    ],
    {
        "-option1": "Description of option1",
        "-option2": "Description of option2",
        "--long-option": "Description of long option"
    }
)
```

#### Adding Command Categories
1. Create a new handler function following the pattern `handle_[category]_[subcategory]()`
2. Add the category to the appropriate main menu
3. Implement the interactive menu structure
4. Add comprehensive command documentation

### 4. Priority Areas for Contribution

#### High Priority
- **Command Prompt (Windows CMD) Implementation**: Add Windows command documentation
- **PowerShell Implementation**: Add PowerShell command documentation
- **Bug Fixes**: Fix any reported issues

#### Medium Priority
- **Enhanced User Interface**: Improve navigation and display
- **Search Functionality**: Add ability to search across all commands
- **Command History**: Track frequently used commands
- **Export Features**: Export command reference to PDF, HTML, etc.

#### Low Priority
- **Configuration Options**: User preferences and customization

### 5. Documentation Standards

When adding commands, ensure:
- **Accuracy**: All information is correct and up-to-date
- **Completeness**: Include all common options and use cases
- **Clarity**: Use clear, concise explanations
- **Examples**: Provide practical, real-world examples
- **Consistency**: Match the existing documentation style

### 6. Testing

Before submitting a pull request:
- Test all menu navigation paths
- Verify all command information displays correctly
- Test error handling (invalid inputs, etc.)
- Ensure screen clearing works properly
- Test on different terminal sizes if possible

### 7. Pull Request Guidelines

#### Good Pull Requests
- Focus on a single feature or fix
- Include clear commit messages
- Update documentation if needed
- Test thoroughly before submitting

#### Pull Request Template
```
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement

## Testing
- [ ] Tested on Linux
- [ ] Tested on Windows
- [ ] Tested on macOS

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Documentation updated if needed
- [ ] No breaking changes
```

### 8. Command Documentation Format

Each command should include:
- **Clear description**: What the command does
- **Proper syntax**: How to use it
- **Common options**: Most useful flags and parameters
- **Practical examples**: Real-world usage scenarios
- **Tips and warnings**: Important notes for users

### 9. Community Guidelines

- Be respectful and welcoming to all contributors
- Focus on constructive feedback
- Help newcomers get started
- Celebrate contributions of all sizes

### 10. Getting Help

- Open an issue for questions
- Tag maintainers for urgent matters
- Join discussions in existing issues
- Review the existing code for examples

## Recognition

All contributors will be recognized in the project. Significant contributors may be listed as maintainers.