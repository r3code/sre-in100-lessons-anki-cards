import json
import re

def parse_js_object(content):
    """
    Parse JavaScript object format manually.
    This is a custom parser for the specific format in lessons.json
    """
    # Remove the outer braces
    content = content.strip()[1:-1].strip()
    
    # Split by lesson entries
    # Find all patterns like "1: { ... }," or "100: { ... }"
    lessons = {}
    
    # Use regex to find all lesson entries
    pattern = r'(\d+):\s*\{([^}]+themeId:[^}]+themeTitle:[^}]+title:[^}]+sections:\s*\{[^}]+\}[^}]*\})\s*\}'
    matches = re.findall(pattern, content, re.DOTALL)
    
    for match in matches:
        lesson_id = int(match[0])
        lesson_content = match[1]
        
        # Extract fields
        theme_id = re.search(r'themeId:\s*(\d+)', lesson_content)
        theme_title = re.search(r'themeTitle:\s*"([^"]*)"', lesson_content)
        title = re.search(r'title:\s*"([^"]*)"', lesson_content)
        
        if theme_id and theme_title and title:
            # Extract sections
            sections = {}
            
            # Extract simple fields
            tldr = re.search(r'tldr:\s*"([^"]*)"', lesson_content)
            real_insight = re.search(r'realInsight:\s*"([^"]*)"', lesson_content)
            try_this = re.search(r'tryThis:\s*"([^"]*)"', lesson_content)
            google_says = re.search(r'googleSays:\s*"([^"]*)"', lesson_content)
            real_example = re.search(r'realExample:\s*"([^"]*)"', lesson_content)
            
            if tldr:
                sections['tldr'] = tldr.group(1).replace('\\"', '"')
            if real_insight:
                sections['realInsight'] = real_insight.group(1).replace('\\"', '"')
            if try_this:
                sections['tryThis'] = try_this.group(1).replace('\\"', '"')
            if google_says:
                sections['googleSays'] = google_says.group(1).replace('\\"', '"')
            if real_example:
                sections['realExample'] = real_example.group(1).replace('\\"', '"')
            
            # Extract bonusInsight
            bonus_match = re.search(r'bonusInsight:\s*\{\s*type:\s*"([^"]*)"\s*,\s*content:\s*"([^"]*)"\s*\}', lesson_content)
            if bonus_match:
                sections['bonusInsight'] = {
                    'type': bonus_match.group(1),
                    'content': bonus_match.group(2).replace('\\"', '"')
                }
            
            lessons[lesson_id] = {
                'themeId': int(theme_id.group(1)),
                'themeTitle': theme_title.group(1),
                'title': title.group(1),
                'sections': sections
            }
    
    return lessons

def transform_lessons_data(input_file, output_file):
    """
    Transform lessons.json from the old structure to the new optimized structure.
    """
    
    # Read the input file
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Parse the JavaScript object
    data = parse_js_object(content)
    
    print(f"Parsed {len(data)} lessons")
    
    # Extract unique themes
    themes = []
    theme_ids = set()
    
    # Collect all unique themes
    for lesson_id, lesson in data.items():
        theme_id = lesson['themeId']
        theme_title = lesson['themeTitle']
        
        if theme_id not in theme_ids:
            themes.append({
                'id': theme_id,
                'title': theme_title
            })
            theme_ids.add(theme_id)
    
    # Sort themes by ID for consistency
    themes.sort(key=lambda x: x['id'])
    
    print(f"Extracted {len(themes)} unique themes")
    
    # Transform lessons by removing redundant themeTitle
    lessons = []
    for lesson_id, lesson in data.items():
        # Create a new lesson object without the redundant themeTitle
        new_lesson = {
            'id': lesson_id,
            'themeId': lesson['themeId'],
            'title': lesson['title'],
            'sections': lesson['sections']
        }
        lessons.append(new_lesson)
    
    # Sort lessons by ID for consistency
    lessons.sort(key=lambda x: x['id'])
    
    # Create the new structure
    new_data = {
        'themes': themes,
        'lessons': lessons
    }
    
    # Write the transformed data to the output file
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(new_data, f, indent=2, ensure_ascii=False)

if __name__ == '__main__':
    input_file = 'lessons.json'
    output_file = 'lessons_optimized_better.json'
    
    transform_lessons_data(input_file, output_file)
    print(f"Transformed data written to {output_file}")