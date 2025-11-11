🎯 ROADMAP: Dari Data Scraping → Paper Publikasi

paper 1 : Named Entity Recognition for Job Market Analysis: Extracting Skills and Requirements from Web-Scraped Job Advertisements


FASE 1: PERSIAPAN & EKSPLORASI DATA (Week 1-2)
Step 1.1: Explore & Understand Your Data
pythonimport pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load scraped data
df = pd.read_csv('job_postings.csv')

# Basic exploration
print(f"Total job postings: {len(df)}")
print(f"\nColumns: {df.columns.tolist()}")
print(f"\nMissing values:\n{df.isnull().sum()}")

# Data statistics
print(f"\nUnique companies: {df['perusahaan'].nunique()}")
print(f"Unique locations: {df['lokasi'].nunique()}")
print(f"Date range: {df['tanggal_posting'].min()} to {df['tanggal_posting'].max()}")

# Visualize distributions
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

# Top 10 industries
df['industri'].value_counts().head(10).plot(kind='barh', ax=axes[0,0])
axes[0,0].set_title('Top 10 Industries')

# Job levels
df['level'].value_counts().plot(kind='bar', ax=axes[0,1])
axes[0,1].set_title('Job Levels Distribution')

# Locations
df['lokasi'].value_counts().head(10).plot(kind='barh', ax=axes[1,0])
axes[1,0].set_title('Top 10 Locations')

# Job types
df['tipe_pekerjaan'].value_counts().plot(kind='pie', ax=axes[1,1], autopct='%1.1f%%')
axes[1,1].set_title('Job Types')

plt.tight_layout()
plt.savefig('data_exploration.png', dpi=300)
plt.show()
Output yang diharapkan:

Deskripsi statistik dataset
Visualisasi distribusi data
Identifikasi field mana yang paling penting


Step 1.2: Analyze Text Fields
python# Analyze text length and content
text_fields = ['tanggung_jawab', 'kualifikasi', 'deskripsi_singkat']

for field in text_fields:
    print(f"\n=== {field.upper()} ===")
    
    # Remove null values
    texts = df[field].dropna()
    
    # Length statistics
    lengths = texts.str.len()
    print(f"Avg length: {lengths.mean():.0f} chars")
    print(f"Min/Max: {lengths.min()}/{lengths.max()}")
    
    # Sample content
    print(f"\nSample content:")
    print(texts.iloc[0][:200] + "...")
    
# Skills analysis
skills_list = df['keahlian'].dropna().str.split(',').explode()
skills_list = skills_list.str.strip()

print("\n=== TOP 20 SKILLS ===")
print(skills_list.value_counts().head(20))
```

**Pertanyaan untuk dijawab:**
- Berapa banyak data yang cukup untuk dianalisis? (minimal 500-1000 job postings)
- Field mana yang paling informatif?
- Apakah ada pola dalam penulisan skills?

---

## **FASE 2: LITERATURE REVIEW** (Week 2-3)

### **Step 2.1: Cari Paper Terkait**

Gunakan Google Scholar, IEEE Xplore, ACM Digital Library:

**Keywords untuk search:**
- "job posting information extraction"
- "named entity recognition job advertisements"
- "skill extraction NLP"
- "job market analysis text mining"
- "resume parsing NER"

**Paper yang HARUS dibaca (minimum 15-20 paper):**

1. **NER & Information Extraction:**
   - "Named Entity Recognition: A Survey" 
   - "BERT for NER tasks"
   - "BiLSTM-CRF for sequence labeling"

2. **Job Market Domain:**
   - "Skill extraction from job postings"
   - "Job recommendation using text mining"
   - "Automated job description analysis"

3. **Indonesian NLP (kalau ada):**
   - "IndoBERT: Indonesian BERT model"
   - "NER for Indonesian text"

### **Step 2.2: Buat Literature Matrix**
```
| Paper | Year | Method | Dataset | Results | Limitations |
|-------|------|--------|---------|---------|-------------|
| [1]   | 2023 | BERT   | 10K jobs| F1: 0.89| English only|
| [2]   | 2022 | CRF    | 5K jobs | F1: 0.82| Rule-based  |
Goal: Identifikasi research gap Anda!

Belum ada untuk Bahasa Indonesia?
Dataset lebih besar?
Method yang lebih baik?
Domain spesifik (tech jobs, healthcare, dll)?


