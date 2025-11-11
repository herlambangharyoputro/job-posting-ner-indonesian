# ============================================================================
# FILE 4: models/conll_annotations/update.py
# ============================================================================
"""
models/conll_annotations/update.py
Class untuk operasi UPDATE pada tabel conll_annotations
"""

from config import DatabaseConfig

class ConllAnnotationsUpdater:
    """Class untuk update data pada tabel conll_annotations"""
    
    def __init__(self, db_config=None):
        self.db_config = db_config if db_config else DatabaseConfig()
    
    def update_ner_tag(self, token, old_ner_tag, new_ner_tag, source_field='Pendidikan'):
        """
        Update ner_tag berdasarkan token dan ner_tag lama
        
        Args:
            token: Token yang akan dicari (support wildcard %)
            old_ner_tag: NER tag lama yang akan difilter (support wildcard %)
            new_ner_tag: NER tag baru yang akan di-set
            source_field: Field sumber data (default: Pendidikan)
        
        Returns:
            int: Jumlah record yang ter-update
        """
        query = """
            UPDATE `conll_annotations` 
            SET `ner_tag` = %s 
            WHERE `token` LIKE %s 
            AND `ner_tag` LIKE %s 
            AND `source_field` LIKE %s
        """
 
        print(query)
        
        with self.db_config.get_cursor(dictionary=False) as cursor:
            cursor.execute(query, (new_ner_tag, token, old_ner_tag, source_field))
            rows_affected = cursor.rowcount
        
        return rows_affected
    
    
class ConllAnnotationsMultiTokenUpdater:
    """Class untuk update NER tag dengan dukungan multi-token"""
    
    def __init__(self, db_config):
        self.db_config = db_config
    
    def parse_input(self, token_input, ner_input):
        """
        Parse input token dan NER tag yang dipisahkan spasi
        
        Args:
            token_input: String token dipisahkan spasi (contoh: "Manufaktur Umum")
            ner_input: String NER tag dipisahkan spasi (contoh: "B-IND I-IND")
        
        Returns:
            List of dict dengan keys: token, ner_tag, position
        """
        tokens = token_input.strip().split()
        ner_tags = ner_input.strip().split()
        
        if len(tokens) != len(ner_tags):
            raise ValueError(
                f"Jumlah token ({len(tokens)}) tidak sama dengan jumlah NER tag ({len(ner_tags)})"
            )
        
        # Create mapping dengan position (1-indexed)
        result = []
        for idx, (token, ner) in enumerate(zip(tokens, ner_tags), start=1):
            result.append({
                'token': token,
                'ner_tag': ner,
                'position': idx
            })
        
        return result
    
    def preview_multi_token(self, parsed_data, source_field='pendidikan'):
        """
        Preview data untuk setiap token sebelum update
        
        Args:
            parsed_data: List of dict dengan keys: token, ner_tag, position
            source_field: Field sumber data
        
        Returns:
            Dict dengan key = token, value = list data
        """
        preview_results = {}
        
        for item in parsed_data:
            token = item['token']
            position = item['position']
            
            # Query untuk preview dengan position
            with self.db_config.get_cursor() as cursor:
                query = """
                SELECT id, job_id, source_field, token_position, token, ner_tag
                FROM conll_annotations
                WHERE token LIKE %s 
                AND token_position = %s
                AND source_field LIKE %s
                LIMIT 10
                """
                cursor.execute(query, (token, position, source_field))
                results = cursor.fetchall()
                preview_results[token] = results
        
        return preview_results
    
    def count_multi_token(self, parsed_data, source_field='pendidikan'):
        """
        Hitung total record untuk setiap token
        
        Args:
            parsed_data: List of dict dengan keys: token, ner_tag, position
            source_field: Field sumber data
        
        Returns:
            Dict dengan key = token, value = count
        """
        count_results = {}
        
        for item in parsed_data:
            token = item['token']
            position = item['position']
            
            with self.db_config.get_cursor() as cursor:
                query = """
                SELECT COUNT(*) as total
                FROM conll_annotations
                WHERE token LIKE %s 
                AND token_position = %s
                AND source_field LIKE %s
                """
                cursor.execute(query, (token, position, source_field))
                result = cursor.fetchone()
                count_results[token] = result['total'] if result else 0
        
        return count_results
    
    def update_multi_token(self, parsed_data, source_field='pendidikan'):
        """
        Update NER tag untuk multi-token
        
        Args:
            parsed_data: List of dict dengan keys: token, ner_tag, position
            source_field: Field sumber data
        
        Returns:
            Dict dengan key = token, value = rows_affected
        """
        update_results = {}
        
        with self.db_config.get_cursor() as cursor:
            for item in parsed_data:
                token = item['token']
                ner_tag = item['ner_tag']
                position = item['position']
                
                query = """
                UPDATE conll_annotations 
                SET ner_tag = %s 
                WHERE token LIKE %s 
                AND token_position = %s 
                AND source_field LIKE %s
                """
                
                cursor.execute(query, (ner_tag, token, position, source_field))
                update_results[token] = cursor.rowcount
        
        return update_results