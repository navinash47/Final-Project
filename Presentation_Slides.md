# Distributed Song Recommendation System using Apache Spark
## COMPSCI 532 Final Project Presentation

---

## Slide 1: Title Slide
**Distributed Song Recommendation System using Apache Spark**

Team Members:
- Abhilasha Senapati
- Avinash Nandayala
- Tanvi Agarwal
- Varun Panigrahy

COMPSCI 532 - Final Project

---

## Slide 2: Project Overview
**Project Goal**
- Design and implement a scalable, distributed song recommendation system
- Process large-scale song listening datasets (Million Song Dataset)
- Generate personalized song recommendations using collaborative filtering

**Key Objectives**
- Demonstrate distributed data processing with Apache Spark
- Showcase data locality and fault tolerance
- Optimize performance across single-node and multi-executor configurations
- Benchmark ALS (Alternating Least Squares) model performance

---

## Slide 3: System Architecture - High Level
**Architecture Overview**

```
┌─────────────────────────────────────────────────────────┐
│                    Data Sources                          │
│         Million Song Dataset (train_triplets.txt)        │
│              48M+ user-song interactions                 │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Spark Data Ingestion Layer                  │
│         PySpark 3.5.1 | Java 17 | Google Colab           │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│            Data Preprocessing Pipeline                   │
│  • Load & Parse (tab-separated)                         │
│  • Clean (dropna, filter count > 0)                      │
│  • Transform (log1p normalization)                       │
│  • Index (StringIndexer for user/song IDs)               │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              ALS Model Training Layer                   │
│  • Collaborative Filtering (Implicit Preferences)       │
│  • Rank=16, RegParam=0.1, Alpha=40.0, MaxIter=5        │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│            Recommendation Generation                    │
│  • Top-K recommendations per user                       │
│  • Performance metrics (RMSE)                            │
└─────────────────────────────────────────────────────────┘
```

---

## Slide 4: System Architecture - Spark Configuration
**Spark Execution Modes**

**Multi-Executor Configuration**
- Master: `local[*]` (uses all available CPU cores)
- Driver Memory: 4GB
- Executor Memory: 4GB
- Shuffle Partitions: 64
- Serializer: KryoSerializer

**Single-Executor Configuration**
- Master: `local[1]` (single core)
- Driver Memory: 4GB
- Executor Memory: 4GB
- Shuffle Partitions: 4
- Serializer: KryoSerializer

**Key Difference**: Parallelism vs Sequential Processing

---

## Slide 5: Data Pipeline Architecture
**Data Processing Flow**

```
Raw Data (train_triplets.txt)
    │
    ├─► Parse: Tab-separated CSV
    │   Format: user_id, song_id, count
    │
    ├─► Clean:
    │   • Drop null values
    │   • Cast count to integer
    │   • Filter count > 0
    │
    ├─► Transform:
    │   • Apply log1p(count) → rating
    │   • Normalize interaction strength
    │
    ├─► Index:
    │   • StringIndexer: user_id → userIndex
    │   • StringIndexer: song_id → itemIndex
    │
    └─► Split:
        • Train: 90%
        • Validation: 10%
```

**Dataset Statistics**
- Raw rows: 48,373,586
- Clean rows: 48,373,586
- Subset for training: 300,000 (scalable to 1M+)

---

## Slide 6: ALS Model Architecture
**Alternating Least Squares (ALS) for Collaborative Filtering**

**Model Parameters**
- Algorithm: Implicit Matrix Factorization
- Rank: 16 (latent factors)
- Regularization: 0.1
- Alpha: 40.0 (confidence scaling)
- Max Iterations: 5

**How ALS Works**
```
User-Item Matrix (Sparse)
    │
    ├─► Factorize into:
    │   User Factors (U) × Item Factors (V) ≈ Ratings
    │
    ├─► Alternating Optimization:
    │   • Fix V, solve for U
    │   • Fix U, solve for V
    │   • Iterate until convergence
    │
    └─► Generate Recommendations:
        • Predict ratings for unseen items
        • Rank by predicted score
        • Return top-K items per user
```

**Output**: Personalized song recommendations with confidence scores

---

## Slide 7: Performance Benchmarking Setup
**Experimental Design**

**Dataset Sizes Tested**
- 100,000 interactions
- 300,000 interactions
- 500,000 interactions
- 1,000,000 interactions

**Configurations Compared**
1. Multi-Executor (`local[*]`)
   - Parallel processing across all cores
   - Simulates distributed environment

2. Single-Executor (`local[1]`)
   - Sequential processing
   - Baseline for comparison

**Metrics Collected**
- Training time (fit time)
- Memory usage (via Spark UI)
- Scalability trends

