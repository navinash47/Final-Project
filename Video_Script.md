# Video Script: Distributed Song Recommendation System
## COMPSCI 532 Final Project Presentation
## 4-Person Script (2-3 minutes per person)

---

## **PERSON 1: Introduction & Project Overview** (2-3 minutes)

**[0:00 - 0:30] Introduction**
"Hello everyone! Welcome to our presentation on the Distributed Song Recommendation System using Apache Spark. I'm [Name], and I'll be introducing our project today. Our team consists of Abhilasha Senapati, Avinash Nandayala, Tanvi Agarwal, and Varun Panigrahy."

**[0:30 - 1:00] Project Motivation**
"Music streaming platforms like Spotify and Apple Music process billions of user interactions daily to provide personalized recommendations. Our project addresses the challenge of building a scalable recommendation system that can handle large-scale datasets efficiently. We chose Apache Spark because it's designed for distributed data processing and provides the scalability needed for real-world recommendation systems."

**[1:00 - 1:45] Project Goals**
"Our main objectives were threefold. First, we wanted to implement a complete data pipeline that can ingest and preprocess the Million Song Dataset, which contains over 48 million user-song interactions. Second, we aimed to build and validate an ALS collaborative filtering model using Spark MLlib. And third, we set out to benchmark the performance differences between single-executor and multi-executor Spark configurations to demonstrate the benefits of distributed processing."

**[1:45 - 2:15] Dataset Overview**
"The Million Song Dataset provides a rich collection of user listening behavior. Our dataset, train_triplets.txt, contains tab-separated records with user IDs, song IDs, and play counts. After cleaning and preprocessing, we work with 48.3 million clean interactions. For our benchmarking experiments, we tested on subsets ranging from 100,000 to 1 million interactions to analyze scalability patterns."

**[2:15 - 2:45] Transition**
"Now, let me hand it over to [Next Person] who will walk you through our system architecture and data pipeline design."

---

## **PERSON 2: System Architecture & Data Pipeline** (2-3 minutes)

**[0:00 - 0:30] Architecture Introduction**
"Thank you! I'll be discussing our system architecture and data processing pipeline. Our system is built on Apache Spark 3.5.1 running on Google Colab, which allows us to simulate both single-node and multi-executor configurations."

**[0:30 - 1:15] High-Level Architecture**
"Our architecture follows a layered approach. At the top, we have the data source - the Million Song Dataset. This feeds into our Spark ingestion layer, which uses PySpark to read and parse the tab-separated data. Next comes our preprocessing pipeline, which performs critical data cleaning operations. Finally, we have the ALS model training layer, which generates personalized recommendations."

"The key advantage of this architecture is its modularity. Each layer can be optimized independently, and the entire pipeline is designed to scale horizontally when deployed on a true distributed cluster."

**[1:15 - 2:00] Data Pipeline Details**
"Our data preprocessing pipeline consists of five main steps. First, we load the raw data using Spark's CSV reader with tab separation. Second, we clean the data by dropping null values and filtering out invalid play counts. Third, we transform the play counts using log1p normalization, which converts raw counts into a more suitable rating scale. Fourth, we use Spark's StringIndexer to convert user and song IDs into numeric indices required by the ALS algorithm. Finally, we split the data into training and validation sets with a 90-10 split."

"This preprocessing is crucial because it ensures data quality and prepares the data in the format required by our machine learning model. We also cache intermediate results to improve performance during iterative operations."

**[2:00 - 2:30] Spark Configuration**
"We tested two Spark configurations. The multi-executor setup uses local asterisk, which leverages all available CPU cores for parallel processing. The single-executor configuration uses local one, restricting execution to a single core. This allows us to directly compare the benefits of parallelization."

**[2:30 - 2:45] Transition**
"Now, [Next Person] will explain our ALS model implementation and how it generates recommendations."

---

## **PERSON 3: ALS Model & Recommendations** (2-3 minutes)

**[0:00 - 0:30] ALS Introduction**
"Thanks! I'll be covering our ALS model implementation and how it generates personalized song recommendations. ALS, or Alternating Least Squares, is a collaborative filtering algorithm that's particularly well-suited for implicit feedback scenarios like music streaming."

**[0:30 - 1:15] How ALS Works**
"ALS works by factorizing the user-item interaction matrix into two lower-dimensional matrices - one representing user preferences and another representing item characteristics. The algorithm alternates between optimizing these two matrices until convergence. For our implementation, we use implicit preferences, which means we treat play counts as signals of user preference rather than explicit ratings."

"Our model uses several key hyperparameters. We set the rank to 16, meaning we use 16 latent factors to represent user and item features. The regularization parameter is 0.1 to prevent overfitting. We use an alpha value of 40.0 to scale the confidence in implicit preferences, and we limit training to 5 iterations for efficiency."

**[1:15 - 2:00] Model Training Process**
"During training, the ALS algorithm processes our preprocessed data in a distributed manner. Spark automatically partitions the data across available executors, allowing parallel computation of matrix factorizations. The model learns patterns in user listening behavior, identifying which users have similar tastes and which songs are similar to each other."

