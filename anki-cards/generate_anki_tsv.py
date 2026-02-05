import json

def generate_anki_tsv(input_file, output_file='sre_lessons_anki.tsv'):
    """
    Generate a tab-separated file for Anki import with all lesson fields.
    This file can be used with a custom note type in Anki.
    """
    
    # Read the input file
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Create a mapping of theme IDs to titles
    theme_map = {theme['id']: theme['title'] for theme in data['themes']}
    
    # Prepare TSV file for Anki import
    with open(output_file, 'w', encoding='utf-8') as f:
        # Write header
        f.write('Lesson\tTheme\tTLDR\tRealInsight\tTryThis\tGoogleSays\tRealExample\tBonusInsightType\tBonusInsightContent\tTags\n')
        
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
            tags = f"sre::{clean_theme} lesson::{lesson_id}"
            
            # Escape tabs and newlines in fields
            def escape_field(text):
                return text.replace('\t', ' ').replace('\n', ' ').replace('\r', ' ')
            
            # Write the row
            f.write(f"{escape_field(title)}\t"
                   f"{escape_field(theme_title)}\t"
                   f"{escape_field(tldr)}\t"
                   f"{escape_field(real_insight)}\t"
                   f"{escape_field(try_this)}\t"
                   f"{escape_field(google_says)}\t"
                   f"{escape_field(real_example)}\t"
                   f"{escape_field(bonus_insight_type)}\t"
                   f"{escape_field(bonus_insight_content)}\t"
                   f"{tags}\n")
    
    print(f"Generated {len(data['lessons'])} Anki notes and wrote them to {output_file}")
    print("\nInstructions for importing into Anki:")
    print("=====================================")
    print("1. In Anki, go to Tools > Manage Note Types")
    print("2. Click 'Add' to create a new note type")
    print("3. Name it 'SRE Lesson' and click OK")
    print("4. Click 'Fields' and add these fields in order:")
    print("   - Lesson")
    print("   - Theme") 
    print("   - TLDR")
    print("   - RealInsight")
    print("   - TryThis")
    print("   - GoogleSays")
    print("   - RealExample")
    print("   - BonusInsightType")
    print("   - BonusInsightContent")
    print("   - Tags")
    print("5. Click 'Cards' to edit the template")
    print("6. Replace the front template with:")
    print("")
    print("<div class='header'>{{Lesson}}</div>")
    print("<div class='subtitle'>{{Theme}}</div>")
    print("")
    print("7. Replace the back template with:")
    print("")
    print("<div class='header'>{{Lesson}}</div>")
    print("<div class='subtitle'>{{Theme}}</div>")
    print("<hr>")
    print("<div class='section'>")
    print("  <div class='section-title'>TL;DR</div>")
    print("  <div class='section-content'>{{TLDR}}</div>")
    print("</div>")
    print("")
    print("{{#RealInsight}}")
    print("<div class='section'>")
    print("  <div class='section-title'>Key Concept</div>")
    print("  <div class='section-content'>{{RealInsight}}</div>")
    print("</div>")
    print("{{/RealInsight}}")
    print("")
    print("{{#TryThis}}")
    print("<div class='section'>")
    print("  <div class='section-title'>Practical Application</div>")
    print("  <div class='section-content'>{{TryThis}}</div>")
    print("</div>")
    print("{{/TryThis}}")
    print("")
    print("{{#GoogleSays}}")
    print("<div class='section'>")
    print("  <div class='section-title'>Google's Wisdom</div>")
    print("  <div class='section-content'>{{GoogleSays}}</div>")
    print("</div>")
    print("{{/GoogleSays}}")
    print("")
    print("{{#RealExample}}")
    print("<div class='section'>")
    print("  <div class='section-title'>Real Example</div>")
    print("  <div class='section-content'>{{RealExample}}</div>")
    print("</div>")
    print("{{/RealExample}}")
    print("")
    print("{{#BonusInsightContent}}")
    print("<div class='section'>")
    print("  <div class='section-title'>{{BonusInsightType}}</div>")
    print("  <div class='section-content'>{{BonusInsightContent}}</div>")
    print("</div>")
    print("{{/BonusInsightContent}}")
    print("")
    print("8. Add this CSS to style the cards:")
    print("")
    print(".card {")
    print("  font-family: Arial, sans-serif;")
    print("  font-size: 16px;")
    print("  text-align: left;")
    print("  color: black;")
    print("  background-color: white;")
    print("}")
    print("")
    print(".header {")
    print("  font-size: 24px;")
    print("  font-weight: bold;")
    print("  color: #2c3e50;")
    print("  margin-bottom: 10px;")
    print("}")
    print("")
    print(".subtitle {")
    print("  font-size: 16px;")
    print("  color: #7f8c8d;")
    print("  font-style: italic;")
    print("}")
    print("")
    print(".section {")
    print("  margin: 15px 0;")
    print("  padding: 10px;")
    print("  border-left: 3px solid #3498db;")
    print("  background-color: #f8f9fa;")
    print("}")
    print("")
    print(".section-title {")
    print("  font-weight: bold;")
    print("  color: #2980b9;")
    print("  margin-bottom: 5px;")
    print("}")
    print("")
    print(".section-content {")
    print("  line-height: 1.4;")
    print("}")
    print("")
    print("hr {")
    print("  border: none;")
    print("  height: 1px;")
    print("  background-color: #bdc3c7;")
    print("  margin: 15px 0;")
    print("}")
    print("")
    print("9. Close the note type editor")
    print("10. Go to File > Import and select the generated TSV file")
    print("11. Select the 'SRE Lesson' note type")
    print("12. Set the delimiter to 'Tab'")
    print("13. Import the file")

if __name__ == '__main__':
    input_file = 'lessons_structured.json'
    output_file = 'sre_lessons_anki.tsv'
    
    generate_anki_tsv(input_file, output_file)