FASE 3: DEFINE RESEARCH QUESTIONS (Week 3)
Step 3: Tentukan Fokus Penelitian
Contoh Research Questions:
RQ1: Metode NER mana yang paling efektif untuk ekstraksi skill dari job posting berbahasa Indonesia/English?
RQ2: Bagaimana performa model NER pada entity yang berbeda (hard skills vs soft skills vs requirements)?
RQ3: Skill apa yang paling banyak dibutuhkan di industri teknologi Indonesia?
RQ4: Apakah ada korelasi antara skill requirements dengan salary range dan job level?

FASE 4: DATA ANNOTATION (Week 4-6) ⚠️ PALING PENTING
Step 4.1: Define Entity Categories
python# Define your entity types
ENTITY_TYPES = {
    'HARD_SKILL': ['Python', 'Java', 'SQL', 'React', 'Machine Learning'],
    'SOFT_SKILL': ['leadership', 'communication', 'teamwork', 'problem solving'],
    'TOOL': ['Git', 'Docker', 'AWS', 'Figma', 'Jira'],
    'EDUCATION': ['S1', 'S2', 'D3', 'Bachelor', 'Master'],
    'EXPERIENCE': ['3+ years', '2-5 tahun', 'fresh graduate'],
    'CERTIFICATION': ['PMP', 'AWS Certified', 'TOEFL', 'IELTS'],
    'BENEFIT': ['BPJS', 'insurance', 'bonus', 'remote', 'flexible hours']
}
Step 4.2: Create Annotation Tool
Saya buatkan tool sederhana untuk Anda:
pythonimport json
from pathlib import Path

class SimpleAnnotationTool:
    def __init__(self, data_file, output_file):
        self.df = pd.read_csv(data_file)
        self.output_file = output_file
        self.annotations = []
        
        # Load existing annotations if any
        if Path(output_file).exists():
            with open(output_file, 'r', encoding='utf-8') as f:
                self.annotations = json.load(f)
    
    def annotate_batch(self, start_idx=0, batch_size=10):
        """Annotate a batch of job postings"""
        
        for idx in range(start_idx, min(start_idx + batch_size, len(self.df))):
            job = self.df.iloc[idx]
            
            print(f"\n{'='*80}")
            print(f"Job #{idx + 1}/{len(self.df)}")
            print(f"{'='*80}")
            print(f"Title: {job['judul']}")
            print(f"Company: {job['perusahaan']}")
            print(f"\n--- TANGGUNG JAWAB ---")
            print(job['tanggung_jawab'])
            print(f"\n--- KUALIFIKASI ---")
            print(job['kualifikasi'])
            print(f"\n--- SKILLS ---")
            print(job['keahlian'])
            
            # Manual input
            print("\n" + "="*80)
            print("Annotate entities (format: text|entity_type)")
            print("Entity types: HARD_SKILL, SOFT_SKILL, TOOL, EDUCATION, EXPERIENCE, CERT, BENEFIT")
            print("Type 'done' when finished, 'skip' to skip this job")
            print("="*80)
            
            entities = []
            while True:
                annotation = input("\nEntity (or 'done'/'skip'): ").strip()
                
                if annotation.lower() == 'done':
                    break
                elif annotation.lower() == 'skip':
                    entities = None
                    break
                
                if '|' in annotation:
                    text, entity_type = annotation.split('|', 1)
                    entities.append({
                        'text': text.strip(),
                        'type': entity_type.strip().upper()
                    })
                    print(f"✓ Added: {text.strip()} as {entity_type.strip()}")
            
            if entities is not None:
                self.annotations.append({
                    'job_id': idx,
                    'judul': job['judul'],
                    'entities': entities
                })
                
                # Save after each annotation
                self.save()
                print(f"✓ Saved! Total annotated: {len(self.annotations)}")
    
    def save(self):
        """Save annotations to file"""
        with open(self.output_file, 'w', encoding='utf-8') as f:
            json.dump(self.annotations, f, indent=2, ensure_ascii=False)
    
    def get_statistics(self):
        """Get annotation statistics"""
        total_jobs = len(self.annotations)
        entity_counts = {}
        
        for job in self.annotations:
            for entity in job['entities']:
                entity_type = entity['type']
                entity_counts[entity_type] = entity_counts.get(entity_type, 0) + 1
        
        print(f"\n{'='*50}")
        print(f"ANNOTATION STATISTICS")
        print(f"{'='*50}")
        print(f"Total annotated jobs: {total_jobs}")
        print(f"\nEntity counts:")
        for entity_type, count in sorted(entity_counts.items()):
            print(f"  {entity_type}: {count}")

