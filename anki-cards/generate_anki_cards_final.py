import json
import csv

def generate_anki_cards(input_file, output_file='sre_lessons_anki_cards.csv'):
    """
    Generate Anki flashcards from the structured lessons JSON.
    
    Creates multiple types of cards for effective learning:
    1. Core Concept Cards (Lesson title + TLDR -> Real Insight)
    2. Practical Application Cards (Lesson title + "What should you do?" -> Try This)
    3. Industry Wisdom Cards (Lesson title + "What does Google say?" -> Google Says)
    4. Real World Example Cards (Lesson title + "Real world example?" -> Real Example)
    5. Pro Tips Cards (Lesson title + "Pro tip or trap to avoid?" -> Bonus Insight)
    """
    
    # Read the input file
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Create a mapping of theme IDs to titles for context
    theme_map = {theme['id']: theme['title'] for theme in data['themes']}
    
    # Prepare CSV file for Anki import
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        
        # Write header
        writer.writerow(['Card_Type', 'Front', 'Back', 'Tags', 'Lesson_ID'])
        
        # Process each lesson
        card_count = 0
        for lesson in data['lessons']:
            lesson_id = lesson['id']
            theme_id = lesson['themeId']
            theme_title = theme_map[theme_id]
            title = lesson['title']
            sections = lesson['sections']
            
            # Clean theme title for tagging
            clean_theme = "".join(c for c in theme_title if c.isalnum() or c in (' ', '-', '_')).rstrip()
            clean_theme = clean_theme.replace(' ', '_')
            
            # Tags for all cards
            tags = f"sre_{clean_theme} lesson_{lesson_id}"
            
            # Card Type 1: Core Concept Cards
            if 'tldr' in sections and 'realInsight' in sections:
                front = f"<b>{title}</b><br><br><i>TLDR:</i> {sections['tldr']}"
                back = f"<b>Key Concept:</b><br>{sections['realInsight']}"
                writer.writerow(['Core Concept', front, back, tags, lesson_id])
                card_count += 1
            
            # Card Type 2: Practical Application Cards
            if 'tryThis' in sections:
                front = f"<b>{title}</b><br><br><b>What should you do?</b>"
                back = f"<b>Practical Application:</b><br>{sections['tryThis']}"
                writer.writerow(['Practical Application', front, back, tags, lesson_id])
                card_count += 1
            
            # Card Type 3: Industry Wisdom Cards
            if 'googleSays' in sections:
                front = f"<b>{title}</b><br><br><b>What does Google say?</b>"
                back = f"<b>Google's Wisdom:</b><br>{sections['googleSays']}"
                writer.writerow(['Industry Wisdom', front, back, tags, lesson_id])
                card_count += 1
            
            # Card Type 4: Real World Example Cards
            if 'realExample' in sections:
                front = f"<b>{title}</b><br><br><b>Real world example?</b>"
                back = f"<b>Real Example:</b><br>{sections['realExample']}"
                writer.writerow(['Real World Example', front, back, tags, lesson_id])
                card_count += 1
            
            # Card Type 5: Pro Tips Cards
            if 'bonusInsight' in sections:
                bonus = sections['bonusInsight']
                front = f"<b>{title}</b><br><br><b>Pro tip or trap to avoid?</b>"
                back = f"<b>{bonus.get('type', 'Additional Insight')}:</b><br>{bonus.get('content', '')}"
                writer.writerow(['Pro Tips', front, back, tags, lesson_id])
                card_count += 1
        
    print(f"Generated {card_count} Anki flashcards and wrote them to {output_file}")
    print("\nCard Types Generated:")
    print("- Core Concept Cards (Lesson title + TLDR -> Real Insight)")
    print("- Practical Application Cards (Lesson title + 'What should you do?' -> Try This)")
    print("- Industry Wisdom Cards (Lesson title + 'What does Google say?' -> Google Says)")
    print("- Real World Example Cards (Lesson title + 'Real world example?' -> Real Example)")
    print("- Pro Tips Cards (Lesson title + 'Pro tip or trap to avoid?' -> Bonus Insight)")
    
    # Print theme distribution
    theme_counts = {}
    for lesson in data['lessons']:
        theme_id = lesson['themeId']
        theme_title = theme_map[theme_id]
        if theme_title not in theme_counts:
            theme_counts[theme_title] = 0
        theme_counts[theme_title] += 1
    
    print("\nLessons per Theme:")
    for theme_title, count in sorted(theme_counts.items()):
        print(f"- {theme_title}: {count} lessons")

if __name__ == '__main__':
    input_file = 'lessons_structured.json'
    output_file = 'sre_lessons_anki_cards.csv'
    
    generate_anki_cards(input_file, output_file)
    
    print("\nInstructions for importing into Anki:")
    print("1. Open Anki")
    print("2. Go to Import File")
    print("3. Select the generated CSV file")
    print("4. Map the fields:")
    print("   - Card_Type -> Card Type (optional)")
    print("   - Front -> Front")
    print("   - Back -> Back")
    print("   - Tags -> Tags")
    print("5. Set the delimiter to 'Comma'")
    print("6. Choose or create a deck for import")
    print("7. Import the file")
    print("\nAfter importing:")
    print("- Use tags to filter cards by theme (e.g., tag:sre_SLOs_Error_Budgets)")
    print("- Create filtered decks using tag searches")
    print("- Study all cards or focus on specific themes as needed")