---

## Slide 8: Performance Results - Multi-Executor
**Multi-Executor Configuration Results**

| Dataset Size | Fit Time (seconds) | Performance |
|--------------|-------------------|-------------|
| 100,000      | 94.27             | Baseline    |
| 300,000      | 111.56            | +18.3%      |
| 500,000      | 112.17            | +19.0%      |
| 1,000,000    | 112.86            | +19.7%      |

**Key Observations**
- Efficient parallel processing
- Time increases from 100K to 300K, then plateaus
- Leverages all available CPU cores
- Optimal for distributed workloads

**Performance Trend**: Sub-linear scaling after 300K interactions

---

## Slide 9: Performance Results - Single-Executor
**Single-Executor Configuration Results**

| Dataset Size | Fit Time (seconds) | Performance |
|--------------|-------------------|-------------|
| 100,000      | 205.56            | Baseline    |
| 300,000      | 210.90            | +2.6%       |
| 500,000      | 211.83            | +3.1%       |
| 1,000,000    | 212.53            | +3.4%       |

**Key Observations**
- Sequential processing limitation
- Consistently ~2x slower than multi-executor
- Similar plateau pattern after 300K
- Single core bottleneck

**Performance Trend**: Minimal scaling improvement with size

---

## Slide 10: Comparative Performance Analysis
**Multi-Executor vs Single-Executor**

```
Performance Comparison (Fit Time in seconds)

250 ┤
200 ┤                    ●─── Single-Executor
    │                ●───
150 ┤            ●───
    │        ●───
100 ┤    ●─── Multi-Executor
    │●───
 50 ┤
  0 └────┬────┬────┬────┬───
     100K  300K  500K  1M
         Dataset Size
```

**Key Findings**
- **Multi-Executor**: ~2x faster across all sizes
- **Efficiency Gain**: 54-56% reduction in training time
- **Scaling Pattern**: Both show plateau after 300K
- **Parallelism Benefit**: Clear advantage of distributed processing

**Conclusion**: Multi-executor configuration significantly outperforms single-executor

---

## Slide 11: Sample Recommendations
**Recommendation Output Example**

**User Recommendations Format**
```
User Index: 37
Top 5 Recommendations:
  • Item 24: Score 0.754
  • Item 30: Score 0.574
  • Item 16: Score 0.552
  • Item 79: Score 0.527
  • Item 354: Score 0.496
```

**Model Validation**
- Validation RMSE: 1.21 (on log1p normalized ratings)
- Cold start strategy: Drop (handles new users/items)
- Implicit preferences: Handles play counts as signals

**Output**: Personalized song recommendations ready for deployment

---

## Slide 12: System Limitations & Challenges
**Single-Node Colab Simulation Limitations**

**Resource Constraints**
- Shared resources on single machine
- Limited CPU cores (typically 2 in Colab)
- Memory constraints (4GB driver/executor)

**Missing Distributed Features**
- No network overhead simulation
- No inter-node communication costs
- No fault tolerance mechanisms
- No true horizontal scaling

**Real-World Considerations**
- True distributed clusters have network latency
- Serialization/deserialization overhead
- Data locality optimization needed
- Failure recovery mechanisms required

**Note**: `local[*]` provides parallelism simulation, not true distribution

---

## Slide 13: Key Insights & Learnings
**Project Insights**

**Performance Insights**
1. **Parallelism Matters**: Multi-executor shows 2x speedup
2. **Scaling Patterns**: Sub-linear scaling after 300K interactions
3. **Configuration Impact**: Spark settings significantly affect performance

**Technical Learnings**
1. **Data Preprocessing**: Critical for model quality
2. **Caching Strategy**: Important for iterative algorithms (ALS)
3. **Partitioning**: Shuffle partitions affect performance
4. **Memory Management**: Proper allocation prevents OOM errors

**Best Practices Identified**
- Use appropriate Spark configurations
- Cache intermediate DataFrames
- Optimize shuffle operations
- Monitor Spark UI for bottlenecks

---

## Slide 14: Future Work & Optimizations
**Planned Enhancements**

**Performance Optimizations**
- Implement adaptive caching strategies
- Optimize partitioning for data locality
- Reduce shuffle overhead
- Fine-tune ALS hyperparameters

**Feature Extensions**
- Add content-based filtering (genre, artist, tempo)
- Compare collaborative vs content-based approaches
- Implement hybrid recommendation system
- Add Precision@K and RMSE metrics

**Scalability Improvements**
- Deploy on true distributed cluster (Dataproc/GCP)
- Test with full 48M+ interaction dataset
- Benchmark across varying cluster sizes
- Analyze network overhead in distributed setup

