###################################
# Bash, Command Prompt & PowerShell Command Reference
###################################

import os

class ScreenManager:
    def __init__(self):
        self.app_started = False
        self.saved_position = False
        
    def save_cursor_position(self):
        if not self.saved_position:
            print('\033[s', end='', flush=True)  # Save cursor position
            self.saved_position = True
            self.app_started = True
    
    def restore_and_clear(self):
        if self.app_started:
            print('\033[u', end='', flush=True)  # Restore cursor position
            print('\033[J', end='', flush=True)  # Clear from cursor to end of screen

screen_manager = ScreenManager()

def clear_screen():
    screen_manager.restore_and_clear()

def display_main_menu():
    clear_screen()
    print("\n" + "="*60)
    print("Bash, Command Prompt & PowerShell Command Reference")
    print("="*60)
    print("1. Bash")
    print("2. Command Prompt")
    print("3. PowerShell")
    print("4. Exit")
    print("="*60)

def display_bash_menu():
    clear_screen()
    print("\n" + "="*50)
    print("Bash Commands")
    print("="*50)
    print("1. File Operations")
    print("2. Text Processing")
    print("3. System Information")
    print("4. Process Management")
    print("5. Back to Main Menu")
    print("="*50)

def handle_bash_file_operations():
    while True:
        clear_screen()
        commands = [
            ("ls", "List directory contents"),
            ("cp", "Copy files and directories"),
            ("mv", "Move/rename files and directories"),
            ("rm", "Remove files and directories"),
            ("mkdir", "Create directories"),
            ("rmdir", "Remove empty directories"),
            ("find", "Search for files and directories"),
            ("locate", "Find files by name")
        ]
        
        print("\n" + "="*60)
        print("FILE OPERATIONS COMMANDS")
        print("="*60)
        
        for i, (cmd, desc) in enumerate(commands, 1):
            print(f"{i:<2}. {cmd:<12} - {desc}")
        
        print(f"{len(commands)+1:<2}. Back to Bash Menu")
        print("\n" + "-"*60)
        
        try:
            choice = input(f"\nEnter your choice (1-{len(commands)+1}): ").strip()
            choice_num = int(choice)
            
            if choice_num == 1:  # ls
                show_command_details(
                    "ls",
                    "ls - List directory contents",
                    "List information about files and directories. One of the most commonly used commands.",
                    "ls [OPTIONS] [FILE...]",
                    [
                        "ls                                       # List current directory",
                        "ls -l                                    # Long format with details",
                        "ls -la                                   # Include hidden files",
                        "ls -lh                                   # Human-readable file sizes",
                        "ls -lt                                   # Sort by modification time",
                        "ls -lS                                   # Sort by file size",
                        "ls -R                                    # Recursive listing",
                        "ls *.txt                                 # List only .txt files"
                    ],
                    {
                        "-l": "Long format (permissions, owner, size, date)",
                        "-a": "Show hidden files (starting with .)",
                        "-h": "Human-readable sizes (1K, 234M, 2G)",
                        "-t": "Sort by modification time",
                        "-S": "Sort by file size",
                        "-r": "Reverse sort order",
                        "-R": "Recursive (show subdirectories)",
                        "-d": "List directories themselves, not contents"
                    }
                )
            elif choice_num == 2:  # cp
                show_command_details(
                    "cp",
                    "cp - Copy files and directories",
                    "Copy files and directories from one location to another. Preserves file contents and can preserve attributes.",
                    "cp [OPTIONS] SOURCE DEST",
                    [
                        "cp file.txt backup.txt                  # Copy file to new name",
                        "cp file.txt /path/to/directory/         # Copy file to directory",
                        "cp -r directory/ backup/                # Copy directory recursively",
                        "cp -p file.txt backup.txt               # Preserve permissions and timestamps",
                        "cp *.txt backup/                        # Copy all .txt files",
                        "cp -u source.txt dest.txt               # Copy only if newer"
                    ],
                    {
                        "-r, -R": "Copy directories recursively",
                        "-p": "Preserve permissions, ownership, timestamps",
                        "-a": "Archive mode (same as -dR --preserve=all)",
                        "-u": "Copy only when source is newer",
                        "-i": "Interactive (prompt before overwrite)",
                        "-f": "Force (don't prompt, overwrite)",
                        "-v": "Verbose (show files being copied)",
                        "-l": "Create hard links instead of copying"
                    }
                )
            elif choice_num == 3:  # mv
                show_command_details(
                    "mv",
                    "mv - Move/rename files and directories",
                    "Move files and directories to new locations or rename them. Unlike cp, this removes the original.",
                    "mv [OPTIONS] SOURCE DEST",
                    [
                        "mv oldname.txt newname.txt              # Rename file",
                        "mv file.txt /path/to/directory/         # Move file to directory",
                        "mv directory/ /new/location/            # Move directory",
                        "mv *.txt backup/                        # Move all .txt files",
                        "mv -i file.txt existing.txt             # Prompt before overwrite",
                        "mv file1 file2 file3 directory/         # Move multiple files"
                    ],
                    {
                        "-i": "Interactive (prompt before overwrite)",
                        "-f": "Force (don't prompt, overwrite)",
                        "-n": "No overwrite (don't overwrite existing files)",
                        "-u": "Move only when source is newer",
                        "-v": "Verbose (show files being moved)",
                        "-b": "Make backup of existing destination files",
                        "-S": "Suffix for backup files",
                        "-t": "Move all sources to directory"
                    }
                )
            elif choice_num == 4:  # rm
                show_command_details(
                    "rm",
                    "rm - Remove files and directories",
                    "Remove (delete) files and directories. BE CAREFUL - deleted files are usually unrecoverable!",
                    "rm [OPTIONS] FILE...",
                    [
                        "rm file.txt                             # Remove file",
                        "rm -i file.txt                          # Prompt before removing",
                        "rm -r directory/                        # Remove directory recursively",
                        "rm -rf directory/                       # Force remove directory",
                        "rm *.tmp                                # Remove all .tmp files",
                        "rm -- -filename                         # Remove file starting with -"
                    ],
                    {
                        "-r, -R": "Remove directories recursively",
                        "-f": "Force (ignore missing files, no prompts)",
                        "-i": "Interactive (prompt before each removal)",
                        "-I": "Prompt once before removing many files",
                        "-v": "Verbose (show files being removed)",
                        "--preserve-root": "Don't remove / (default)",
                        "--no-preserve-root": "Don't treat / specially",
                        "-d": "Remove empty directories"
                    }
                )
            elif choice_num == 5:  # mkdir
                show_command_details(
                    "mkdir",
                    "mkdir - Create directories",
                    "Create directories (folders). Can create multiple directories at once or create parent directories.",
                    "mkdir [OPTIONS] DIRECTORY...",
                    [
                        "mkdir newdir                            # Create directory",
                        "mkdir -p path/to/new/directory          # Create parent directories too",
                        "mkdir dir1 dir2 dir3                    # Create multiple directories",
                        "mkdir -m 755 newdir                     # Set permissions while creating",
                        "mkdir -p project/{src,docs,tests}       # Create multiple subdirectories",
                        "mkdir -v newdir                         # Verbose output"
                    ],
                    {
                        "-p": "Create parent directories as needed",
                        "-m": "Set permission mode (as in chmod)",
                        "-v": "Verbose (print created directories)",
                        "-Z": "Set SELinux security context",
                        "--help": "Display help message",
                        "--version": "Display version information"
                    }
                )
            elif choice_num == 6:  # rmdir
                show_command_details(
                    "rmdir",
                    "rmdir - Remove empty directories",
                    "Remove empty directories. Safer than 'rm -r' as it only works on empty directories.",
                    "rmdir [OPTIONS] DIRECTORY...",
                    [
                        "rmdir emptydir                          # Remove empty directory",
                        "rmdir -p path/to/empty/dirs             # Remove directory hierarchy",
                        "rmdir -v dir1 dir2                      # Verbose removal",
                        "rmdir --ignore-fail-on-non-empty dir    # Don't error if non-empty"
                    ],
                    {
                        "-p": "Remove directory and its ancestors",
                        "-v": "Verbose (print removed directories)",
                        "--ignore-fail-on-non-empty": "Ignore failures due to non-empty directories",
                        "--help": "Display help message",
                        "--version": "Display version information"
                    }
                )
            elif choice_num == 7:  # find
                show_command_details(
                    "find",
                    "find - Search for files and directories",
                    "Search for files and directories based on various criteria. Very powerful and flexible tool.",
                    "find [PATH] [OPTIONS] [TESTS] [ACTIONS]",
                    [
                        "find . -name '*.txt'                    # Find .txt files in current directory",
                        "find /home -user john                   # Find files owned by user john",
                        "find . -type f -size +1M                # Find files larger than 1MB",
                        "find . -mtime -7                        # Files modified in last 7 days",
                        "find . -name '*.log' -delete            # Find and delete .log files",
                        "find . -type f -exec chmod 644 {} \\;    # Change permissions of all files"
                    ],
                    {
                        "-name": "Find by filename pattern",
                        "-type": "f=file, d=directory, l=link",
                        "-size": "Find by file size (+/- for greater/less than)",
                        "-mtime": "Modified time in days",
                        "-user": "Find by owner",
                        "-perm": "Find by permissions",
                        "-exec": "Execute command on found files",
                        "-delete": "Delete found files"
                    }
                )
            elif choice_num == 8:  # locate
                show_command_details(
                    "locate",
                    "locate - Find files by name",
                    "Quickly find files by name using a pre-built database. Much faster than find but less flexible.",
                    "locate [OPTIONS] PATTERN...",
                    [
                        "locate filename.txt                     # Find file by name",
                        "locate -i filename                      # Case-insensitive search",
                        "locate '*.conf'                         # Find all .conf files",
                        "locate -c filename                      # Count matches only",
                        "locate -r 'pattern$'                    # Use regex pattern",
                        "updatedb                                 # Update locate database (as root)"
                    ],
                    {
                        "-i": "Case-insensitive matching",
                        "-c": "Count matches instead of listing",
                        "-r": "Use regular expressions",
                        "-l": "Limit number of results",
                        "-S": "Show database statistics",
                        "-u": "Update database (usually requires root)",
                        "-d": "Use specified database",
                        "-A": "Show only existing files"
                    }
                )
            elif choice_num == len(commands) + 1:
                break
            else:
                clear_screen()
                print(f"\nInvalid choice. Please enter 1-{len(commands)+1}.")
                input("Press Enter to continue...")
                
        except ValueError:
            clear_screen()
            print("\nInvalid input. Please enter a number.")
            input("Press Enter to continue...")
        except KeyboardInterrupt:
            break

