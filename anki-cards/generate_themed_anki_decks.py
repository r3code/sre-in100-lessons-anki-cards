import json
import csv
import os

def generate_themed_anki_decks(input_file, output_dir='anki_decks'):
    """
    Generate separate Anki decks for each theme.
    
    Creates individual CSV files for each theme that can be imported as separate decks.
    Also creates a master deck with all cards.
    """
    
    # Create output directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Read the input file
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Create a mapping of theme IDs to titles
    theme_map = {theme['id']: theme['title'] for theme in data['themes']}
    
    # Group lessons by theme
    lessons_by_theme = {}
    for lesson in data['lessons']:
        theme_id = lesson['themeId']
        if theme_id not in lessons_by_theme:
            lessons_by_theme[theme_id] = []
        lessons_by_theme[theme_id].append(lesson)
    
    # Generate separate decks for each theme
    for theme_id, theme_lessons in lessons_by_theme.items():
        theme_title = theme_map[theme_id]
        # Create a safe filename
        safe_theme_title = "".join(c for c in theme_title if c.isalnum() or c in (' ', '-', '_')).rstrip()
        safe_theme_title = safe_theme_title.replace(' ', '_')
        filename = f"{theme_id:02d}_{safe_theme_title}.csv"
        filepath = os.path.join(output_dir, filename)
        
        # Generate cards for this theme
        with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            
            # Write header
            writer.writerow(['Question', 'Answer', 'Tags'])
            
            # Process each lesson in this theme
            for lesson in theme_lessons:
                lesson_id = lesson['id']
                title = lesson['title']
                sections = lesson['sections']
                
                # Tags for all cards
                tags = f"sre lesson-{lesson_id} theme-{theme_id} \"{theme_title.replace(' ', '_')}\""
                
                # Question Type 1: What is this concept?
                if 'tldr' in sections and 'realInsight' in sections:
                    question = f"What is '{title}'?"
                    answer = f"{sections['tldr']}\n\n{sections['realInsight']}"
                    writer.writerow([question, answer, tags])
                
                # Question Type 2: How to apply this?
                if 'tryThis' in sections:
                    question = f"How can you apply '{title}' in practice?"
                    answer = sections['tryThis']
                    writer.writerow([question, answer, tags])
                
                # Question Type 3: Industry perspective
                if 'googleSays' in sections:
                    question = f"What does Google say about '{title}'?"
                    answer = sections['googleSays']
                    writer.writerow([question, answer, tags])
                
                # Question Type 4: Real world example
                if 'realExample' in sections:
                    question = f"What's a real example of '{title}'?"
                    answer = sections['realExample']
                    writer.writerow([question, answer, tags])
                
                # Question Type 5: Pro tips
                if 'bonusInsight' in sections:
                    bonus = sections['bonusInsight']
                    tip_type = bonus.get('type', 'Additional Insight')
                    question = f"{tip_type} for '{title}':"
                    answer = bonus.get('content', '')
                    writer.writerow([question, answer, tags])
        
        print(f"Generated Anki deck for theme '{theme_title}' ({len(theme_lessons)} lessons) -> {filename}")
    
    # Generate master deck with all cards
    master_filepath = os.path.join(output_dir, '00_SRE_All_Lessons.csv')
    with open(master_filepath, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        
        # Write header
        writer.writerow(['Question', 'Answer', 'Tags', 'Theme'])
        
        # Process all lessons
        for lesson in data['lessons']:
            lesson_id = lesson['id']
            theme_id = lesson['themeId']
            theme_title = theme_map[theme_id]
            title = lesson['title']
            sections = lesson['sections']
            
            # Tags for all cards
            tags = f"sre lesson-{lesson_id} theme-{theme_id} \"{theme_title.replace(' ', '_')}\""
            
            # Question Type 1: What is this concept?
            if 'tldr' in sections and 'realInsight' in sections:
                question = f"What is '{title}'?"
                answer = f"{sections['tldr']}\n\n{sections['realInsight']}"
                writer.writerow([question, answer, tags, theme_title])
            
            # Question Type 2: How to apply this?
            if 'tryThis' in sections:
                question = f"How can you apply '{title}' in practice?"
                answer = sections['tryThis']
                writer.writerow([question, answer, tags, theme_title])
            
            # Question Type 3: Industry perspective
            if 'googleSays' in sections:
                question = f"What does Google say about '{title}'?"
                answer = sections['googleSays']
                writer.writerow([question, answer, tags, theme_title])
            
            # Question Type 4: Real world example
            if 'realExample' in sections:
                question = f"What's a real example of '{title}'?"
                answer = sections['realExample']
                writer.writerow([question, answer, tags, theme_title])
            
            # Question Type 5: Pro tips
            if 'bonusInsight' in sections:
                bonus = sections['bonusInsight']
                tip_type = bonus.get('type', 'Additional Insight')
                question = f"{tip_type} for '{title}':"
                answer = bonus.get('content', '')
                writer.writerow([question, answer, tags, theme_title])
    
    print(f"Generated master Anki deck with all lessons -> 00_SRE_All_Lessons.csv")
    print(f"\nTotal decks generated: {len(lessons_by_theme) + 1}")
    print(f"Output directory: {output_dir}")

def display_theme_statistics(input_file):
    """
    Display statistics about themes and lessons.
    """
    # Read the input file
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Create a mapping of theme IDs to titles
    theme_map = {theme['id']: theme['title'] for theme in data['themes']}
    
    # Count lessons by theme
    lesson_counts = {}
    for lesson in data['lessons']:
        theme_id = lesson['themeId']
        if theme_id not in lesson_counts:
            lesson_counts[theme_id] = 0
        lesson_counts[theme_id] += 1
    
    print("Theme Statistics:")
    print("=" * 50)
    total_lessons = 0
    for theme_id in sorted(theme_map.keys()):
        theme_title = theme_map[theme_id]
        count = lesson_counts.get(theme_id, 0)
        total_lessons += count
        print(f"Theme {theme_id:2d}: {theme_title:<30} ({count:2d} lessons)")
    
    print("=" * 50)
    print(f"Total Themes: {len(theme_map)}")
    print(f"Total Lessons: {total_lessons}")

if __name__ == '__main__':
    input_file = 'lessons_optimized_better.json'
    
    # Display theme statistics
    display_theme_statistics(input_file)
    
    print("\nGenerating themed Anki decks...")
    generate_themed_anki_decks(input_file)
    
    print("\nInstructions for importing into Anki:")
    print("1. Open Anki")
    print("2. For each CSV file:")
    print("   a. Go to Import File")
    print("   b. Select the CSV file from the anki_decks folder")
    print("   c. Map the fields: Question->Front, Answer->Back, Tags->Tags")
    print("   d. Set the deck name based on the file name")
    print("   e. Set the delimiter to 'Comma'")
    print("3. Repeat for all theme files you want to import")