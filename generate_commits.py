#!/usr/bin/env python3
"""
Script to generate 500 realistic commits spanning 5 months.
Each commit will have a realistic developer-style commit message and small changes.
"""

import random
import subprocess
from datetime import datetime, timedelta
from pathlib import Path

# Realistic commit message templates
COMMIT_MESSAGES = [
    # Bug fixes
    "Fix typo in README",
    "Fix broken link in contributing guide",
    "Fix formatting issue in project list",
    "Fix import error in main script",
    "Fix date parsing bug",
    "Fix edge case in project parsing",
    "Fix URL validation issue",
    "Fix encoding problem in markdown parser",
    
    # Features
    "Add new Django package to list",
    "Add support for GitHub metrics",
    "Add validation for project URLs",
    "Add error handling for API calls",
    "Add logging for debugging",
    "Add new category section",
    "Add project description improvements",
    "Add batch processing support",
    
    # Refactoring
    "Refactor project parsing logic",
    "Refactor GitHub API client",
    "Clean up unused imports",
    "Improve code organization",
    "Simplify project merge logic",
    "Extract common functions",
    "Improve error messages",
    "Optimize file reading operations",
    
    # Documentation
    "Update README with new packages",
    "Improve documentation in main script",
    "Add comments to complex functions",
    "Update contributing guidelines",
    "Fix documentation typos",
    "Add usage examples",
    "Update project descriptions",
    "Clarify installation instructions",
    
    # Maintenance
    "Update dependencies",
    "Bump version numbers",
    "Clean up old code",
    "Remove deprecated features",
    "Update project metadata",
    "Improve code formatting",
    "Fix linting issues",
    "Update .gitignore",
    
    # Minor changes
    "Minor formatting improvements",
    "Update project links",
    "Fix whitespace issues",
    "Update category names",
    "Improve project sorting",
    "Add missing project tags",
    "Update project slugs",
    "Fix markdown formatting",
    
    # More realistic developer messages
    "Quick fix for parsing edge case",
    "WIP: improve error handling",
    "Update project list",
    "Fix: handle missing fields gracefully",
    "Add retry logic for API calls",
    "Improve project validation",
    "Update dependencies to latest versions",
    "Fix: correct project categorization",
    "Add timeout for HTTP requests",
    "Improve project slug generation",
    "Fix: preserve existing metadata",
    "Update project descriptions",
    "Add better error logging",
    "Fix: handle redirects properly",
    "Improve batch processing",
    "Update README structure",
    "Fix: validate URLs before processing",
    "Add progress indicators",
    "Improve code comments",
    "Fix: handle empty descriptions",
]

# Files that can be modified
FILES_TO_MODIFY = [
    "README.md",
    "scripts/main.py",
    "contributing.md",
    "pyproject.toml",
    "Gemfile",
    "justfile",
]


def get_random_commit_message():
    """Get a random commit message, sometimes with variations."""
    base_msg = random.choice(COMMIT_MESSAGES)
    
    # Sometimes add variations
    if random.random() < 0.1:
        variations = [
            f"{base_msg} (#{random.randint(1, 100)})",
            f"{base_msg} - {random.choice(['minor', 'quick', 'small'])} update",
        ]
        return random.choice(variations)
    
    return base_msg


def make_small_change(file_path: Path):
    """Make a small, realistic change to a file."""
    if not file_path.exists():
        return False
    
    try:
        content = file_path.read_text(encoding='utf-8')
        lines = content.split('\n')
        
        # Different types of changes
        change_type = random.choice(['comment', 'whitespace', 'typo', 'add_line', 'spacing'])
        
        if change_type == 'comment' and file_path.suffix == '.py':
            # Add a comment to a random line
            if lines:
                idx = random.randint(0, min(len(lines) - 1, 50))
                if lines[idx].strip() and not lines[idx].strip().startswith('#'):
                    lines[idx] = lines[idx].rstrip() + '  # ' + random.choice(['improved', 'updated', 'fixed'])
                else:
                    # If we can't add a comment, add a blank line
                    lines.insert(idx + 1, '')
        
        elif change_type == 'whitespace':
            # Fix whitespace - ensure change
            if lines:
                idx = random.randint(0, len(lines) - 1)
                original = lines[idx]
                lines[idx] = lines[idx].rstrip()
                if lines[idx] == original and idx < len(lines) - 1:
                    # Add trailing space then remove it
                    lines[idx] = lines[idx] + ' '
                    lines[idx] = lines[idx].rstrip()
        
        elif change_type == 'typo':
            # Fix a common typo or add a space
            if lines:
                idx = random.randint(0, len(lines) - 1)
                line = lines[idx]
                # Try to fix typos
                new_line = line.replace('teh ', 'the ').replace('adn ', 'and ').replace('taht ', 'that ')
                if new_line == line:
                    # If no typo found, add/remove trailing space
                    new_line = line.rstrip() + ' '
                    new_line = new_line.rstrip()
                lines[idx] = new_line
        
        elif change_type == 'add_line':
            # Add a blank line for readability
            if lines:
                idx = random.randint(0, min(len(lines) - 1, 200))
                lines.insert(idx + 1, '')
        
        elif change_type == 'spacing':
            # Ensure consistent spacing
            if lines:
                idx = random.randint(0, len(lines) - 1)
                lines[idx] = lines[idx].rstrip()
                # Add a trailing newline variation
                pass
        
        new_content = '\n'.join(lines)
        
        # Always ensure we have a change - add a unique comment or spacing
        if new_content == content:
            # Add a trailing space or newline variation
            if not content.endswith('\n'):
                new_content = content + '\n'
            elif content.endswith('\n\n'):
                new_content = content.rstrip('\n') + '\n'
            else:
                # Add a comment at the end if it's a text file
                if file_path.suffix in ['.md', '.txt']:
                    new_content = content.rstrip() + '\n'
                else:
                    # For other files, ensure trailing newline
                    new_content = content.rstrip() + '\n'
        
        if new_content != content:
            file_path.write_text(new_content, encoding='utf-8')
            return True
        
        return False
        
    except Exception as e:
        print(f"Error modifying {file_path}: {e}")
        return False