def show_command_details(command, title, description, syntax, examples, options=None):
    clear_screen()
    print("\n" + "="*70)
    print(f"{title.upper()}")
    print("="*70)
    print(f"\nDESCRIPTION:")
    print(f"{description}")
    print(f"\nSYNTAX:")
    print(f"{syntax}")
    
    if options:
        print(f"\nCOMMON OPTIONS:")
        for opt, desc in options.items():
            print(f"{opt:<15} - {desc}")
    
    print(f"\nEXAMPLES:")
    for example in examples:
        print(f"  {example}")
    
    print("\n" + "-"*70)
    input("Press Enter to return to Text Processing menu...")

def handle_bash_text_processing():
    while True:
        clear_screen()
        commands = [
            ("grep", "Search text patterns in files"),
            ("sed", "Stream editor for filtering and transforming text"),
            ("awk", "Pattern scanning and processing language"),
            ("cat", "Display file contents"),
            ("sort", "Sort lines of text files"),
            ("uniq", "Report or omit repeated lines"),
            ("cut", "Extract columns from files"),
            ("tr", "Translate or delete characters"),
            ("wc", "Word, line, character, and byte count")
        ]
        
        print("\n" + "="*60)
        print("TEXT PROCESSING COMMANDS")
        print("="*60)
        
        for i, (cmd, desc) in enumerate(commands, 1):
            print(f"{i:<2}. {cmd:<12} - {desc}")
        
        print(f"{len(commands)+1:<2}. Back to Bash Menu")
        print("\n" + "-"*60)
        
        try:
            choice = input(f"\nEnter your choice (1-{len(commands)+1}): ").strip()
            choice_num = int(choice)
            
            if choice_num == 1:  # grep
                show_command_details(
                    "grep",
                    "grep - Search text patterns in files",
                    "Searches for patterns in files using regular expressions. One of the most powerful text search tools in Unix/Linux.",
                    "grep [OPTIONS] PATTERN [FILE...]",
                    [
                        "grep 'hello' file.txt                    # Search for 'hello' in file.txt",
                        "grep -i 'error' *.log                   # Case-insensitive search in log files",
                        "grep -r 'function' /path/to/directory    # Recursive search in directory",
                        "grep -n 'TODO' *.py                     # Show line numbers with matches",
                        "grep -v 'debug' app.log                 # Show lines that DON'T contain 'debug'",
                        "ps aux | grep python                    # Find running Python processes"
                    ],
                    {
                        "-i": "Ignore case distinctions",
                        "-r, -R": "Recursive search in directories",
                        "-n": "Show line numbers with matches",
                        "-v": "Invert match (show non-matching lines)",
                        "-l": "Show only filenames with matches",
                        "-c": "Count matching lines",
                        "-A NUM": "Show NUM lines after match",
                        "-B NUM": "Show NUM lines before match",
                        "-C NUM": "Show NUM lines before and after match"
                    }
                )
            elif choice_num == 2:  # sed
                show_command_details(
                    "sed",
                    "sed - Stream editor for filtering and transforming text",
                    "A powerful stream editor that performs basic text transformations on an input stream. Ideal for simple text replacements and line manipulations.",
                    "sed [OPTIONS] 'script' [FILE...]",
                    [
                        "sed 's/old/new/g' file.txt              # Replace 'old' with 'new' globally",
                        "sed -i 's/foo/bar/g' *.txt              # Replace in-place in all .txt files",
                        "sed -n '10,20p' file.txt                # Print lines 10-20",
                        "sed '/pattern/d' file.txt               # Delete lines containing pattern",
                        "sed '3d' file.txt                       # Delete line 3",
                        "sed 's/^/> /' file.txt                  # Add '> ' to beginning of each line"
                    ],
                    {
                        "-i": "Edit files in-place (modify original file)",
                        "-n": "Suppress automatic printing of pattern space",
                        "-e": "Add script to commands to execute",
                        "-f": "Add script file to commands to execute",
                        "s/old/new/": "Substitute 'old' with 'new'",
                        "d": "Delete pattern space",
                        "p": "Print pattern space",
                        "q": "Quit (exit sed)"
                    }
                )
            elif choice_num == 3:  # awk
                show_command_details(
                    "awk",
                    "awk - Pattern scanning and processing language",
                    "A powerful programming language for pattern scanning and data extraction. Excellent for processing structured text and CSV files.",
                    "awk [OPTIONS] 'program' [FILE...]",
                    [
                        "awk '{print $1}' file.txt               # Print first column",
                        "awk '{print NF}' file.txt               # Print number of fields per line",
                        "awk '/pattern/ {print}' file.txt        # Print lines matching pattern",
                        "awk -F: '{print $1}' /etc/passwd        # Use ':' as field separator",
                        "awk '{sum += $1} END {print sum}' nums  # Sum first column",
                        "awk 'NR==5 {print}' file.txt           # Print line 5"
                    ],
                    {
                        "-F": "Field separator",
                        "-v": "Set variable",
                        "$0": "Entire line",
                        "$1, $2, $n": "Field 1, 2, n",
                        "NF": "Number of fields",
                        "NR": "Number of records (line number)",
                        "BEGIN": "Execute before processing",
                        "END": "Execute after processing"
                    }
                )
            elif choice_num == 4:  # cat
                show_command_details(
                    "cat",
                    "cat - Display file contents",
                    "Concatenate and display file contents. Simple but essential tool for viewing files.",
                    "cat [OPTIONS] [FILE...]",
                    [
                        "cat file.txt                            # Display file contents",
                        "cat file1.txt file2.txt                 # Display multiple files",
                        "cat -n file.txt                         # Display with line numbers",
                        "cat -b file.txt                         # Number non-blank lines only",
                        "cat > newfile.txt                       # Create new file (Ctrl+D to save)",
                        "cat file.txt | less                     # View large files with pagination"
                    ],
                    {
                        "-n": "Number all lines",
                        "-b": "Number non-blank lines",
                        "-s": "Squeeze multiple blank lines",
                        "-T": "Show tabs as ^I",
                        "-E": "Show line endings as $",
                        "-A": "Show all non-printing characters"
                    }
                )
            elif choice_num == 5:  # sort
                show_command_details(
                    "sort",
                    "sort - Sort lines of text files",
                    "Sort lines of text files according to various criteria. Essential for organizing data.",
                    "sort [OPTIONS] [FILE...]",
                    [
                        "sort file.txt                           # Sort lines alphabetically",
                        "sort -n numbers.txt                     # Sort numerically",
                        "sort -r file.txt                        # Reverse sort",
                        "sort -k2 file.txt                       # Sort by second column",
                        "sort -t: -k3 /etc/passwd                # Sort by 3rd field, ':' separator",
                        "sort -u file.txt                        # Sort and remove duplicates"
                    ],
                    {
                        "-n": "Sort numerically",
                        "-r": "Reverse sort order",
                        "-u": "Remove duplicates",
                        "-k": "Sort by specific column/field",
                        "-t": "Field separator",
                        "-f": "Ignore case",
                        "-M": "Sort by month names",
                        "-h": "Human-readable numbers (1K, 2M, etc.)"
                    }
                )
            elif choice_num == 6:  # uniq
                show_command_details(
                    "uniq",
                    "uniq - Report or omit repeated lines",
                    "Filter out repeated lines in a file. Usually used with sort to remove duplicates.",
                    "uniq [OPTIONS] [INPUT [OUTPUT]]",
                    [
                        "uniq file.txt                           # Remove consecutive duplicate lines",
                        "sort file.txt | uniq                    # Remove all duplicates",
                        "uniq -c file.txt                        # Count occurrences of each line",
                        "uniq -d file.txt                        # Show only duplicate lines",
                        "uniq -u file.txt                        # Show only unique lines",
                        "sort names.txt | uniq -c | sort -nr     # Count and sort by frequency"
                    ],
                    {
                        "-c": "Count occurrences",
                        "-d": "Only show duplicate lines",
                        "-u": "Only show unique lines",
                        "-i": "Ignore case",
                        "-f": "Skip first N fields",
                        "-s": "Skip first N characters",
                        "-w": "Compare only first N characters"
                    }
                )
            elif choice_num == 7:  # cut
                show_command_details(
                    "cut",
                    "cut - Extract columns from files",
                    "Extract specific columns or fields from each line of files. Great for processing CSV and structured data.",
                    "cut [OPTIONS] [FILE...]",
                    [
                        "cut -c1-10 file.txt                     # Extract characters 1-10",
                        "cut -f1,3 file.txt                      # Extract fields 1 and 3",
                        "cut -d: -f1 /etc/passwd                 # Extract usernames from passwd",
                        "cut -d, -f2-4 data.csv                  # Extract columns 2-4 from CSV",
                        "echo 'a:b:c:d' | cut -d: -f2-          # Extract from field 2 to end",
                        "ps aux | cut -c1-20                     # Extract first 20 characters"
                    ],
                    {
                        "-c": "Select by character position",
                        "-f": "Select by fields",
                        "-d": "Field delimiter",
                        "-s": "Don't print lines without delimiters",
                        "--complement": "Select complement of specified fields",
                        "--output-delimiter": "Use specified output delimiter"
                    }
                )
            elif choice_num == 8:  # tr
                show_command_details(
                    "tr",
                    "tr - Translate or delete characters",
                    "Translate, squeeze, or delete characters from standard input. Useful for character manipulation and text cleaning.",
                    "tr [OPTIONS] SET1 [SET2]",
                    [
                        "tr 'a-z' 'A-Z' < file.txt              # Convert lowercase to uppercase",
                        "tr -d '0-9' < file.txt                  # Delete all digits",
                        "tr -s ' ' < file.txt                    # Squeeze multiple spaces to single",
                        "echo 'hello world' | tr ' ' '_'         # Replace spaces with underscores",
                        "tr '\\n' ' ' < file.txt                  # Replace newlines with spaces",
                        "tr -cd '0-9\\n' < file.txt               # Keep only digits and newlines"
                    ],
                    {
                        "-d": "Delete characters in SET1",
                        "-s": "Squeeze repeated characters",
                        "-c": "Complement SET1 (use everything except SET1)",
                        "-t": "Truncate SET1 to length of SET2",
                        "a-z": "Lowercase letters",
                        "A-Z": "Uppercase letters",
                        "0-9": "Digits",
                        "\\n": "Newline character"
                    }
                )
            elif choice_num == 9:  # wc
                show_command_details(
                    "wc",
                    "wc - Word, line, character, and byte count",
                    "Count lines, words, characters, and bytes in files. Essential for text analysis and statistics.",
                    "wc [OPTIONS] [FILE...]",
                    [
                        "wc file.txt                             # Show lines, words, characters",
                        "wc -l file.txt                          # Count lines only",
                        "wc -w file.txt                          # Count words only",
                        "wc -c file.txt                          # Count characters/bytes only",
                        "find . -name '*.py' | xargs wc -l       # Count lines in all Python files",
                        "ls -1 | wc -l                           # Count files in directory"
                    ],
                    {
                        "-l": "Count lines only",
                        "-w": "Count words only",
                        "-c": "Count bytes only",
                        "-m": "Count characters only",
                        "-L": "Length of longest line",
                        "--files0-from": "Read file names from file (NUL terminated)"
                    }
                )
            elif choice_num == len(commands) + 1:
                break
            elif 1 <= choice_num <= len(commands):
                cmd_name = commands[choice_num-1][0]
                clear_screen()
                print(f"\nDetailed information for '{cmd_name}' is not yet available.")
                print("This feature is being developed.")
                input("\nPress Enter to continue...")
            else:
                clear_screen()
                print(f"\nInvalid choice. Please enter 1-{len(commands)+1}.")
                input("Press Enter to continue...")
                
        except ValueError:
            clear_screen()
            print("\nInvalid input. Please enter a number.")
            input("Press Enter to continue...")
        except KeyboardInterrupt:
            break

