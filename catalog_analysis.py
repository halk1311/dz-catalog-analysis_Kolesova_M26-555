import math

movies = [
    {"title": "The Dune Chronicles", "year": 2021, "genres": {"sci-fi", "drama"},
     "rating": 8.6, "duration_min": 155, "actors": ["T. Chalamet", "R. Ferguson", "O. Isaac"]}, # noqa: E501
    {"title": "Kitchen Stories", "year": 2019, "genres": {"comedy", "drama"},
     "rating": 7.1, "duration_min": 98, "actors": ["A. Novak", "M. Ferguson"]},
    {"title": "silent hours", "year": 2016, "genres": {"thriller", "drama"},
     "rating": 6.4, "duration_min": 112, "actors": ["J. Bloom", "K. Lee"]},
    {"title": "Comet Racers", "year": 2023, "genres": {"sci-fi", "action"},
     "rating": 5.9, "duration_min": 101, "actors": ["O. Isaac", "P. Diaz"]},
    {"title": "The Last Bakery", "year": 2014, "genres": {"comedy"},
     "rating": 7.8, "duration_min": 89, "actors": ["A. Novak", "T. Chalamet"]},
    {"title": "midnight in oslo", "year": 2020, "genres": {"thriller", "mystery"},
     "rating": 8.9, "duration_min": 124, "actors": ["K. Lee", "R. Ferguson"]},
    {"title": "Garden of Static", "year": 2022, "genres": {"drama"},
     "rating": 4.8, "duration_min": 137, "actors": ["P. Diaz", "J. Bloom"]},
    {"title": "The Quiet Algorithm", "year": 2024, "genres": {"sci-fi", "drama"},
     "rating": 9.2, "duration_min": 118, "actors": ["M. Ferguson", "O. Isaac"]},
    {"title": "Two Left Shoes", "year": 2011, "genres": {"comedy"},
     "rating": 6.0, "duration_min": 95, "actors": ["A. Novak", "K. Lee"]},
    {"title": "Red Harbor", "year": 2018, "genres": {"action", "thriller"},
     "rating": 7.3, "duration_min": 129, "actors": ["P. Diaz", "T. Chalamet"]},
] 

def average_rating(movies):
    """возвращает среднюю оценку по каталогу, округленную до одного знака"""
    all_scores = [movie["rating"] for movie in movies]
    average_score = round(sum(all_scores) / len(all_scores), 1)
    return average_score

def catalog_age_stats(movies, current_year=2026):
    """возвращает кортеж
    (самый старый фильм в годах, самый новый фильм в годах, среднее),
    где среднее округлено вверх до целого с помощью math.ceil."""
    all_ages = [current_year - movie["year"] for movie in movies]
    youngest_movie = min(all_ages)
    oldest_movie = max(all_ages)
    average_age = math.ceil(sum(all_ages) / len(all_ages))
    return (oldest_movie, youngest_movie, average_age)

def duration_in_hours(minutes):
    """переводит минуты в формат "2ч 35м" """
    hour = minutes // 60
    minute = minutes % 60
    return f"{hour}ч {minute}м"

def rating_tier(rating):
    """по оценке возвращает категорию"""
    if rating >= 7:
        rating_category = "шедевр" if rating > 9 else "хорошо"
    elif rating >= 5:
        rating_category = "средне"
    else:
        rating_category = "слабо"
    return rating_category

def decade_label(year):
    match year:
        case _ if year > 2020:
            return "новые"
        case _ if 2015 <= year <= 2020:
            return "недавние"
        case _:
            return "старые"

# for m in movies:
#     if 'comedy' in m['genres']:
#         continue
#     print(m['title'])

# i = 0
# while i < len(movies):
#     if movies[i]['rating'] > 9.0:
#         print(movies[i]['title'])
#         break
#     else:
#         i += 1
# else:
#     print("Шедевров не найдено")

def count_long_movies(movies, threshold=120):
    num_long_movies = 0
    for m in movies:
        if m['duration_min'] > threshold:
            num_long_movies += 1
    return num_long_movies

# этап 4
def normalize_title(title):
    words = title.split()
    final_words = []
    for word in words:
        final_words.append(word[0].upper() + word[1:])
    final_title = ' '.join(final_words)
    return final_title

