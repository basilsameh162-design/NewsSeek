

# NewsSeek



## 1. Project Overview



NewsSeek is a news article search system that allows users to search a news dataset using text queries and retrieve the most relevant articles.



The project focuses on implementing and evaluating search algorithms, starting with a Serial Baseline and extending it with improved ranking techniques.



## 2. Team Members



| Name | GitHub Username |

|---|---|

| Basil Sameh | Not provided |

| Adham Ghazy | Not provided |

| Abdo Elattar | Not provided |

| Ahmad Elsisi | Not provided |

| Ahmad Mounir | Not provided |



## 3. Problem Statement



Searching through a large collection of news articles can be time-consuming.



NewsSeek aims to provide an efficient search system that retrieves relevant news articles based on user queries and ranks the results by relevance.



## 4. Serial Baseline



The current Serial Baseline uses the BM25 ranking algorithm to retrieve and rank news articles.



The implementation includes:



- Loading news articles from a CSV dataset.

- Tokenizing search queries and article text.

- Building separate BM25 indexes for article titles and contents.

- Combining title and content relevance scores.

- Returning the top 10 most relevant articles.

- Measuring search execution time.



## 5. Project Extension



### Phrase-Aware Ranking



Our extension improves the ranking process by considering exact phrase matches in addition to BM25 relevance scores.



The implementation includes:



- Separate BM25 indexes for titles and article contents.

- Higher weight for title matches.

- Additional ranking bonuses for exact phrase matches.

- Combining these signals into a final relevance score.



This approach aims to improve the ranking of articles that contain the exact search phrase.



## 6. Dataset



The project uses a CSV dataset containing news articles.



Dataset location:



`data/sample/news_articles.csv`



Each article includes information such as:



- Title

- Content

- Category

- Date



## 7. Technologies Used



- Python

- BM25

- rank-bm25

- Docker



## 8. Running the Serial Version



Clone the repository:



```bash

git clone <REPOSITORY_URL>

```



Navigate to the project directory:



```bash

cd NewsSeek

```



Install the required package:



```bash

pip install rank-bm25

```



Run the Serial Search Engine:



```bash

python -m src.serial.search_engine

```



## 9. Current Project Status



- [x] Serial Baseline implementation.

- [x] BM25-based search.

- [x] Phrase-Aware Ranking extension.

- [x] Search execution time measurement.

- [ ] Distributed implementation.

- [ ] Correctness testing between Serial and Distributed versions.

- [ ] Performance benchmarking.

- [ ] Speedup analysis.






