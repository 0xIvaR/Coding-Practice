"""
Auto-create new day folder for 100 Days of Python Challenge
Usage: python create_day.py [day_number]
Example: python create_day.py 3
"""

import os
import sys
from datetime import datetime


def create_day_folder(day_num):
    """Create a new day folder with template files."""
    
    # Validate day number
    if not 1 <= day_num <= 100:
        print("❌ Error: Day number must be between 1 and 100")
        return False
    
    # Create folder name with zero-padding
    folder_name = f"Day{day_num:02d}"
    
    # Check if folder already exists
    if os.path.exists(folder_name):
        print(f"⚠️  Warning: {folder_name} already exists!")
        response = input("Do you want to overwrite? (y/n): ")
        if response.lower() != 'y':
            print("❌ Operation cancelled")
            return False
    
    # Create the folder
    os.makedirs(folder_name, exist_ok=True)
    
    # Create notes.md template
    notes_content = f"""# Day {day_num:02d} - [Topic Name]

## 📚 What I Learned Today

- 
- 
- 

## 🔑 Key Concepts

### Concept 1


### Concept 2


## 💡 Code Snippets

```python
# Example code here
```

## 🤔 Challenges Faced

- 

## ✅ Solutions Found

- 

## 🔗 Resources Used

- 
- 

## 📝 Notes for Tomorrow

- 

---

**Date:** {datetime.now().strftime('%B %d, %Y')}  
**Time Spent:** [Add time]  
**Mood:** [How did it go?]
"""
    
    # Create practice.py template
    practice_content = f'''"""
Day {day_num:02d} - [Topic Name]
Author: [Your Name]
Date: {datetime.now().strftime('%B %d, %Y')}

Description:
    [Brief description of what this script does]
"""

# Your code here

def main():
    """Main function to run the day's practice code."""
    print("Day {day_num:02d} - Python Practice")
    # Add your practice code here
    pass


if __name__ == "__main__":
    main()
'''
    
    # Write the files
    with open(os.path.join(folder_name, "notes.md"), "w", encoding="utf-8") as f:
        f.write(notes_content)
    
    with open(os.path.join(folder_name, "practice.py"), "w", encoding="utf-8") as f:
        f.write(practice_content)
    
    print(f"✅ Successfully created {folder_name}/")
    print(f"   📝 {folder_name}/notes.md")
    print(f"   🐍 {folder_name}/practice.py")
    print(f"\n💡 Next steps:")
    print(f"   1. Open {folder_name}/notes.md and add your learnings")
    print(f"   2. Write code in {folder_name}/practice.py")
    print(f"   3. Run: python {folder_name}/practice.py")
    print(f"   4. Commit: git add . && git commit -m 'Day {day_num:02d} - [Topic] + practice completed'")
    print(f"   5. Push: git push")
    
    return True


def main():
    """Main entry point."""
    if len(sys.argv) != 2:
        print("Usage: python create_day.py [day_number]")
        print("Example: python create_day.py 3")
        sys.exit(1)
    
    try:
        day_num = int(sys.argv[1])
        create_day_folder(day_num)
    except ValueError:
        print("❌ Error: Day number must be an integer")
        sys.exit(1)


if __name__ == "__main__":
    main()
