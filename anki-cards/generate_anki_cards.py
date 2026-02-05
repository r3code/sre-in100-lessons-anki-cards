import json
import csv

def generate_anki_cards(input_file, output_csv):
    """
    Generate Anki flashcards from the optimized lessons JSON.
    
    Creates multiple types of cards for effective learning:
    1. Core Concept Cards (TLDR + Real Insight)
    2. Practical Application Cards (Try This)
    3. Industry Wisdom Cards (Google Says)
    4. Real World Example Cards (Real Example)
    5. Pro Tips Cards (Bonus Insight)
    """
    
    # Read the input file
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Create a mapping of theme IDs to titles for context
    theme_map = {theme['id']: theme['title'] for theme in data['themes']}
    
    # Prepare CSV file for Anki import
    with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        
        # Write header
        writer.writerow(['Card_Type', 'Front', 'Back', 'Tags'])
        
        # Process each lesson
        for lesson in data['lessons']:
            lesson_id = lesson['id']
            theme_id = lesson['themeId']
            theme_title = theme_map[theme_id]
            title = lesson['title']
            sections = lesson['sections']
            
            # Tags for all cards
            tags = f"sre lesson-{lesson_id} theme-{theme_id}"
            
            # Card Type 1: Core Concept Cards
            if 'tldr' in sections and 'realInsight' in sections:
                front = f"{title}\n\nTLDR: {sections['tldr']}"
                back = f"Key Concept:\n{sections['realInsight']}"
                writer.writerow(['Core Concept', front, back, tags])
            
            # Card Type 2: Practical Application Cards
            if 'tryThis' in sections:
                front = f"{title}\n\nWhat should you do in practice?"
                back = f"Practical Application:\n{sections['tryThis']}"
                writer.writerow(['Practical Application', front, back, tags])
            
            # Card Type 3: Industry Wisdom Cards
            if 'googleSays' in sections:
                front = f"{title}\n\nWhat does Google say about this?"
                back = f"Google's Wisdom:\n{sections['googleSays']}"
                writer.writerow(['Industry Wisdom', front, back, tags])
            
            # Card Type 4: Real World Example Cards
            if 'realExample' in sections:
                front = f"{title}\n\nCan you recall a real-world example?"
                back = f"Real Example:\n{sections['realExample']}"
                writer.writerow(['Real Example', front, back, tags])
            
            # Card Type 5: Pro Tips Cards
            if 'bonusInsight' in sections:
                bonus = sections['bonusInsight']
                front = f"{title}\n\n{bonus.get('type', 'Additional Insight')}:"
                back = bonus.get('content', '')
                writer.writerow(['Pro Tip', front, back, tags])
        
    print(f"Generated Anki flashcards written to {output_csv}")

def generate_concise_cards(input_file, output_csv):
    """
    Generate more concise Anki flashcards focusing on Q&A format.
    """
    
    # Read the input file
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Create a mapping of theme IDs to titles for context
    theme_map = {theme['id']: theme['title'] for theme in data['themes']}
    
    # Prepare CSV file for Anki import
    with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        
        # Write header
        writer.writerow(['Question', 'Answer', 'Tags'])
        
        # Process each lesson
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
        
    print(f"Generated concise Anki flashcards written to {output_csv}")

if __name__ == '__main__':
    input_file = 'lessons_optimized_better.json'
    
    # Generate two versions - one with explicit card types, another with Q&A format
    generate_anki_cards(input_file, 'anki_cards_detailed.csv')
    generate_concise_cards(input_file, 'anki_cards_qa.csv')
    
    print("Two versions of Anki flashcards have been generated:")
    print("1. anki_cards_detailed.csv - With explicit card types")
    print("2. anki_cards_qa.csv - With question/answer format")
    print("\nTo import into Anki:")
    print("1. Open Anki")
    print("2. Create a new deck (e.g., 'SRE Lessons')")
    print("3. Go to Import and select one of the CSV files")
    print("4. Map the fields appropriately")
    print("5. Set the delimiter to 'Comma'")