#!/usr/bin/env python3
"""
Script to generate PowerPoint presentation for Distributed Song Recommendation System
Requires: pip install python-pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def set_font_size(paragraph, size_pt):
    """Helper function to set font size for a paragraph"""
    for run in paragraph.runs:
        run.font.size = Pt(size_pt)

def format_text_frame(tf, title_size=18, body_size=12, bullet_size=11):
    """Format text frame with appropriate font sizes"""
    for i, paragraph in enumerate(tf.paragraphs):
        if i == 0:  # First paragraph (title/heading)
            set_font_size(paragraph, title_size)
        elif paragraph.level == 0:  # Main body text
            set_font_size(paragraph, body_size)
        elif paragraph.level == 1:  # First level bullets
            set_font_size(paragraph, bullet_size)
        else:  # Nested bullets
            set_font_size(paragraph, bullet_size - 1)

def create_presentation():
    """Create the PowerPoint presentation"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title Slide
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Distributed Song Recommendation System\nusing Apache Spark"
    subtitle.text = "Abhilasha Senapati, Avinash Nandayala, Tanvi Agarwal, Varun Panigrahy\nCOMPSCI 532 - Final Project"
    # Set font sizes for title slide
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 32)
    for paragraph in subtitle.text_frame.paragraphs:
        set_font_size(paragraph, 16)
    
    # Slide 2: Project Overview
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Project Overview"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Project Goal"
    p = tf.add_paragraph()
    p.text = "• Design and implement a scalable, distributed song recommendation system"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Process large-scale song listening datasets (Million Song Dataset)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Generate personalized song recommendations using collaborative filtering"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nKey Objectives"
    p = tf.add_paragraph()
    p.text = "• Demonstrate distributed data processing with Apache Spark"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Showcase data locality and fault tolerance"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Optimize performance across single-node and multi-executor configurations"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Benchmark ALS (Alternating Least Squares) model performance"
    p.level = 1
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 3: System Architecture - High Level
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "System Architecture - High Level"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Architecture Overview"
    p = tf.add_paragraph()
    p.text = "Data Sources → Spark Ingestion → Preprocessing → ALS Training → Recommendations"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nKey Components:"
    p = tf.add_paragraph()
    p.text = "• Million Song Dataset (48M+ interactions)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• PySpark 3.5.1 | Java 17 | Google Colab"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Data cleaning, transformation, indexing"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• ALS collaborative filtering model"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Top-K recommendation generation"
    p.level = 1
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 4: Spark Configuration
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Spark Execution Modes"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Multi-Executor Configuration"
    p = tf.add_paragraph()
    p.text = "• Master: local[*] (uses all CPU cores)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Driver Memory: 4GB | Executor Memory: 4GB"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Shuffle Partitions: 64"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Serializer: KryoSerializer"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nSingle-Executor Configuration"
    p = tf.add_paragraph()
    p.text = "• Master: local[1] (single core)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Driver Memory: 4GB | Executor Memory: 4GB"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Shuffle Partitions: 4"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Serializer: KryoSerializer"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nKey Difference: Parallelism vs Sequential Processing"
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 5: Data Pipeline
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Data Pipeline Architecture"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Data Processing Flow"
    p = tf.add_paragraph()
    p.text = "1. Parse: Tab-separated CSV (user_id, song_id, count)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "2. Clean: Drop nulls, cast to int, filter count > 0"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "3. Transform: Apply log1p(count) → rating"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "4. Index: StringIndexer for user_id and song_id"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "5. Split: Train (90%) / Validation (10%)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nDataset Statistics"
    p = tf.add_paragraph()
    p.text = "• Raw rows: 48,373,586"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Clean rows: 48,373,586"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Subset for training: 300,000 (scalable to 1M+)"
    p.level = 1
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 6: ALS Model
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "ALS Model Architecture"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Alternating Least Squares (ALS) for Collaborative Filtering"
    p = tf.add_paragraph()
    p.text = "\nModel Parameters:"
    p = tf.add_paragraph()
    p.text = "• Algorithm: Implicit Matrix Factorization"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Rank: 16 (latent factors)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Regularization: 0.1"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Alpha: 40.0 (confidence scaling)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Max Iterations: 5"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nHow ALS Works:"
    p = tf.add_paragraph()
    p.text = "• Factorizes user-item matrix into User Factors × Item Factors"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Alternating optimization: Fix V, solve for U; Fix U, solve for V"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Generates top-K recommendations with confidence scores"
    p.level = 1
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 7: Benchmarking Setup
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Performance Benchmarking Setup"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Experimental Design"
    p = tf.add_paragraph()
    p.text = "\nDataset Sizes Tested:"
    p = tf.add_paragraph()
    p.text = "• 100,000 interactions"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• 300,000 interactions"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• 500,000 interactions"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• 1,000,000 interactions"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nConfigurations Compared:"
    p = tf.add_paragraph()
    p.text = "1. Multi-Executor (local[*]) - Parallel processing"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "2. Single-Executor (local[1]) - Sequential processing"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nMetrics: Training time, Memory usage, Scalability trends"
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 8: Multi-Executor Results
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Performance Results - Multi-Executor"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Multi-Executor Configuration Results"
    p = tf.add_paragraph()
    p.text = "\nDataset Size | Fit Time (seconds)"
    p = tf.add_paragraph()
    p.text = "100,000      | 94.27"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "300,000      | 111.56"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "500,000      | 112.17"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "1,000,000    | 112.86"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nKey Observations:"
    p = tf.add_paragraph()
    p.text = "• Efficient parallel processing"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Time increases from 100K to 300K, then plateaus"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Leverages all available CPU cores"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Sub-linear scaling after 300K interactions"
    p.level = 1
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 9: Single-Executor Results
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Performance Results - Single-Executor"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Single-Executor Configuration Results"
    p = tf.add_paragraph()
    p.text = "\nDataset Size | Fit Time (seconds)"
    p = tf.add_paragraph()
    p.text = "100,000      | 205.56"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "300,000      | 210.90"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "500,000      | 211.83"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "1,000,000    | 212.53"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nKey Observations:"
    p = tf.add_paragraph()
    p.text = "• Sequential processing limitation"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Consistently ~2x slower than multi-executor"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Similar plateau pattern after 300K"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Single core bottleneck"
    p.level = 1
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 10: Comparative Analysis
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Comparative Performance Analysis"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Multi-Executor vs Single-Executor"
    p = tf.add_paragraph()
    p.text = "\nKey Findings:"
    p = tf.add_paragraph()
    p.text = "• Multi-Executor: ~2x faster across all sizes"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Efficiency Gain: 54-56% reduction in training time"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Scaling Pattern: Both show plateau after 300K"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Parallelism Benefit: Clear advantage of distributed processing"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nConclusion: Multi-executor configuration significantly outperforms single-executor"
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 11: Sample Recommendations
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Sample Recommendations"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Recommendation Output Example"
    p = tf.add_paragraph()
    p.text = "\nUser Index: 37"
    p = tf.add_paragraph()
    p.text = "Top 5 Recommendations:"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Item 24: Score 0.754"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "• Item 30: Score 0.574"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "• Item 16: Score 0.552"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "• Item 79: Score 0.527"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "• Item 354: Score 0.496"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "\nModel Validation:"
    p = tf.add_paragraph()
    p.text = "• Validation RMSE: 1.21 (on log1p normalized ratings)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Cold start strategy: Drop"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Implicit preferences: Handles play counts as signals"
    p.level = 1
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 12: Limitations
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "System Limitations & Challenges"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Single-Node Colab Simulation Limitations"
    p = tf.add_paragraph()
    p.text = "\nResource Constraints:"
    p = tf.add_paragraph()
    p.text = "• Shared resources on single machine"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Limited CPU cores (typically 2 in Colab)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Memory constraints (4GB driver/executor)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nMissing Distributed Features:"
    p = tf.add_paragraph()
    p.text = "• No network overhead simulation"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• No inter-node communication costs"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• No fault tolerance mechanisms"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• No true horizontal scaling"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nNote: local[*] provides parallelism simulation, not true distribution"
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 13: Key Insights
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Key Insights & Learnings"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Project Insights"
    p = tf.add_paragraph()
    p.text = "\nPerformance Insights:"
    p = tf.add_paragraph()
    p.text = "1. Parallelism Matters: Multi-executor shows 2x speedup"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "2. Scaling Patterns: Sub-linear scaling after 300K interactions"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "3. Configuration Impact: Spark settings significantly affect performance"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nTechnical Learnings:"
    p = tf.add_paragraph()
    p.text = "1. Data Preprocessing: Critical for model quality"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "2. Caching Strategy: Important for iterative algorithms (ALS)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "3. Partitioning: Shuffle partitions affect performance"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "4. Memory Management: Proper allocation prevents OOM errors"
    p.level = 1
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 14: Future Work
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Future Work & Optimizations"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Planned Enhancements"
    p = tf.add_paragraph()
    p.text = "\nPerformance Optimizations:"
    p = tf.add_paragraph()
    p.text = "• Implement adaptive caching strategies"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Optimize partitioning for data locality"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Reduce shuffle overhead"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Fine-tune ALS hyperparameters"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nFeature Extensions:"
    p = tf.add_paragraph()
    p.text = "• Add content-based filtering (genre, artist, tempo)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Compare collaborative vs content-based approaches"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Implement hybrid recommendation system"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Add Precision@K and RMSE metrics"
    p.level = 1
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 15: Conclusion
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Conclusion"
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 28)
    tf = content.text_frame
    tf.text = "Project Summary"
    p = tf.add_paragraph()
    p.text = "\nAchievements:"
    p = tf.add_paragraph()
    p.text = "✅ Implemented scalable Spark-based recommendation system"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Built and validated ALS collaborative filtering model"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Benchmarked single vs multi-executor configurations"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Generated performance scalability charts"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Processed 48M+ interactions with efficient preprocessing"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nKey Contributions:"
    p = tf.add_paragraph()
    p.text = "• Demonstrated distributed data processing principles"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Showed performance benefits of parallel execution"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Provided insights into Spark optimization strategies"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Created reusable pipeline for recommendation systems"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "\nImpact: Foundation for production-scale recommendation systems"
    format_text_frame(tf, title_size=16, body_size=12, bullet_size=11)
    
    # Slide 16: Questions
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Questions & Discussion"
    subtitle.text = "Thank You!\n\nTeam: Abhilasha Senapati, Avinash Nandayala, Tanvi Agarwal, Varun Panigrahy\nCourse: COMPSCI 532\nProject: Distributed Song Recommendation System using Apache Spark"
    # Set font sizes for questions slide
    for paragraph in title.text_frame.paragraphs:
        set_font_size(paragraph, 32)
    for paragraph in subtitle.text_frame.paragraphs:
        set_font_size(paragraph, 16)
    
    return prs

if __name__ == "__main__":
    print("Generating PowerPoint presentation...")
    prs = create_presentation()
    output_file = "Distributed_Song_Recommendation_Presentation.pptx"
    prs.save(output_file)
    print(f"Presentation saved as: {output_file}")