# Usage
tool = SimpleAnnotationTool('job_postings.csv', 'annotations.json')
tool.annotate_batch(start_idx=0, batch_size=10)
tool.get_statistics()
Step 4.3: Annotation Guidelines
Berapa banyak data yang perlu di-annotate?

Minimum: 100-200 job postings
Good: 500-1000 job postings
Excellent: 1000+ job postings

Tips Annotation:

Annotate konsisten (buat guideline tertulis)
Mulai dari 50 data, review, perbaiki guideline
Jika berdua/bertiga, cek inter-annotator agreement
Prioritas: skill extraction dulu (paling penting)


FASE 5: MODEL DEVELOPMENT (Week 7-10)
Step 5.1: Baseline Model (Rule-based)
pythonimport re
from typing import List, Tuple

class RuleBasedSkillExtractor:
    def __init__(self):
        # Load skill dictionary
        self.hard_skills = set([
            'python', 'java', 'javascript', 'sql', 'react', 'node.js',
            'machine learning', 'deep learning', 'data analysis',
            'html', 'css', 'php', 'ruby', 'c++', 'c#', 'go', 'rust'
        ])
        
        self.soft_skills = set([
            'leadership', 'communication', 'teamwork', 'problem solving',
            'kepemimpinan', 'komunikasi', 'kerja sama tim'
        ])
        
        self.tools = set([
            'git', 'docker', 'kubernetes', 'aws', 'azure', 'gcp',
            'jira', 'figma', 'photoshop', 'excel', 'tableau'
        ])
    
    def extract_skills(self, text: str) -> List[Tuple[str, str]]:
        """Extract skills from text"""
        if not text:
            return []
        
        text_lower = text.lower()
        found_entities = []
        
        # Check hard skills
        for skill in self.hard_skills:
            if skill in text_lower:
                # Find position in original text
                match = re.search(re.escape(skill), text_lower)
                if match:
                    original_text = text[match.start():match.end()]
                    found_entities.append((original_text, 'HARD_SKILL'))
        
        # Check soft skills
        for skill in self.soft_skills:
            if skill in text_lower:
                match = re.search(re.escape(skill), text_lower)
                if match:
                    original_text = text[match.start():match.end()]
                    found_entities.append((original_text, 'SOFT_SKILL'))
        
        # Check tools
        for tool in self.tools:
            if tool in text_lower:
                match = re.search(re.escape(tool), text_lower)
                if match:
                    original_text = text[match.start():match.end()]
                    found_entities.append((original_text, 'TOOL'))
        
        return found_entities

# Test
extractor = RuleBasedSkillExtractor()
text = "Menguasai Python, Java, dan Git. Memiliki leadership yang baik."
entities = extractor.extract_skills(text)
print(entities)
Step 5.2: Machine Learning Model (spaCy)
pythonimport spacy
from spacy.training import Example
import random

def train_spacy_ner(train_data, n_iter=30):
    """
    train_data format:
    [
        ("text here", {"entities": [(start, end, "LABEL")]}),
        ...
    ]
    """
    
    # Create blank model
    nlp = spacy.blank("xx")  # multilingual
    
    # Add NER pipeline
    if "ner" not in nlp.pipe_names:
        ner = nlp.add_pipe("ner")
    else:
        ner = nlp.get_pipe("ner")
    
    # Add labels
    for _, annotations in train_data:
        for ent in annotations.get("entities"):
            ner.add_label(ent[2])
    
    # Train
    optimizer = nlp.begin_training()
    
    for itn in range(n_iter):
        random.shuffle(train_data)
        losses = {}
        
        for text, annotations in train_data:
            doc = nlp.make_doc(text)
            example = Example.from_dict(doc, annotations)
            nlp.update([example], drop=0.5, losses=losses)
        
        print(f"Iteration {itn+1}/{n_iter}, Loss: {losses['ner']:.2f}")
    
    return nlp