"After training, we can generate recommendations in two ways. First, we can get top-K recommendations for all users using recommendForAllUsers. Second, we can get recommendations for specific user subsets. Each recommendation includes an item ID and a confidence score, which indicates how strongly we believe the user will like that song."

**[2:00 - 2:30] Model Validation**
"We validate our model using a held-out validation set, calculating RMSE on the predicted ratings. Our validation RMSE of 1.21 on the log-normalized ratings indicates reasonable model performance. The model also handles cold start scenarios by dropping predictions for users or items not seen during training."

**[2:30 - 2:45] Transition**
"Finally, [Next Person] will present our performance benchmarking results and key insights."

---

## **PERSON 4: Performance Results & Conclusion** (2-3 minutes)

**[0:00 - 0:30] Benchmarking Introduction**
"Thank you! I'll be presenting our performance benchmarking results and the key insights we've gained from this project. Our benchmarking experiments compared single-executor and multi-executor configurations across four different dataset sizes."

**[0:30 - 1:30] Performance Results**
"Our results clearly demonstrate the benefits of parallel processing. For the multi-executor configuration, training times were 94 seconds for 100,000 interactions, 112 seconds for 300,000, and around 113 seconds for both 500,000 and 1 million interactions. In contrast, the single-executor configuration took approximately 206 seconds for 100,000 interactions and 213 seconds for larger datasets."

"This represents a roughly 2x speedup when using multiple executors. The multi-executor setup consistently outperformed the single-executor configuration across all dataset sizes. Interestingly, both configurations showed a similar pattern - training time increased from 100K to 300K interactions, then plateaued for larger datasets. This suggests that beyond a certain point, other factors like I/O or algorithm overhead become the bottleneck rather than data size."

**[1:30 - 2:15] Key Insights**
"Several important insights emerged from our analysis. First, parallelism matters significantly - using all available CPU cores provides substantial performance benefits. Second, Spark's configuration settings, particularly the number of executors and shuffle partitions, have a major impact on performance. Third, caching intermediate DataFrames is crucial for iterative algorithms like ALS, as it avoids recomputing the same data multiple times."

"We also identified limitations of our single-node Colab simulation. While local asterisk provides parallelism, it doesn't capture the network overhead, inter-node communication costs, or fault tolerance mechanisms of a true distributed cluster. However, it effectively demonstrates the benefits of parallel processing on a single machine."

**[2:15 - 2:45] Conclusion & Future Work**
"In conclusion, we successfully built a scalable recommendation system that processes millions of interactions and generates personalized recommendations. Our benchmarking demonstrates clear performance benefits from distributed processing. For future work, we plan to deploy on a true distributed cluster, extend to the full 48 million interaction dataset, and add content-based filtering capabilities."

"Thank you for your attention! We're happy to answer any questions."

---

## **Presentation Flow Summary**

**Total Duration**: ~10-12 minutes (4 people × 2.5-3 minutes each)

**Slide Progression**:
1. Person 1: Title, Overview, Dataset (Slides 1-2)
2. Person 2: Architecture, Data Pipeline (Slides 3-6)
3. Person 3: ALS Model, Recommendations (Slides 7, 11)
4. Person 4: Performance Results, Insights, Conclusion (Slides 8-10, 12-15)

**Visual Aids Needed**:
- Architecture diagrams
- Performance comparison charts
- Sample recommendation outputs
- Spark UI screenshots (if available)

**Key Talking Points Per Person**:
- Person 1: Project motivation, goals, dataset
- Person 2: System design, data pipeline, Spark config
- Person 3: ALS algorithm, model training, recommendations
- Person 4: Benchmarking results, insights, future work

---

## **Tips for Recording**

1. **Practice Timing**: Each person should practice to stay within 2-3 minutes
2. **Smooth Transitions**: Use the transition phrases provided
3. **Visual Coordination**: Coordinate slide changes with speaker transitions
4. **Clear Articulation**: Speak clearly and at a moderate pace
5. **Engagement**: Maintain eye contact with camera, use natural gestures
6. **Backup**: Have notes ready but avoid reading directly from script

---

## **Optional: Q&A Preparation**

**Potential Questions & Answers**:

**Q: Why did you choose ALS over other recommendation algorithms?**
A: ALS is well-suited for implicit feedback scenarios like music streaming, where we have play counts rather than explicit ratings. It's also highly scalable and integrates well with Spark's distributed computing framework.

**Q: How would you improve the system for production?**
A: We would deploy on a true distributed cluster, implement adaptive caching strategies, add content-based features, and fine-tune hyperparameters using cross-validation. We'd also add A/B testing capabilities and real-time recommendation serving.

**Q: What were the main challenges you faced?**
A: Managing memory constraints in Colab, optimizing Spark configurations for different dataset sizes, and understanding the trade-offs between single-node simulation and true distributed processing were our main challenges.

