import json
import csv

def generate_comprehensive_anki_cards(input_file, output_file='sre_lessons_comprehensive_cards.csv'):
    """
    Generate comprehensive Anki flashcards from the structured lessons JSON.
    
    Creates one detailed card per lesson containing all relevant information,
    maintaining connections between different aspects of the same concept.
    """
    
    # Read the input file
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Create a mapping of theme IDs to titles for context
    theme_map = {theme['id']: theme['title'] for theme in data['themes']}
    
    # Prepare CSV file for Anki import
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        
        # Write header with all relevant fields
        writer.writerow([
            'Lesson_Title', 
            'Theme', 
            'TLDR', 
            'Real_Insight', 
            'Try_This', 
            'Google_Says', 
            'Real_Example', 
            'Bonus_Insight_Type', 
            'Bonus_Insight_Content',
            'Tags',
            'Lesson_ID'
        ])
        
        # Process each lesson
        for lesson in data['lessons']:
            lesson_id = lesson['id']
            theme_id = lesson['themeId']
            theme_title = theme_map[theme_id]
            title = lesson['title']
            sections = lesson['sections']
            
            # Clean theme title for tagging
            clean_theme = "".join(c for c in theme_title if c.isalnum() or c in (' ', '-', '_')).rstrip()
            clean_theme = clean_theme.replace(' ', '_')
            
            # Extract all sections
            tldr = sections.get('tldr', '')
            real_insight = sections.get('realInsight', '')
            try_this = sections.get('tryThis', '')
            google_says = sections.get('googleSays', '')
            real_example = sections.get('realExample', '')
            
            # Handle bonus insight which is a nested object
            bonus_insight_type = ''
            bonus_insight_content = ''
            if 'bonusInsight' in sections:
                bonus_insight = sections['bonusInsight']
                bonus_insight_type = bonus_insight.get('type', '')
                bonus_insight_content = bonus_insight.get('content', '')
            
            # Tags for filtering
            tags = f"sre_{clean_theme} lesson_{lesson_id}"
            
            # Write the comprehensive card
            writer.writerow([
                title,
                theme_title,
                tldr,
                real_insight,
                try_this,
                google_says,
                real_example,
                bonus_insight_type,
                bonus_insight_content,
                tags,
                lesson_id
            ])
        
    print(f"Generated {len(data['lessons'])} comprehensive Anki flashcards and wrote them to {output_file}")
    print("\nCard Structure:")
    print("- One detailed card per lesson containing all relevant information")
    print("- All sections of a lesson are kept together for better context")
    print("- Tags allow filtering by theme")
    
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

def generate_html_formatted_cards(input_file, output_file='sre_lessons_html_cards.csv'):
    """
    Generate HTML-formatted Anki flashcards for better presentation.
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
        writer.writerow(['Front', 'Back', 'Tags', 'Lesson_ID'])
        
        # Process each lesson
        for lesson in data['lessons']:
            lesson_id = lesson['id']
            theme_id = lesson['themeId']
            theme_title = theme_map[theme_id]
            title = lesson['title']
            sections = lesson['sections']
            
            # Clean theme title for tagging
            clean_theme = "".join(c for c in theme_title if c.isalnum() or c in (' ', '-', '_')).rstrip()
            clean_theme = clean_theme.replace(' ', '_')
            
            # Create front side (just the title)
            front = f"<h2>{title}</h2>"
            
            # Create back side with all sections in a well-structured format
            back = f"<h3>{title}</h3>"
            
            if 'tldr' in sections:
                back += f"<h4>TL;DR</h4><p>{sections['tldr']}</p>"
                
            if 'realInsight' in sections:
                back += f"<h4>Key Concept</h4><p>{sections['realInsight']}</p>"
                
            if 'tryThis' in sections:
                back += f"<h4>Practical Application</h4><p>{sections['tryThis']}</p>"
                
            if 'googleSays' in sections:
                back += f"<h4>Google's Wisdom</h4><p>{sections['googleSays']}</p>"
                
            if 'realExample' in sections:
                back += f"<h4>Real Example</h4><p>{sections['realExample']}</p>"
                
            if 'bonusInsight' in sections:
                bonus = sections['bonusInsight']
                back += f"<h4>{bonus.get('type', 'Additional Insight')}</h4><p>{bonus.get('content', '')}</p>"
            
            # Tags for filtering
            tags = f"sre_{clean_theme} lesson_{lesson_id}"
            
            # Write the HTML-formatted card
            writer.writerow([front, back, tags, lesson_id])
        
    print(f"Generated {len(data['lessons'])} HTML-formatted Anki flashcards and wrote them to {output_file}")
    print("\nCard Structure:")
    print("- Front: Lesson title in large text")
    print("- Back: Complete lesson content with clear section headers")
    print("- HTML formatting for better readability")
    print("- Tags allow filtering by theme")

if __name__ == '__main__':
    input_file = 'lessons_structured.json'
    
    print("Generating comprehensive Anki cards...")
    generate_comprehensive_anki_cards(input_file)
    
    print("\nGenerating HTML-formatted Anki cards...")
    generate_html_formatted_cards(input_file)
    
    print("\nInstructions for importing into Anki:")
    print("=====================================")
    print("\nFor comprehensive cards (sre_lessons_comprehensive_cards.csv):")
    print("1. Open Anki")
    print("2. Go to Import File")
    print("3. Select the generated CSV file")
    print("4. Map fields as needed (all fields are preserved)")
    print("5. Set the delimiter to 'Comma'")
    print("6. Import into a deck")
    print("\nFor HTML-formatted cards (sre_lessons_html_cards.csv):")
    print("1. Open Anki")
    print("2. Go to Import File")
    print("3. Select the generated CSV file")
    print("4. Map fields:")
    print("   - Front -> Front")
    print("   - Back -> Back")
    print("   - Tags -> Tags")
    print("5. Set the delimiter to 'Comma'")
    print("6. Import into a deck")
    print("\nAfter importing:")
    print("- Use tags to filter cards by theme (e.g., tag:sre_SLOs_Error_Budgets)")
    print("- All information from each lesson is kept together for better context")
    print("- Cards are more comprehensive but still focused on key learning points")