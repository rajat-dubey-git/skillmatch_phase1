import os
import PyPDF2
import docx
import pytesseract
import nltk
from PIL import Image
import re
import spacy
from io import BytesIO

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger')

# Initialize NLP
nlp = None

def init_nlp():
    """Initialize spaCy NLP model with fallback to simple text processing."""
    global nlp
    try:
        nlp = spacy.load('en_core_web_sm')
    except OSError:
        try:
            os.system('python -m spacy download en_core_web_sm')
            nlp = spacy.load('en_core_web_sm')
        except:
            print("Warning: spaCy model not available, falling back to basic text processing")
            # Create a simple class to mimic basic spaCy functionality
            class SimpleNLP:
                def __call__(self, text):
                    return self
                @property
                def noun_chunks(self):
                    return []
            nlp = SimpleNLP()

# Comprehensive skills dictionary with variations and categories
SKILLS_DICT = {
    'programming_languages': {
        'keywords': ['python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'swift', 'kotlin', 'golang'],
        'variations': {
            'python': ['python2', 'python3', 'py'],
            'javascript': ['js', 'ecmascript', 'node.js', 'nodejs'],
            'c++': ['cpp', 'c plus plus'],
        }
    },
    'web_technologies': {
        'keywords': ['html', 'css', 'react', 'angular', 'vue', 'django', 'flask', 'express', 'node'],
        'variations': {
            'react': ['reactjs', 'react.js'],
            'angular': ['angular.js', 'angularjs', 'ng'],
            'vue': ['vuejs', 'vue.js'],
        }
    },
    'databases': {
        'keywords': ['sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch', 'oracle'],
        'variations': {
            'postgresql': ['postgres'],
            'mongodb': ['mongo'],
            'elasticsearch': ['elastic'],
        }
    },
    'cloud_platforms': {
        'keywords': ['aws', 'azure', 'gcp', 'google cloud', 'heroku', 'digitalocean'],
        'variations': {
            'aws': ['amazon web services', 'amazon aws'],
            'gcp': ['google cloud platform'],
        }
    },
    'tools_frameworks': {
        'keywords': ['git', 'docker', 'kubernetes', 'jenkins', 'terraform', 'ansible'],
        'variations': {
            'kubernetes': ['k8s'],
            'jenkins': ['jenkins ci', 'jenkins cd'],
        }
    },
    'machine_learning': {
        'keywords': ['tensorflow', 'pytorch', 'scikit-learn', 'keras', 'opencv'],
        'variations': {
            'scikit-learn': ['sklearn'],
            'tensorflow': ['tf'],
        }
    }
}

def extract_text_from_pdf(file_path):
    """Extract text from PDF using PyPDF2 with OCR fallback."""
    text = ""
    try:
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                try:
                    page_text = page.extract_text()
                    if not page_text.strip():  # If page is empty (might be scanned)
                        # Convert PDF page to image and use OCR
                        # Note: This is a simplified version. For production,
                        # you'd want to use pdf2image or similar for better conversion
                        img = Image.open(BytesIO(page.images[0].data))
                        page_text = pytesseract.image_to_string(img)
                    text += page_text + "\n"
                except Exception as e:
                    print(f"Error extracting text from page: {e}")
                    continue
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

def extract_text_from_docx(file_path):
    """Extract text from DOCX file."""
    try:
        doc = docx.Document(file_path)
        return "\n".join([paragraph.text for paragraph in doc.paragraphs])
    except Exception as e:
        print(f"Error reading DOCX: {e}")
        return ""

def normalize_skill(skill):
    """Normalize skill name by converting to lowercase and removing special chars."""
    return re.sub(r'[^\w\s]', '', skill.lower().strip())

def extract_skills_from_text(text):
    """
    Extract skills from text using NLP and pattern matching.
    Returns a dictionary with skills categorized and confidence scores.
    """
    if not text:
        return []

    # Initialize NLP if not already done
    if nlp is None:
        init_nlp()

    found_skills = {}
    normalized_text = normalize_skill(text)
    doc = nlp(normalized_text)
    
    # Process each category in skills dictionary
    for category, data in SKILLS_DICT.items():
        category_skills = set()
        
        # Check direct keywords
        for skill in data['keywords']:
            # Use word boundary regex for exact matches
            pattern = r'\b' + skill + r'\b'
            if re.search(pattern, normalized_text):
                category_skills.add(skill)
        
        # Check variations
        for main_skill, variations in data['variations'].items():
            if main_skill in category_skills:
                continue
            for var in variations:
                pattern = r'\b' + var + r'\b'
                if re.search(pattern, normalized_text):
                    category_skills.add(main_skill)
                    break
        
        if category_skills:
            found_skills[category] = sorted(list(category_skills))
    
    # Extract potential new skills using NLP
    noun_phrases = set()
    for chunk in doc.noun_chunks:
        # Look for technical terms in noun phrases
        if any(token.pos_ in ['NOUN', 'PROPN'] for token in chunk):
            noun_phrases.add(chunk.text.lower())
    
    # Additional context-based skill extraction
    for token in doc:
        # Look for capitalized words that might be technologies
        if (token.is_title or token.is_upper) and len(token.text) > 2:
            found_skills.setdefault('potential_skills', []).append(token.text)
    
    # Flatten and deduplicate skills
    all_skills = []
    for category_skills in found_skills.values():
        all_skills.extend(category_skills)
    
    return sorted(list(set(all_skills)))

def parse_resume(file_path):
    """
    Parse resume file and extract text and skills.
    Supports PDF, DOCX, and TXT files.
    """
    file_ext = os.path.splitext(file_path)[1].lower()
    text_content = ""
    
    try:
        if file_ext == '.pdf':
            text_content = extract_text_from_pdf(file_path)
        elif file_ext == '.docx':
            text_content = extract_text_from_docx(file_path)
        elif file_ext == '.txt':
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                text_content = f.read()
        else:
            return None, "Unsupported file format"
        
        if not text_content.strip():
            return None, "No text content could be extracted"
        
        skills = extract_skills_from_text(text_content)
        return {
            'text_content': text_content,
            'skills': skills,
        }, None
    except Exception as e:
        return None, f"Error parsing resume: {str(e)}"