# Convert your annotations to spaCy format
def convert_annotations_to_spacy(annotations_file):
    with open(annotations_file, 'r', encoding='utf-8') as f:
        annotations = json.load(f)
    
    train_data = []
    
    for job in annotations:
        # You need to create character-level annotations
        # This is simplified - you'll need to adjust based on your data
        text = job['tanggung_jawab'] + " " + job['kualifikasi']
        entities = []
        
        for entity in job['entities']:
            # Find entity position in text
            start = text.find(entity['text'])
            if start != -1:
                end = start + len(entity['text'])
                entities.append((start, end, entity['type']))
        
        train_data.append((text, {"entities": entities}))
    
    return train_data
Step 5.3: Deep Learning (BERT-based)
pythonfrom transformers import BertTokenizerFast, BertForTokenClassification
from transformers import Trainer, TrainingArguments
import torch

# Using IndoBERT or multilingual BERT
model_name = "indobenchmark/indobert-base-p1"  # or "bert-base-multilingual-cased"

tokenizer = BertTokenizerFast.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(
    model_name, 
    num_labels=len(ENTITY_TYPES) * 2 + 1  # BIO tagging
)

# Training code (simplified)
# You'll need to prepare data in BIO format
# B-SKILL, I-SKILL, O, etc.

FASE 6: EVALUATION (Week 11-12)
Step 6.1: Split Data
pythonfrom sklearn.model_selection import train_test_split

# Split annotations
train_data, test_data = train_test_split(
    annotations, 
    test_size=0.2, 
    random_state=42
)

val_data, test_data = train_test_split(
    test_data, 
    test_size=0.5, 
    random_state=42
)

print(f"Train: {len(train_data)}")
print(f"Validation: {len(val_data)}")
print(f"Test: {len(test_data)}")
Step 6.2: Evaluation Metrics
pythonfrom sklearn.metrics import classification_report, precision_recall_fscore_support

def evaluate_ner(true_entities, pred_entities):
    """
    true_entities: [(text, type), ...]
    pred_entities: [(text, type), ...]
    """
    
    # Convert to sets for comparison
    true_set = set(true_entities)
    pred_set = set(pred_entities)
    
    # Calculate metrics
    tp = len(true_set & pred_set)
    fp = len(pred_set - true_set)
    fn = len(true_set - pred_set)
    
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    
    return {
        'precision': precision,
        'recall': recall,
        'f1': f1,
        'tp': tp,
        'fp': fp,
        'fn': fn
    }

# Evaluate per entity type
def evaluate_by_entity_type(test_data, model):
    results = {}
    
    for entity_type in ENTITY_TYPES.keys():
        true_entities = []
        pred_entities = []
        
        for job in test_data:
            # Get true entities of this type
            true = [(e['text'], e['type']) for e in job['entities'] if e['type'] == entity_type]
            
            # Get predicted entities
            pred = model.extract(job['text'])  # your model's predict method
            pred = [(e[0], e[1]) for e in pred if e[1] == entity_type]
            
            true_entities.extend(true)
            pred_entities.extend(pred)
        
        results[entity_type] = evaluate_ner(true_entities, pred_entities)
    
    return results

FASE 7: ANALYSIS & INSIGHTS (Week 13-14)
Step 7.1: Skill Trend Analysis
python# Extract all skills from dataset
all_skills = []

for idx, job in df.iterrows():
    text = str(job['kualifikasi']) + " " + str(job['tanggung_jawab'])
    skills = model.extract_skills(text)  # your best model
    all_skills.extend([(skill, job['industri'], job['level']) for skill, _ in skills])

# Create DataFrame
skills_df = pd.DataFrame(all_skills, columns=['skill', 'industri', 'level'])

# Top skills overall
top_skills = skills_df['skill'].value_counts().head(20)
plt.figure(figsize=(12, 6))
top_skills.plot(kind='barh')
plt.title('Top 20 Most Demanded Skills')
plt.xlabel('Frequency')
plt.tight_layout()
plt.savefig('top_skills.png', dpi=300)

# Skills by industry
skills_by_industry = skills_df.groupby(['industri', 'skill']).size().reset_index(name='count')
top_by_industry = skills_by_industry.sort_values('count', ascending=False).groupby('industri').head(5)

# Skills by job level
skills_by_level = skills_df.groupby(['level', 'skill']).size().reset_index(name='count')
Step 7.2: Correlation Analysis
python# Correlation between skills and salary
# (if salary data is available)