---

## Slide 15: Conclusion
**Project Summary**

**Achievements**
✅ Implemented scalable Spark-based recommendation system
✅ Built and validated ALS collaborative filtering model
✅ Benchmarked single vs multi-executor configurations
✅ Generated performance scalability charts
✅ Processed 48M+ interactions with efficient preprocessing

**Key Contributions**
- Demonstrated distributed data processing principles
- Showed performance benefits of parallel execution
- Provided insights into Spark optimization strategies
- Created reusable pipeline for recommendation systems

**Impact**: Foundation for production-scale recommendation systems

---

## Slide 16: Questions & Discussion
**Thank You!**

**Contact Information**
- Team: Abhilasha Senapati, Avinash Nandayala, Tanvi Agarwal, Varun Panigrahy
- Course: COMPSCI 532
- Project: Distributed Song Recommendation System using Apache Spark

**Questions?**

---

## Slide 17: Technical Stack
**Technologies Used**

**Core Technologies**
- Apache Spark 3.5.1
- PySpark (Python API)
- Java 17
- Google Colab

**Libraries & Tools**
- Spark MLlib (ALS algorithm)
- Pandas (data analysis)
- Matplotlib (visualization)
- Seaborn (enhanced plots)

**Data Source**
- Million Song Dataset
- train_triplets.txt (48M+ interactions)

**Deployment Environment**
- Google Colab (single-node simulation)
- Local Spark cluster (future: distributed cluster)

---

## Slide 18: Architecture Diagram - Detailed
**Complete System Architecture**

```
┌──────────────────────────────────────────────────────────────┐
│                    Google Colab Environment                   │
│  ┌────────────────────────────────────────────────────────┐  │
│  │              Spark Session Manager                      │  │
│  │  • Multi-Executor: local[*]                            │  │
│  │  • Single-Executor: local[1]                            │  │
│  │  • Memory: 4GB driver, 4GB executor                   │  │
│  └────────────────────┬───────────────────────────────────┘  │
│                       │                                       │
│  ┌────────────────────▼───────────────────────────────────┐  │
│  │         Data Ingestion & Preprocessing                  │  │
│  │  1. Load train_triplets.txt (48M rows)                 │  │
│  │  2. Clean: dropna, filter, cast                        │  │
│  │  3. Transform: log1p(count) → rating                   │  │
│  │  4. Index: StringIndexer (user_id, song_id)            │  │
│  │  5. Cache: MEMORY_AND_DISK                             │  │
│  └────────────────────┬───────────────────────────────────┘  │
│                       │                                       │
│  ┌────────────────────▼───────────────────────────────────┐  │
│  │              ALS Model Training                        │  │
│  │  • Train/Validation Split (90/10)                     │  │
│  │  • ALS.fit() with hyperparameters                     │  │
│  │  • Performance timing collection                      │  │
│  └────────────────────┬───────────────────────────────────┘  │
│                       │                                       │
│  ┌────────────────────▼───────────────────────────────────┐  │
│  │         Recommendation Generation                      │  │
│  │  • recommendForAllUsers(K=5)                          │  │
│  │  • Evaluation: RMSE on validation set                 │  │
│  │  • Export: CSV format                                 │  │
│  └────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────┘
```

---

## Slide 19: Performance Metrics Summary
**Comprehensive Performance Analysis**

**Training Time Comparison**

| Configuration    | 100K  | 300K  | 500K  | 1M    | Avg Speedup |
|------------------|-------|-------|-------|-------|-------------|
| Multi-Executor   | 94.27s| 111.56s| 112.17s| 112.86s| 1.0x (baseline) |
| Single-Executor  | 205.56s| 210.90s| 211.83s| 212.53s| 0.46x (2.18x slower) |

**Key Metrics**
- **Average Speedup**: 2.18x faster with multi-executor
- **Efficiency**: Multi-executor uses resources 2x more effectively
- **Scalability**: Both configurations plateau after 300K interactions
- **Overhead**: Minimal time increase from 500K to 1M (0.7s vs 0.7s)

**Conclusion**: Parallel processing provides significant performance benefits

---

## Slide 20: Final Summary
**Project Deliverables**

**Code & Implementation**
- Complete Spark pipeline in Jupyter notebook
- Data preprocessing and cleaning scripts
- ALS model training and evaluation code
- Performance benchmarking framework

**Analysis & Results**
- Performance comparison charts
- Scalability analysis
- Configuration optimization insights
- Sample recommendations output

**Documentation**
- System architecture documentation
- Performance analysis report
- Milestone progress tracking
- Project proposal and goals

**Next Steps**: Extend to true distributed cluster and full dataset scale

