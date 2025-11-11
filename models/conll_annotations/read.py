"""
models/conll_annotations/read.py
Model untuk operasi READ pada tabel conll_annotations
"""
import pandas as pd
from config import DatabaseConfig


class ConllAnnotationsReader:
    """Class untuk operasi READ pada tabel conll_annotations"""
    
    def __init__(self, db_config=None):
        self.db_config = db_config or DatabaseConfig()
    
    def get_all_annotations(self, limit=None):
        """
        Mengambil semua data anotasi
        
        Args:
            limit: Jumlah data yang diambil (None = semua)
        
        Returns:
            DataFrame pandas
        """
        query = "SELECT * FROM conll_annotations ORDER BY job_id, token_position"
        
        if limit:
            query += f" LIMIT {limit}"
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()
        
        return pd.DataFrame(results)
    
    def get_by_job_id(self, job_id):
        """
        Mengambil anotasi berdasarkan job_id
        
        Args:
            job_id: ID pekerjaan
        
        Returns:
            DataFrame pandas
        """
        query = """
            SELECT * FROM conll_annotations 
            WHERE job_id = %s 
            ORDER BY token_position
        """
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query, (job_id,))
            results = cursor.fetchall()
        
        return pd.DataFrame(results)
    
    def get_by_source_field(self, source_field, limit=None):
        """
        Mengambil anotasi berdasarkan source_field
        
        Args:
            source_field: Nama field sumber
            limit: Jumlah data yang diambil (None = semua)
        
        Returns:
            DataFrame pandas
        """
        query = """
            SELECT * FROM conll_annotations 
            WHERE source_field = %s 
            ORDER BY job_id, token_position
        """
        
        if limit:
            query += f" LIMIT {limit}"
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query, (source_field,))
            results = cursor.fetchall()
        
        return pd.DataFrame(results)
    
    def get_by_ner_tag(self, ner_tag, limit=None):
        """
        Mengambil anotasi berdasarkan NER tag
        
        Args:
            ner_tag: Tag NER (contoh: 'O', 'B-PER', 'I-LOC')
            limit: Jumlah data yang diambil (None = semua)
        
        Returns:
            DataFrame pandas
        """
        query = """
            SELECT * FROM conll_annotations 
            WHERE ner_tag = %s 
            ORDER BY job_id, token_position
        """
        
        if limit:
            query += f" LIMIT {limit}"
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query, (ner_tag,))
            results = cursor.fetchall()
        
        return pd.DataFrame(results)
    
    def get_by_source_field_and_ner_tag(self, source_field, ner_tag, limit=None):
        """
        Mengambil anotasi berdasarkan source_field dan NER tag
        
        Args:
            source_field: Nama field sumber
            ner_tag: Tag NER
            limit: Jumlah data yang diambil (None = semua)
        
        Returns:
            DataFrame pandas
        """
        query = """
            SELECT * FROM conll_annotations 
            WHERE source_field = %s AND ner_tag = %s
            ORDER BY job_id, token_position
        """
        
        if limit:
            query += f" LIMIT {limit}"
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query, (source_field, ner_tag))
            results = cursor.fetchall()
        
        return pd.DataFrame(results)
    
    def get_by_source_field_exclude_ner_tag(self, source_field, exclude_tag='O', limit=None):
        """
        Mengambil anotasi berdasarkan source_field dengan exclude NER tag tertentu
        
        Args:
            source_field: Nama field sumber
            exclude_tag: Tag NER yang akan di-exclude (default: 'O')
            limit: Jumlah data yang diambil (None = semua)
        
        Returns:
            DataFrame pandas
        """
        query = """
            SELECT * FROM conll_annotations 
            WHERE source_field = %s AND ner_tag != %s
            ORDER BY job_id, token_position
        """
        
        if limit:
            query += f" LIMIT {limit}"
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query, (source_field, exclude_tag))
            results = cursor.fetchall()
        
        return pd.DataFrame(results)
    
    def get_percentage_by_source_field_exclude_tag(self, source_field, exclude_tag='O'):
        """
        Mengambil persentase NER tags untuk source_field tertentu dengan exclude tag
        
        Args:
            source_field: Nama field sumber (contoh: 'Pendidikan')
            exclude_tag: Tag yang akan di-exclude (default: 'O')
        
        Returns:
            DataFrame dengan kolom: ner_tag, jumlah, persentase
        """
        query = """
            SELECT 
                ner_tag,
                COUNT(*) as jumlah,
                COUNT(*) * 100.0 / (
                    SELECT COUNT(*) 
                    FROM conll_annotations 
                    WHERE ner_tag = %s AND source_field = %s
                ) as persentase
            FROM conll_annotations
            WHERE ner_tag = %s 
            AND source_field = %s
            GROUP BY ner_tag
            ORDER BY jumlah DESC
        """
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query, (exclude_tag, source_field, exclude_tag, source_field))
            results = cursor.fetchall()
        
        return pd.DataFrame(results)
    
    def get_comparison_o_vs_non_o(self, source_field):
        """
        Mendapatkan perbandingan tag 'O' vs Non-O untuk source_field tertentu
        
        Args:
            source_field: Nama field sumber
        
        Returns:
            DataFrame dengan kategori O dan Non-O beserta persentasenya
        """
        query = """
            SELECT 
                CASE 
                    WHEN ner_tag = 'O' THEN 'O (Outside)'
                    ELSE 'Non-O (Entity)'
                END as kategori,
                COUNT(*) as jumlah,
                COUNT(*) * 100.0 / (
                    SELECT COUNT(*) 
                    FROM conll_annotations 
                    WHERE source_field = %s
                ) as persentase
            FROM conll_annotations
            WHERE source_field = %s
            GROUP BY kategori
            ORDER BY jumlah DESC
        """
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query, (source_field, source_field))
            results = cursor.fetchall()
        
        return pd.DataFrame(results)
    
    def get_top_tokens_by_ner_tag(self, ner_tag, source_field=None, limit=10):
        """
        Mendapatkan top tokens yang paling sering muncul untuk NER tag tertentu
        
        Args:
            ner_tag: Tag NER
            source_field: Filter berdasarkan source_field (optional)
            limit: Jumlah top tokens (default: 10)
        
        Returns:
            DataFrame dengan kolom: token, token_position, freq
        """
        if source_field:
            query = """
                SELECT 
                    token, 
                    token_position,
                    COUNT(*) as freq
                FROM conll_annotations
                WHERE ner_tag = %s AND source_field = %s
                GROUP BY token, token_position
                ORDER BY freq DESC
                LIMIT %s
            """
            params = (ner_tag, source_field, limit)
        else:
            query = """
                SELECT 
                    token, 
                    token_position,
                    COUNT(*) as freq
                FROM conll_annotations
                WHERE ner_tag = %s
                GROUP BY token, token_position
                ORDER BY freq DESC
                LIMIT %s
            """
            params = (ner_tag, limit)
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query, params)
            results = cursor.fetchall()
        
        return pd.DataFrame(results)
    
    def get_token_detail_by_ner_tag(self, ner_tag, source_field=None):
        """
        Mendapatkan detail semua tokens untuk NER tag tertentu
        
        Args:
            ner_tag: Tag NER
            source_field: Filter berdasarkan source_field (optional)
        
        Returns:
            DataFrame dengan kolom: token, ner_tag, freq
        """
        if source_field:
            query = """
                SELECT token, ner_tag, COUNT(*) as freq
                FROM conll_annotations
                WHERE ner_tag = %s AND source_field = %s
                GROUP BY token, ner_tag
                ORDER BY freq DESC
            """
            params = (ner_tag, source_field)
        else:
            query = """
                SELECT token, ner_tag, COUNT(*) as freq
                FROM conll_annotations
                WHERE ner_tag = %s
                GROUP BY token, ner_tag
                ORDER BY freq DESC
            """
            params = (ner_tag,)
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query, params)
            results = cursor.fetchall()
        
        return pd.DataFrame(results)
    
    def get_statistics(self):
        """
        Mengambil statistik data anotasi
        
        Returns:
            Dictionary berisi statistik
        """
        queries = {
            'total_records': "SELECT COUNT(*) as count FROM conll_annotations",
            'total_jobs': "SELECT COUNT(DISTINCT job_id) as count FROM conll_annotations",
            'total_source_fields': "SELECT COUNT(DISTINCT source_field) as count FROM conll_annotations",
            'ner_tag_distribution': """
                SELECT ner_tag, COUNT(*) as count 
                FROM conll_annotations 
                GROUP BY ner_tag 
                ORDER BY count DESC
            """
        }
        
        stats = {}
        
        with self.db_config.get_cursor() as cursor:
            # Total records
            cursor.execute(queries['total_records'])
            stats['total_records'] = cursor.fetchone()['count']
            
            # Total jobs
            cursor.execute(queries['total_jobs'])
            stats['total_jobs'] = cursor.fetchone()['count']
            
            # Total source fields
            cursor.execute(queries['total_source_fields'])
            stats['total_source_fields'] = cursor.fetchone()['count']
            
            # NER tag distribution
            cursor.execute(queries['ner_tag_distribution'])
            stats['ner_tag_distribution'] = pd.DataFrame(cursor.fetchall())
        
        return stats
    
    def search_token(self, token_pattern, source_field=None, limit=None):
        """
        Mencari token berdasarkan pattern
        
        Args:
            token_pattern: Pattern token (menggunakan LIKE)
            source_field: Filter berdasarkan source_field (optional)
            limit: Jumlah data yang diambil (None = semua)
        
        Returns:
            DataFrame pandas
        """
        if source_field:
            query = """
                SELECT * FROM conll_annotations 
                WHERE token LIKE %s AND source_field = %s
                ORDER BY job_id, token_position
            """
            params = (f'%{token_pattern}%', source_field)
        else:
            query = """
                SELECT * FROM conll_annotations 
                WHERE token LIKE %s 
                ORDER BY job_id, token_position
            """
            params = (f'%{token_pattern}%',)
        
        if limit:
            query += f" LIMIT {limit}"
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query, params)
            results = cursor.fetchall()
        
        return pd.DataFrame(results)
    
    def get_job_annotation_text(self, job_id, source_field=None):
        """
        Merekonstruksi teks dari token untuk job tertentu
        
        Args:
            job_id: ID pekerjaan
            source_field: Field sumber (optional)
        
        Returns:
            Dictionary berisi teks yang direkonstruksi
        """
        if source_field:
            query = """
                SELECT token, ner_tag 
                FROM conll_annotations 
                WHERE job_id = %s AND source_field = %s
                ORDER BY token_position
            """
            params = (job_id, source_field)
        else:
            query = """
                SELECT source_field, token, ner_tag 
                FROM conll_annotations 
                WHERE job_id = %s 
                ORDER BY source_field, token_position
            """
            params = (job_id,)
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query, params)
            results = cursor.fetchall()
        
        df = pd.DataFrame(results)
        
        if source_field:
            return {
                'text': ' '.join(df['token'].tolist()),
                'tokens': df.to_dict('records')
            }
        else:
            reconstructed = {}
            for field in df['source_field'].unique():
                field_df = df[df['source_field'] == field]
                reconstructed[field] = {
                    'text': ' '.join(field_df['token'].tolist()),
                    'tokens': field_df[['token', 'ner_tag']].to_dict('records')
                }
            return reconstructed
    
    def get_unique_source_fields(self):
        """
        Mendapatkan list unique source_field
        
        Returns:
            List of source_field
        """
        query = "SELECT DISTINCT source_field FROM conll_annotations ORDER BY source_field"
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()
        
        return [row['source_field'] for row in results]
    
    def get_unique_ner_tags(self):
        """
        Mendapatkan list unique ner_tag
        
        Returns:
            List of ner_tag
        """
        query = "SELECT DISTINCT ner_tag FROM conll_annotations ORDER BY ner_tag"
        
        with self.db_config.get_cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()
        
        return [row['ner_tag'] for row in results]
    
     
    
    def preview_data(self, token, ner_tag, source_field='Pendidikan', limit=10):
        """
        Preview data yang akan di-update
        
        Args:
            token: Token yang akan dicari (support wildcard %)
            ner_tag: NER tag yang akan difilter (support wildcard %)
            source_field: Field sumber data (default: Pendidikan)
            limit: Jumlah maksimal data yang ditampilkan
        
        Returns:
            list: List of dict berisi data yang cocok
        """
        query = """
            SELECT id, job_id, token, ner_tag, source_field, token_position
            FROM `conll_annotations` 
            WHERE `token` LIKE %s 
            AND `ner_tag` LIKE %s 
            AND `source_field` LIKE %s
            LIMIT %s
        """
        
        with self.db_config.get_cursor(dictionary=True) as cursor:
            cursor.execute(query, (token, ner_tag, source_field, limit))
            results = cursor.fetchall()
        
        return results
    
    def count_matching_records(self, token, ner_tag, source_field='Pendidikan'):
        """
        Hitung jumlah record yang cocok dengan kriteria
        
        Args:
            token: Token yang akan dicari
            ner_tag: NER tag yang akan difilter
            source_field: Field sumber data
        
        Returns:
            int: Jumlah record yang cocok
        """
        query = """
            SELECT COUNT(*) as total
            FROM `conll_annotations` 
            WHERE `token` LIKE %s 
            AND `ner_tag` LIKE %s 
            AND `source_field` LIKE %s
        """
        
        with self.db_config.get_cursor(dictionary=True) as cursor:
            cursor.execute(query, (token, ner_tag, source_field))
            result = cursor.fetchone()
        
        return result['total'] if result else 0
    
    def get_unique_tokens(self, source_field='Pendidikan', limit=100):
        """
        Ambil daftar unique tokens dari source_field tertentu
        
        Args:
            source_field: Field sumber data
            limit: Jumlah maksimal tokens
        
        Returns:
            list: List of unique tokens
        """
        query = """
            SELECT DISTINCT token
            FROM `conll_annotations`
            WHERE `source_field` LIKE %s
            ORDER BY token
            LIMIT %s
        """
        
        with self.db_config.get_cursor(dictionary=True) as cursor:
            cursor.execute(query, (source_field, limit))
            results = cursor.fetchall()
        
        return [row['token'] for row in results]
     