# Skills co-occurrence network
from collections import defaultdict
import networkx as nx

skill_pairs = defaultdict(int)

for idx, job in df.iterrows():
    skills = model.extract_skills(job['kualifikasi'])
    skill_list = [s[0] for s in skills]
    
    # Count co-occurrences
    for i in range(len(skill_list)):
        for j in range(i+1, len(skill_list)):
            pair = tuple(sorted([skill_list[i], skill_list[j]]))
            skill_pairs[pair] += 1

# Create network graph
G = nx.Graph()
for (skill1, skill2), count in skill_pairs.items():
    if count > 5:  # threshold
        G.add_edge(skill1, skill2, weight=count)

# Visualize
plt.figure(figsize=(15, 15))
pos = nx.spring_layout(G, k=0.5, iterations=50)
nx.draw_networkx(G, pos, with_labels=True, node_color='lightblue', 
                 node_size=1000, font_size=10, font_weight='bold')
plt.title('Skills Co-occurrence Network')
plt.axis('off')
plt.tight_layout()
plt.savefig('skill_network.png', dpi=300)

FASE 8: WRITE THE PAPER (Week 15-18)
Step 8.1: Paper Structure
markdown# Paper Outline

## 1. ABSTRACT (200-250 words)
- Background: Job market analysis importance
- Problem: Manual extraction is time-consuming
- Method: NER using [your best method]
- Results: F1-score 0.XX for skill extraction
- Conclusion: Successfully extracted skills, insights revealed

## 2. INTRODUCTION (2-3 pages)
- 2.1 Background & Motivation
  - Job market dynamics in Indonesia
  - Importance of skill analysis
  - Current challenges
  
- 2.2 Research Questions
  - RQ1: Best NER method?
  - RQ2: Performance per entity type?
  - RQ3: Skill trends?
  
- 2.3 Contributions
  - New annotated dataset for Indonesian job postings
  - Comparative study of NER methods
  - Insights on job market trends
  
- 2.4 Paper Organization

## 3. RELATED WORK (3-4 pages)
- 3.1 Information Extraction from Job Postings
- 3.2 Named Entity Recognition Methods
- 3.3 Job Market Analysis Studies
- 3.4 Research Gap

## 4. METHODOLOGY (4-5 pages)
- 4.1 Data Collection
  - Web scraping process
  - Data statistics
  - Data distribution
  
- 4.2 Data Preprocessing
  - Cleaning
  - Tokenization
  - Sentence segmentation
  
- 4.3 Annotation Process
  - Entity types definition
  - Annotation guidelines
  - Inter-annotator agreement (if applicable)
  
- 4.4 NER Models
  - 4.4.1 Rule-based Baseline
  - 4.4.2 spaCy NER
  - 4.4.3 BERT-based NER
  
- 4.5 Evaluation Metrics
  - Precision, Recall, F1-score
  - Per-entity evaluation

## 5. EXPERIMENTS & RESULTS (4-5 pages)
- 5.1 Dataset Statistics
- 5.2 Model Performance Comparison
  - Overall performance
  - Per-entity performance
  - Error analysis
  
- 5.3 Skill Analysis
  - Most demanded skills
  - Skills by industry
  - Skills by job level
  - Skill co-occurrence patterns

## 6. DISCUSSION (2-3 pages)
- 6.1 Key Findings
- 6.2 Implications for Job Seekers
- 6.3 Implications for Employers
- 6.4 Limitations
- 6.5 Future Work

## 7. CONCLUSION (1 page)

## REFERENCES (2-3 pages)

## APPENDIX (optional)
- A. Annotation Guidelines
- B. Sample Annotations
- C. Additional Visualizations
Step 8.2: Writing Tips
DO:

Gunakan present tense untuk fakta umum
Past tense untuk metodologi dan hasil Anda
Passive voice untuk metode: "The data was collected..."
Active voice untuk results: "We found that..."
Cite every claim: "NER is effective for... [15]"
Use figures and tables extensively

DON'T:

Jangan gunakan "I" atau "we" berlebihan
Jangan claim tanpa bukti
Jangan ignore limitations
Jangan plagiarize (always paraphrase and cite)

Step 8.3: Tables & Figures Needed
python# Table 1: Dataset Statistics
"""
| Metric | Value |
|--------|-------|
| Total job postings | 5,432 |
| Date range | Jan-Oct 2024 |
| Unique companies | 1,234 |
| Industries | 25 |
"""