def handle_bash_system_info():
    while True:
        clear_screen()
        commands = [
            ("ps", "Show running processes"),
            ("top", "Display and update sorted information about running processes"),
            ("htop", "Interactive process viewer (enhanced top)"),
            ("df", "Show disk space usage of file systems"),
            ("du", "Show directory space usage"),
            ("free", "Display memory usage information"),
            ("uname", "System information"),
            ("uptime", "Show system uptime and load"),
            ("whoami", "Display current username"),
            ("id", "Display user and group IDs")
        ]
        
        print("\n" + "="*60)
        print("SYSTEM INFORMATION COMMANDS")
        print("="*60)
        
        for i, (cmd, desc) in enumerate(commands, 1):
            print(f"{i:<2}. {cmd:<12} - {desc}")
        
        print(f"{len(commands)+1:<2}. Back to Bash Menu")
        print("\n" + "-"*60)
        
        try:
            choice = input(f"\nEnter your choice (1-{len(commands)+1}): ").strip()
            choice_num = int(choice)
            
            if choice_num == 1:  # ps
                show_command_details(
                    "ps",
                    "ps - Show running processes",
                    "Display information about running processes. Essential for system monitoring and troubleshooting.",
                    "ps [OPTIONS]",
                    [
                        "ps                                       # Show processes in current session",
                        "ps aux                                   # Show all processes with details",
                        "ps -ef                                   # Show all processes (alternative format)",
                        "ps -u username                          # Show processes for specific user",
                        "ps -p 1234                              # Show specific process by PID",
                        "ps aux | grep python                    # Find Python processes"
                    ],
                    {
                        "a": "Show processes for all users",
                        "u": "Display user-oriented format",
                        "x": "Show processes not attached to terminal",
                        "-e": "Show all processes",
                        "-f": "Full format listing",
                        "-l": "Long format",
                        "-p": "Select by process ID",
                        "-u": "Select by effective user ID"
                    }
                )
            elif choice_num == 2:  # top
                show_command_details(
                    "top",
                    "top - Display and update sorted information about running processes",
                    "Real-time display of running processes. Shows CPU and memory usage, updated continuously.",
                    "top [OPTIONS]",
                    [
                        "top                                      # Display running processes",
                        "top -u username                         # Show processes for specific user",
                        "top -p 1234,5678                        # Monitor specific PIDs",
                        "top -n 1                                # Run once and exit",
                        "top -b -n 1 > snapshot.txt              # Batch mode to file"
                    ],
                    {
                        "-u": "Monitor specific user",
                        "-p": "Monitor specific PIDs",
                        "-n": "Number of iterations before exit",
                        "-b": "Batch mode (no interactive commands)",
                        "-d": "Delay between updates",
                        "-H": "Show individual threads",
                        "-i": "Ignore idle processes",
                        "-S": "Show cumulative CPU time"
                    }
                )
            elif choice_num == 3:  # htop
                show_command_details(
                    "htop",
                    "htop - Interactive process viewer (enhanced top)",
                    "Enhanced version of top with better interface and more features. May need to be installed separately.",
                    "htop [OPTIONS]",
                    [
                        "htop                                     # Interactive process viewer",
                        "htop -u username                        # Show processes for specific user",
                        "htop -p 1234,5678                       # Monitor specific PIDs",
                        "htop --sort-key PERCENT_CPU             # Sort by CPU usage",
                        "htop --tree                             # Show process tree"
                    ],
                    {
                        "-u": "Show processes for specific user",
                        "-p": "Monitor specific PIDs",
                        "--sort-key": "Sort by specified column",
                        "--tree": "Show process tree view",
                        "-d": "Update delay",
                        "-C": "Monochrome mode",
                        "-h": "Show help",
                        "F1-F10": "Function keys for various actions"
                    }
                )
            elif choice_num == 4:  # df
                show_command_details(
                    "df",
                    "df - Show disk space usage of file systems",
                    "Display filesystem disk space usage. Essential for monitoring storage capacity.",
                    "df [OPTIONS] [FILESYSTEM...]",
                    [
                        "df                                       # Show all mounted filesystems",
                        "df -h                                    # Human-readable sizes (KB, MB, GB)",
                        "df -T                                    # Show filesystem type",
                        "df /home                                 # Show usage for specific filesystem",
                        "df -i                                    # Show inode usage instead of blocks",
                        "df -h --total                           # Show total summary"
                    ],
                    {
                        "-h": "Human-readable sizes",
                        "-T": "Show filesystem type",
                        "-i": "Show inode information",
                        "-a": "Include dummy filesystems",
                        "-l": "Local filesystems only",
                        "-t": "Include only specified filesystem types",
                        "-x": "Exclude specified filesystem types",
                        "--total": "Show grand total"
                    }
                )
            elif choice_num == 5:  # du
                show_command_details(
                    "du",
                    "du - Show directory space usage",
                    "Display directory space usage. Useful for finding which directories are using the most space.",
                    "du [OPTIONS] [DIRECTORY...]",
                    [
                        "du                                       # Show usage for current directory",
                        "du -h                                    # Human-readable sizes",
                        "du -s *                                  # Summary for each item in directory",
                        "du -ah                                   # Show all files and directories",
                        "du -h --max-depth=1                     # Limit depth of subdirectories",
                        "du -sh /home/*                          # Summary of home directories"
                    ],
                    {
                        "-h": "Human-readable sizes",
                        "-s": "Summary only (total for each argument)",
                        "-a": "Show sizes of all files, not just directories",
                        "-c": "Show grand total",
                        "-d": "Maximum depth of subdirectories",
                        "-x": "Skip directories on different filesystems",
                        "-L": "Follow symbolic links",
                        "--exclude": "Exclude files matching pattern"
                    }
                )
            elif choice_num == 6:  # free
                show_command_details(
                    "free",
                    "free - Display memory usage information",
                    "Display amount of free and used memory in the system including RAM and swap space.",
                    "free [OPTIONS]",
                    [
                        "free                                     # Show memory usage",
                        "free -h                                  # Human-readable sizes (KB, MB, GB)",
                        "free -m                                  # Show in megabytes",
                        "free -g                                  # Show in gigabytes",
                        "free -s 5                               # Update every 5 seconds",
                        "free -t                                  # Show total line"
                    ],
                    {
                        "-h": "Human-readable sizes",
                        "-b": "Show in bytes",
                        "-k": "Show in kilobytes (default)",
                        "-m": "Show in megabytes",
                        "-g": "Show in gigabytes",
                        "-t": "Show total (RAM + swap)",
                        "-s": "Update every N seconds",
                        "-c": "Update N times then exit"
                    }
                )
            elif choice_num == 7:  # uname
                show_command_details(
                    "uname",
                    "uname - System information",
                    "Print system information including kernel name, version, and hardware details.",
                    "uname [OPTIONS]",
                    [
                        "uname                                    # Show kernel name",
                        "uname -a                                 # Show all information",
                        "uname -r                                 # Show kernel version",
                        "uname -m                                 # Show machine hardware name",
                        "uname -p                                 # Show processor type",
                        "uname -o                                 # Show operating system"
                    ],
                    {
                        "-a": "Show all information",
                        "-s": "Kernel name (default)",
                        "-n": "Network node hostname",
                        "-r": "Kernel release",
                        "-v": "Kernel version",
                        "-m": "Machine hardware name",
                        "-p": "Processor type",
                        "-i": "Hardware platform",
                        "-o": "Operating system"
                    }
                )
            elif choice_num == 8:  # uptime
                show_command_details(
                    "uptime",
                    "uptime - Show system uptime and load",
                    "Show how long the system has been running and current load averages.",
                    "uptime [OPTIONS]",
                    [
                        "uptime                                   # Show uptime and load",
                        "uptime -p                                # Show uptime in pretty format",
                        "uptime -s                                # Show system boot time",
                        "uptime --help                           # Show help information"
                    ],
                    {
                        "-p": "Show uptime in pretty format",
                        "-s": "Show system boot time",
                        "--help": "Display help information",
                        "--version": "Display version information",
                        "Load averages": "1, 5, 15 minute averages",
                        "Users": "Number of logged in users"
                    }
                )
            elif choice_num == 9:  # whoami
                show_command_details(
                    "whoami",
                    "whoami - Display current username",
                    "Print the username of the current effective user. Simple but useful for scripts and verification.",
                    "whoami",
                    [
                        "whoami                                   # Show current username",
                        "echo \"Current user: $(whoami)\"          # Use in scripts",
                        "sudo whoami                             # Shows 'root' when using sudo",
                        "whoami > current_user.txt               # Save username to file"
                    ],
                    {
                        "No options": "whoami takes no options",
                        "Exit status": "0 if successful",
                        "Alternative": "Use 'id -un' for same result",
                        "Script usage": "Useful in shell scripts",
                        "Permission check": "Shows effective user, not real user"
                    }
                )
            elif choice_num == 10:  # id
                show_command_details(
                    "id",
                    "id - Display user and group IDs",
                    "Print user and group IDs for specified user or current user. Shows detailed identity information.",
                    "id [OPTIONS] [USER]",
                    [
                        "id                                       # Show current user's IDs",
                        "id username                             # Show specific user's IDs",
                        "id -u                                    # Show only user ID",
                        "id -g                                    # Show only group ID",
                        "id -G                                    # Show all group IDs",
                        "id -un                                   # Show username instead of ID"
                    ],
                    {
                        "-u": "Show only effective user ID",
                        "-g": "Show only effective group ID",
                        "-G": "Show all group IDs",
                        "-n": "Show names instead of numbers",
                        "-r": "Show real ID instead of effective",
                        "-a": "Ignored for compatibility",
                        "-Z": "Show security context",
                        "--help": "Display help information"
                    }
                )
            elif choice_num == len(commands) + 1:
                break
            else:
                clear_screen()
                print(f"\nInvalid choice. Please enter 1-{len(commands)+1}.")
                input("Press Enter to continue...")
                
        except ValueError:
            clear_screen()
            print("\nInvalid input. Please enter a number.")
            input("Press Enter to continue...")
        except KeyboardInterrupt:
            break

