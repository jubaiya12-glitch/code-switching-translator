from langdetect import detect_langs, LangDetectException
import re

class LanguageDetector:
    def __init__(self):
        """Initialize the language detector with 20+ language patterns"""
        # Indian Languages (Romanized)
        self.hindi_patterns = ['hai', 'hain', 'hoon', 'tha', 'thi', 'ke', 'ka', 'ki', 'main', 'mujhe', 'kya', 'kaise', 'bohot', 'bahut', 'acha', 'thik', 'yaar', 'nahin', 'hai', 'karo', 'karna']
        self.bengali_patterns = ['ami', 'tumi', 'tomar', 'amar', 'khub', 'bhalo', 'kemon', 'achi', 'korchi', 'khushi', 'kharap', 'ekta', 'keno', 'ebar', 'abar']
        self.tamil_patterns = ['naan', 'nee', 'unakku', 'enakku', 'enna', 'romba', 'nalla', 'irukku', 'panren', 'vara', 'poga', 'veetla', 'inga']
        self.telugu_patterns = ['nenu', 'neenu', 'chala', 'bagundi', 'ela', 'unnaru', 'chesanu', 'emi', 'ekkada', 'eppudu', 'enduku']
        self.marathi_patterns = ['mi', 'tu', 'maze', 'tujhe', 'kay', 'kase', 'bara', 'ahe', 'karto', 'karun', 'kuthe', 'kiti']
        self.punjabi_patterns = ['main', 'tu', 'tenu', 'mera', 'tera', 'kiven', 'hai', 'ohda', 'bahut', 'sahi', 'theek', 'karan']
        self.gujarati_patterns = ['hu', 'tame', 'mane', 'tamane', 'kai', 'kevi', 'bahu', 'che', 'karvu', 'kyare', 'kya']
        self.kannada_patterns = ['naanu', 'neenu', 'tumba', 'chennagi', 'hegide', 'idvi', 'madidini', 'yaake', 'ellide', 'yaavaga']
        self.malayalam_patterns = ['njan', 'nee', 'enikku', 'ninakku', 'enthu', 'engane', 'nannaayi', 'unde', 'cheyyunnu', 'evide']
        self.urdu_patterns = ['main', 'aap', 'mera', 'tumhara', 'kya', 'kaise', 'bohot', 'achha', 'hai', 'tha', 'shukriya', 'meherbani']
        
        # European Languages (Romanized/Common words)
        self.spanish_patterns = ['que', 'pero', 'como', 'muy', 'donde', 'cuando', 'porque', 'si', 'no', 'por', 'para', 'con', 'esta', 'bien', 'gracias', 'hola']
        self.french_patterns = ['que', 'mais', 'comme', 'tres', 'ou', 'quand', 'pourquoi', 'oui', 'non', 'pour', 'avec', 'est', 'bien', 'merci', 'bonjour']
        self.german_patterns = ['das', 'ist', 'und', 'aber', 'wie', 'sehr', 'wo', 'wann', 'warum', 'ja', 'nein', 'mit', 'fur', 'gut', 'danke', 'hallo']
        self.portuguese_patterns = ['que', 'mas', 'como', 'muito', 'onde', 'quando', 'porque', 'sim', 'nao', 'para', 'com', 'esta', 'bem', 'obrigado', 'ola']
        self.italian_patterns = ['che', 'ma', 'come', 'molto', 'dove', 'quando', 'perche', 'si', 'no', 'per', 'con', 'e', 'bene', 'grazie', 'ciao']
        
        # Asian Languages (Romanized)
        self.japanese_patterns = ['desu', 'kara', 'demo', 'totemo', 'doko', 'itsu', 'naze', 'hai', 'iie', 'arigatou', 'konnichiwa']
        self.korean_patterns = ['geot', 'geunde', 'eotteoke', 'eodi', 'eonje', 'wae', 'ne', 'anio', 'gamsahamnida', 'annyeong']
        self.chinese_patterns = ['de', 'shi', 'zai', 'you', 'hen', 'name', 'zeme', 'weishenme', 'duoshao', 'xie', 'ni', 'hao']
        self.thai_patterns = ['chai', 'mai', 'di', 'mak', 'thi', 'nai', 'arai', 'yang', 'rai', 'khrap', 'ka', 'sawatdee']
        self.indonesian_patterns = ['yang', 'ini', 'itu', 'saya', 'kamu', 'apa', 'di', 'untuk', 'dengan', 'sangat', 'baik', 'terima', 'kasih']
        self.vietnamese_patterns = ['la', 'cua', 'va', 'nay', 'do', 'rat', 'tot', 'cam', 'on', 'xin', 'chao']
    
    def detect_romanized_language(self, text):
        """
        Detect if Romanized text is in one of 20+ languages
        Returns language code or None
        """
        text_lower = text.lower()
        words = text_lower.split()
        
        # Count matches for each language
        scores = {
            # Indian languages
            'hi': sum(1 for word in words if word in self.hindi_patterns),
            'bn': sum(1 for word in words if word in self.bengali_patterns),
            'ta': sum(1 for word in words if word in self.tamil_patterns),
            'te': sum(1 for word in words if word in self.telugu_patterns),
            'mr': sum(1 for word in words if word in self.marathi_patterns),
            'pa': sum(1 for word in words if word in self.punjabi_patterns),
            'gu': sum(1 for word in words if word in self.gujarati_patterns),
            'kn': sum(1 for word in words if word in self.kannada_patterns),
            'ml': sum(1 for word in words if word in self.malayalam_patterns),
            'ur': sum(1 for word in words if word in self.urdu_patterns),
            # European languages
            'es': sum(1 for word in words if word in self.spanish_patterns),
            'fr': sum(1 for word in words if word in self.french_patterns),
            'de': sum(1 for word in words if word in self.german_patterns),
            'pt': sum(1 for word in words if word in self.portuguese_patterns),
            'it': sum(1 for word in words if word in self.italian_patterns),
            # Asian languages
            'ja': sum(1 for word in words if word in self.japanese_patterns),
            'ko': sum(1 for word in words if word in self.korean_patterns),
            'zh': sum(1 for word in words if word in self.chinese_patterns),
            'th': sum(1 for word in words if word in self.thai_patterns),
            'id': sum(1 for word in words if word in self.indonesian_patterns),
            'vi': sum(1 for word in words if word in self.vietnamese_patterns)
        }
        
        # Find highest score
        max_lang = max(scores, key=scores.get)
        max_score = scores[max_lang]
        
        # If we found matches (at least 1), return that language
        if max_score > 0:
            return max_lang
        
        return None
    
    def detect_language(self, text):
        """
        Detect the primary language of a text
        Returns: language code (e.g., 'en', 'es', 'hi', 'bn')
        """
        # First try Romanized language detection
        romanized_lang = self.detect_romanized_language(text)
        if romanized_lang:
            return romanized_lang
        
        # Otherwise use regular detection
        try:
            result = detect_langs(text)
            return result[0].lang if result else 'en'
        except LangDetectException:
            return 'en'
    
    def split_by_language(self, text):
        """
        Split text into segments by detecting language of each phrase
        Returns: list of (text_segment, language_code) tuples
        """
        # Split by common boundaries (but, and, or, commas, periods)
        segments_raw = re.split(r'\s+(but|and|or|,|\.)\s+', text)
        
        segments = []
        for segment in segments_raw:
            if segment.strip() and segment not in ['but', 'and', 'or', ',', '.']:
                lang = self.detect_language(segment)
                segments.append((segment.strip(), lang))
        
        return segments