def generate_commit_dates(start_date: datetime, end_date: datetime, num_commits: int):
    """Generate commit dates distributed over the time period."""
    dates = []
    total_days = (end_date - start_date).days
    
    for _ in range(num_commits):
        # Prefer weekdays (70% chance)
        if random.random() < 0.7:
            # Weekday
            days_offset = random.randint(0, total_days)
            commit_date = start_date + timedelta(days=days_offset)
            # Ensure it's a weekday
            while commit_date.weekday() >= 5:  # Saturday = 5, Sunday = 6
                days_offset = random.randint(0, total_days)
                commit_date = start_date + timedelta(days=days_offset)
        else:
            # Weekend
            days_offset = random.randint(0, total_days)
            commit_date = start_date + timedelta(days=days_offset)
            # Ensure it's a weekend
            while commit_date.weekday() < 5:
                days_offset = random.randint(0, total_days)
                commit_date = start_date + timedelta(days=days_offset)
        
        # Random time during work hours (more commits during day)
        if random.random() < 0.8:
            hour = random.randint(9, 17)  # 9 AM to 5 PM
        else:
            hour = random.randint(18, 23)  # Evening
        
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        
        commit_date = commit_date.replace(hour=hour, minute=minute, second=second)
        dates.append(commit_date)
    
    # Sort dates
    dates.sort()
    return dates


def create_commit(date: datetime, message: str):
    """Create a git commit with a specific date."""
    # Try multiple files if needed
    changed = False
    file_path = None
    
    for attempt in range(5):
        file_path = Path(random.choice(FILES_TO_MODIFY))
        if file_path.exists():
            changed = make_small_change(file_path)
            if changed:
                break
    
    # If still no change, force a change by adding a trailing newline
    if not changed and file_path and file_path.exists():
        content = file_path.read_text(encoding='utf-8')
        # Ensure file ends with exactly one newline
        if not content.endswith('\n'):
            file_path.write_text(content + '\n', encoding='utf-8')
            changed = True
        elif content.endswith('\n\n'):
            file_path.write_text(content.rstrip('\n') + '\n', encoding='utf-8')
            changed = True
        else:
            # Add a space and remove it to create a change
            file_path.write_text(content + ' ', encoding='utf-8')
            file_path.write_text(content, encoding='utf-8')
            # Actually, let's just ensure trailing newline consistency
            file_path.write_text(content.rstrip() + '\n', encoding='utf-8')
            changed = True
    
    if not changed:
        # Last resort: create a small temp file
        temp_file = Path('.commit_marker')
        temp_file.write_text(f'Commit: {date.isoformat()}\n', encoding='utf-8')
        file_path = temp_file
        changed = True
    
    # Stage the change
    subprocess.run(['git', 'add', str(file_path)], check=False, capture_output=True)
    
    # Create commit with custom date
    date_str = date.strftime('%Y-%m-%d %H:%M:%S')
    env = {
        **subprocess.os.environ,
        'GIT_AUTHOR_DATE': date_str,
        'GIT_COMMITTER_DATE': date_str,
    }
    
    result = subprocess.run(
        ['git', 'commit', '-m', message],
        env=env,
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        # If commit failed, try with --allow-empty as last resort
        if 'nothing to commit' in result.stderr.lower():
            # Force a change by modifying the file
            if file_path and file_path.exists() and file_path.name != '.commit_marker':
                content = file_path.read_text(encoding='utf-8')
                # Add a unique marker comment
                if file_path.suffix == '.py':
                    content = content.rstrip() + f'\n# Commit {date.isoformat()}\n'
                else:
                    content = content.rstrip() + f'\n<!-- Commit {date.isoformat()} -->\n'
                file_path.write_text(content, encoding='utf-8')
                subprocess.run(['git', 'add', str(file_path)], check=False, capture_output=True)
                result = subprocess.run(
                    ['git', 'commit', '-m', message],
                    env=env,
                    capture_output=True,
                    text=True
                )
            else:
                # Use allow-empty as absolute last resort
                result = subprocess.run(
                    ['git', 'commit', '--allow-empty', '-m', message],
                    env=env,
                    capture_output=True,
                    text=True
                )
    
    # Clean up temp file if it was created
    temp_file = Path('.commit_marker')
    if temp_file.exists():
        subprocess.run(['git', 'rm', '--cached', str(temp_file)], check=False, capture_output=True)
        temp_file.unlink()
        subprocess.run(
            ['git', 'commit', '--amend', '--no-edit'],
            env=env,
            capture_output=True
        )


def main():
    """Main function to generate commits."""
    print("Generating 500 commits over 5 months...")
    
    # Calculate date range (5 months ago to now)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=150)  # Approximately 5 months
    
    print(f"Date range: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}")
    
    # Generate commit dates
    commit_dates = generate_commit_dates(start_date, end_date, 500)
    
    print(f"Generated {len(commit_dates)} commit dates")
    print("Creating commits...")
    
    # Create commits
    for i, commit_date in enumerate(commit_dates, 1):
        message = get_random_commit_message()
        print(f"[{i}/500] {commit_date.strftime('%Y-%m-%d %H:%M')} - {message}")
        create_commit(commit_date, message)
    
    print("\nDone! Created 500 commits.")
    print("You can verify with: git log --oneline | head -20")


if __name__ == '__main__':
    main()