def make_slug(title):
    title_low = title.lower()
    slug = title_low.replace(' ', '-')
    slug = title_low.replace(' ', '-')
    return slug

def format_report_line(movie):
    length_in_h = duration_in_hours(movie['duration_min'])
    normalysed_title = normalize_title(movie['title'])
    genres = ', '.join(sorted(movie['genres']))
    return f'"{normalysed_title}" ({movie['year']}) — {movie['rating']}/10, {length_in_h}, жанры: {genres}' # noqa: E501

def titles_sorted_by_rating(movies):
    """возвращает список названий фильмов, отсортированных по убыванию рейтинга"""
    top_rating = sorted(movies, key=lambda m: m['rating'], reverse=True)
    top_rating_titles = [m['title'] for m in top_rating]
    return top_rating_titles

def top_n_by_rating(movies, n=3):
    """возвращаюет список из n кортежей (title, rating) — топ по рейтингу."""
    top_rating = sorted(movies, key=lambda m: m['rating'], reverse=True)
    top_rating_titles_rating = [(m['title'], m['rating']) for m in top_rating]
    return top_rating_titles_rating[:n]

def count_by_genre(movies):
    """возвращаюет словарь {жанр: количество фильмов}"""
    counts = {}
    for m in movies:
        for genre in m['genres']:
            counts[genre] = counts.get(genre, 0) + 1
    return counts

def actor_filmography(movies):
    """возвращает словарь {актёр: [названия фильмов]}."""
    filmography = {}
    for m in movies:
        for actor in m['actors']:
            titles = filmography.get(actor, [])
            titles.append(m['title'])
            filmography[actor] = titles
    return filmography

# avg = average_rating(movies)
# above_average = {m['title']: m['rating'] for m in movies if m['rating'] > avg}

# этап 7

def all_genres(movies):
    """возвращает множество всех уникальных жанров"""
    genres = set()
    for m in movies:
        genres |= set(m['genres'])
    return genres

def common_actors(movie1, movie2):
    """возвращает множество актеров, снимавшихся в обоих фильмах"""
    return set(movie1['actors']) & set(movie2['actors'])

def genres_only_in_one(movies_a, movies_b):
    """возвращает жанры, которые есть в movies_a, но нет в movies_b"""
    return all_genres(movies_a) - all_genres(movies_b)

def iter_high_rated(movies, min_rating=8.0):
    """Лениво отдаёт фильмы с рейтингом не ниже min_rating."""
    for m in movies:
        if m['rating'] >= min_rating:
            yield m

# for movie in iter_high_rated(movies):
#     print(format_report_line(movie))

# total_minutes = sum(m['duration_min'] for m in movies if m['rating'] > 7)
# print(total_minutes)

def build_report(movies):
    """объединяет результаты всех предыдущих этапов в единый консольный отчет:
    общую статистику, топ-3 фильма, количество фильмов по каждому жанру и
    полный список уникальных жанров каталога."""
    average_movie_age = catalog_age_stats(movies)[2]

    top_movies = top_n_by_rating(movies, n=3)
    top_movies_info_list = []
    for title, _ in top_movies:
        for movie in movies:
            if title == movie['title']:
                top_movies_info_list.append(format_report_line(movie))
    top_movies_info = '\n'.join(top_movies_info_list)

    all_genres_num_dict = count_by_genre(movies)
    all_genres_num = all_genres_num_dict.items()
    all_genres_num_sorted = sorted(all_genres_num, key=lambda item: item[1], reverse=True) # noqa: E501
    all_genres_num_sorted_formatted = '\n'.join(f'{genre}: {count}' for genre, count in all_genres_num_sorted) # noqa: E501

    all_genres_formatted = ', '.join(list(all_genres(movies)))

    final_report = f"""ОТЧЕТ ПО КАТАЛОГУ
Средний рейтинг: {average_rating(movies)}
Средний возраст фильмов: {average_movie_age}

Топ-3 фильма:
{top_movies_info}

Фильмов по жанрам:
{all_genres_num_sorted_formatted}

Все жанры каталога: {all_genres_formatted}"""
    return final_report

if __name__ == "__main__":
    print(build_report(movies))