# Table 2: Annotation Statistics
"""
| Entity Type | Count | Examples |
|-------------|-------|----------|
| HARD_SKILL | 3,456 | Python, SQL |
| SOFT_SKILL | 1,234 | Leadership |
"""

# Table 3: Model Performance
"""
| Model | Precision | Recall | F1 |
|-------|-----------|--------|-----|
| Rule-based | 0.75 | 0.68 | 0.71 |
| spaCy | 0.82 | 0.79 | 0.80 |
| BERT | 0.89 | 0.87 | 0.88 |
"""

# Figure 1: Data distribution (from Step 1)
# Figure 2: Annotation tool interface
# Figure 3: Model architecture
# Figure 4: Performance comparison (bar chart)
# Figure 5: Top 20 skills (horizontal bar)
# Figure 6: Skills by industry (heatmap)
# Figure 7: Skill co-occurrence network
```

---

## **FASE 9: REVIEW & REVISION** (Week 19-20)

### **Step 9.1: Self-Review Checklist**
```
□ Abstract clearly summarizes the paper
□ Introduction motivates the problem
□ Related work covers 15+ papers
□ Methodology is reproducible
□ Results answer all RQs
□ All figures have captions
□ All tables are readable
□ Discussion addresses limitations
□ Conclusion summarizes contributions
□ References formatted correctly
□ Grammar checked (Grammarly)
□ Plagiarism checked (Turnitin/iThenticate)
```

### **Step 9.2: Get Feedback**

1. **From advisor/supervisor** (if academic)
2. **From peers** (same research area)
3. **From senior researchers**

**Questions to ask reviewers:**
- Is the motivation clear?
- Are the methods well-explained?
- Are the results convincing?
- What's missing?

---

## **FASE 10: SUBMISSION** (Week 21+)

### **Step 10.1: Choose Target Venue**

**Journals (6-12 months review):**
- IEEE Transactions on Knowledge and Data Engineering
- ACM Transactions on Information Systems
- Information Processing & Management
- Expert Systems with Applications

**Conferences (3-6 months review):**
- ACL, EMNLP, NAACL (NLP conferences)
- AAAI, IJCAI (AI conferences)
- WWW, KDD (Web/Data Mining)
- PACLIC (Indonesia/Asia focus)

**Tips memilih venue:**
- Check acceptance rate (30-40% is good)
- Check impact factor/ranking
- Check previous papers (similar topics?)
- Check deadlines

### **Step 10.2: Prepare Submission**
```
Required files:
□ Paper PDF (anonymized for double-blind review)
□ LaTeX/Word source files
□ Figures (high resolution, separate files)
□ Supplementary materials (code, data, appendix)
□ Cover letter
Step 10.3: After Submission
Timeline:

Week 1-2: Desk rejection check (if format wrong)
Week 4-12: Under review
Week 12-16: Reviews received

Possible outcomes:

Accept (rare, ~5%)
Minor revision (good, ~20%)
Major revision (common, ~30%)
Reject (don't give up, ~45%)

If rejected:

Read reviews carefully
Improve based on feedback
Submit to another venue
Don't take it personally!


TIMELINE SUMMARY
WeekPhaseTasks1-2Data ExplorationAnalyze scraped data, visualizations2-3Literature ReviewRead 15-20 papers, identify gap3Research DesignDefine RQs, methodology4-6AnnotationAnnotate 500-1000 job postings7-10Model DevelopmentImplement 3+ NER methods11-12EvaluationTrain, test, compare models13-14AnalysisSkill trends, insights, visualizations15-18WritingDraft paper sections19-20ReviewSelf-review, get feedback, revise21+SubmissionChoose venue, submit
Total: ~5-6 months (jika full-time), 8-12 months (jika part-time)

RESOURCES & TOOLS
Software:

Python: Pandas, spaCy, Transformers, sklearn
Visualization: Matplotlib, Seaborn, Plotly
Writing: LaTeX (Overleaf), Microsoft Word
Reference: Zotero, Mendeley
Grammar: Grammarly, QuillBot

Datasets (for reference):

SkillNER: skill extraction dataset
ESCO: European skills taxonomy
O*NET: US occupation database

Learning Resources:

spaCy course: https://course.