def handle_bash_process_mgmt():
    clear_screen()
    commands = {
        "kill": "Terminate processes by PID",
        "killall": "Kill processes by name",
        "pkill": "Kill processes by name pattern",
        "jobs": "Show active jobs in current shell",
        "bg": "Put jobs in background",
        "fg": "Bring jobs to foreground",
        "nohup": "Run commands immune to hangups",
        "screen": "Create detachable terminal sessions",
        "tmux": "Terminal multiplexer",
        "pgrep": "Find process IDs by name"
    }
    
    print("\n" + "="*60)
    print("PROCESS MANAGEMENT COMMANDS")
    print("="*60)
    
    for cmd, desc in commands.items():
        print(f"{cmd:<12} - {desc}")
    
    print("\n" + "-"*60)
    input("Press Enter to return to Bash menu...")

def handle_choice_1():
    while True:
        display_bash_menu()
        
        try:
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == '1':
                handle_bash_file_operations()
            elif choice == '2':
                handle_bash_text_processing()
            elif choice == '3':
                handle_bash_system_info()
            elif choice == '4':
                handle_bash_process_mgmt()
            elif choice == '5':
                break
            else:
                clear_screen()
                print("\nInvalid choice. Please enter 1, 2, 3, 4, or 5.")
                input("Press Enter to continue...")
                
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            input("Press Enter to continue...")

def handle_choice_2():
    print("\nCommand Prompt commands coming soon!")
    print("This feature is under development.")
    input("Press Enter to continue...")

def handle_choice_3():
    print("\nPowerShell commands coming soon!")
    print("This feature is under development.")
    input("Press Enter to continue...")

def main():
    screen_manager.save_cursor_position()
    while True:
        display_main_menu()
        
        try:
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '1':
                handle_choice_1()
            elif choice == '2':
                handle_choice_2()
            elif choice == '3':
                handle_choice_3()
            elif choice == '4':
                print("\nExiting program...")
                break
            else:
                clear_screen()
                print("\nInvalid choice. Please enter 1, 2, 3, or 4.")
                input("Press Enter to continue...")
                
        except KeyboardInterrupt:
            print("\n\nExiting program...")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()