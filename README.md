# IMDb Data for Netflix Shows and Movies

This dataset shows IMDb information for movies and television shows released between 1953 and 2022 that have been on Netflix. 

## Data Dictionary

| Column | Data type | Description | Example |
|---|---|---|---|
| title | Text (string) | Name of the movie or TV show | Taxi Driver |
| type | Text (category) | Whether the title is a movie or a TV show (`MOVIE` or `SHOW`) | MOVIE |
| description | Text (string) | Short plot synopsis | A mentally unstable Vietnam War veteran works as a night-time taxi driver... |
| release_year | Integer | Year the title was first released | 1976 |
| age_certification | Text (category) | Age rating given to the title (e.g. PG, PG-13, R) | R |
| runtime | Integer | Length in minutes (per episode for TV shows) | 113 |
| imdb_score | Decimal (float) | Average IMDb user rating, out of 10 | 8.3 |
| imdb_votes | Decimal (float) | Number of IMDb users who rated the title | 795222 |


## Analytical Questions

1. Do movies and shows released more recently receive lower scores?
- Hypothesis: Recent releases tend to have lower IMDb scores than older titles.
- Analysis: There is a very weak negative correlation (-0.103) between release year and IMDb score. This suggests more recent titles tend to receive slightly lower votes on average. However, the dataset contains substantially more recent titles, meaning there is greater variation in scores among recent releases.

![alt text](image.png)



2. Are shows rated higher than movies?
- Hypothesis: TV shows have higher ratings than movies.
- Analysis: TV shows do tend to have a higher average rating than movies. This may be because viewers spend more time engaging with TV shows over multiple episodes or seasons, potentially leading to stronger audience investment and more favourable ratings. 

![alt text](image-1.png)

3. Do more ratings mean higher IMDb scores?
- Hypothesis: Titles with a higher number of ratings receive higher overall scores.
- Analysis: Titles with more ratings receive much higher scores. This may be because higher quality titles attract more viewers, therefore more votes in general.

![alt text](image-2.png)

4. Does age certification affect IMDb scores?
- Hypothesis: An older age verification equates to higher IMDb scores.
- Analysis: Regarding movies, the results show only minor differences in IMDb scores across age certifications. PG-13 movies are rated the highest, while PG rated movies are rated the lowest. However, this is marginal as there is only a difference of 0.23 between the two.
Regarding TV shows, higher age certifications lead to higher IMDb scores, with TV-14 receiving the highest IMDb scores, followed by TV-MA. This may be because higher age certifications draw in more adults rather than children, with adults being more likely to rate TV shows on IMDb.

![alt text](image-3.png)

![alt text](image-4.png)


5. Are movies with longer runtimes rated higher?
- Hypothesis: Longer movies receive higher ratings.
- Analysis: Longer movies receive higher IMDb scores than medium and short movies. Medium receives the lowest scores, possibly because there are far more films of this length so there is a higher variation in scores.

![alt text](image-5.png)

## ML Model Results

To test whether a title's IMDb score could be predicted from its basic characteristics, I trained a machine learning model (Random Forest) using three features: release year, runtime and number of IMDb votes. The model's performance was evaluated using Mean Absolute Error (MAE) and the R² score, and feature importance was used to see which factors had the most influence on its predictions. 

The Mean Absolute Error had a score of 0.78, meaning the model's predictions were on average 0.78 IMDb rating points away from the actual score.

The R2 score is 0.17, meaning the model explained approximately 17% of the variation of IMDb scores. 

The number of votes a title received has the highest importance in determining a particular title's rating, followed by runtime then release year.

The model did not demonstrate strong predictive capabilites, suggesting that release year, runtime and IMDb vote count alone are not enough to accurately predict IMDb scores. This indicates that there are other factors, such as genre, director, cast, and audience preferences that may play a more significant role in determining a title's rating. 

## RAG Chatbot

To make insights from the dataset easier to explore, I build a RAG chatbot using StreamLit. The chatbot draws from a set of written summaries of key findings, such as average scores, release years and the relationship between votes and ratings. 

![alt text](<Screenshot 2026-11-26 at 15.43.51.png>)