import pandas as pd
import os

def generate_sample_data():
    data_dir = 'data'
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)

    # movies.csv
    movies_data = {
        'id': [19995, 285, 206647, 49026, 49529, 767, 135397, 671, 24428],
        'title': ['Avatar', "Pirates of the Caribbean: At World's End", 'Spectre', 'The Dark Knight Rises', 'John Carter', 'Harry Potter and the Half-Blood Prince', 'Jurassic World', 'Harry Potter and the Sorcerer\'s Stone', 'The Avengers'],
        'overview': [
            'In the 22nd century, a paraplegic Marine is dispatched to the moon Pandora on a unique mission, but becomes torn between following orders and protecting an alien civilization.',
            'Captain Barbossa, long believed to be dead, has come back to life and is headed to the edge of the Earth with Will Turner and Elizabeth Swann. But nothing is quite as it seems.',
            'A cryptic message from Bond’s past sends him on a trail to uncover a sinister organization. While M battles political forces to keep the secret service alive, Bond peels back the layers of deceit to reveal the terrible truth behind SPECTRE.',
            'Following the death of District Attorney Harvey Dent, Batman assumes responsibility for Dent\'s crimes to protect the late attorney\'s reputation and is subsequently hunted by the Gotham City Police Department.',
            'John Carter is a war-weary, former military captain who\'s inexplicably transported to the mysterious and exotic planet of Barsoom (Mars) and reluctantly becomes embroiled in an epic conflict.',
            'As Harry Potter begins his sixth year at Hogwarts, he discovers an old book marked as "the property of the Half-Blood Prince" and begins to learn more about Lord Voldemort\'s dark past.',
            'Twenty-two years after the events of Jurassic Park, Isla Nublar now features a fully functioning dinosaur theme park, Jurassic World, as originally envisioned by John Hammond.',
            'Harry Potter, a boy who learns on his eleventh birthday that he is the orphaned son of two powerful wizards and possesses unique magical powers of his own.',
            'When an unexpected enemy emerges and threatens global safety and security, Nick Fury, director of the international peacekeeping agency known as S.H.I.E.L.D., finds himself in need of a team to pull the world back from the brink of disaster.'
        ],
        'genres': [
            '[{"id": 28, "name": "Action"}, {"id": 12, "name": "Adventure"}, {"id": 14, "name": "Fantasy"}, {"id": 878, "name": "Science Fiction"}]',
            '[{"id": 12, "name": "Adventure"}, {"id": 14, "name": "Fantasy"}, {"id": 28, "name": "Action"}]',
            '[{"id": 28, "name": "Action"}, {"id": 12, "name": "Adventure"}, {"id": 80, "name": "Crime"}]',
            '[{"id": 28, "name": "Action"}, {"id": 80, "name": "Crime"}, {"id": 18, "name": "Drama"}, {"id": 53, "name": "Thriller"}]',
            '[{"id": 28, "name": "Action"}, {"id": 12, "name": "Adventure"}, {"id": 878, "name": "Science Fiction"}]',
            '[{"id": 12, "name": "Adventure"}, {"id": 14, "name": "Fantasy"}, {"id": 10751, "name": "Family"}]',
            '[{"id": 28, "name": "Action"}, {"id": 12, "name": "Adventure"}, {"id": 878, "name": "Science Fiction"}, {"id": 53, "name": "Thriller"}]',
            '[{"id": 12, "name": "Adventure"}, {"id": 14, "name": "Fantasy"}, {"id": 10751, "name": "Family"}]',
            '[{"id": 878, "name": "Science Fiction"}, {"id": 28, "name": "Action"}, {"id": 12, "name": "Adventure"}]'
        ]
    }
    pd.DataFrame(movies_data).to_csv(os.path.join(data_dir, 'movies.csv'), index=False)

    # credits.csv
    credits_data = {
        'movie_id': [19995, 285, 206647, 49026, 49529, 767, 135397, 671, 24428],
        'cast': [
            '[{"cast_id": 242, "character": "Jake Sully", "credit_id": "5602a8a7c3a3685532001c9a", "gender": 2, "id": 65731, "name": "Sam Worthington", "order": 0}]',
            '[{"cast_id": 4, "character": "Captain Jack Sparrow", "credit_id": "52fe4232c3a36847f800b50d", "gender": 2, "id": 85, "name": "Johnny Depp", "order": 0}]',
            '[{"cast_id": 1, "character": "James Bond", "credit_id": "52fe4d22c3a368484e1d8d83", "gender": 2, "id": 8784, "name": "Daniel Craig", "order": 0}]',
            '[{"cast_id": 2, "character": "Bruce Wayne / Batman", "credit_id": "52fe4781c3a36847f8139869", "gender": 2, "id": 3894, "name": "Christian Bale", "order": 0}]',
            '[{"cast_id": 5, "character": "John Carter", "credit_id": "52fe479ac3a36847f813e101", "gender": 2, "id": 60900, "name": "Taylor Kitsch", "order": 0}]',
            '[{"cast_id": 3, "character": "Harry Potter", "credit_id": "52fe4583c3a36847f80ce27d", "gender": 2, "id": 10980, "name": "Daniel Radcliffe", "order": 0}]',
            '[{"cast_id": 10, "character": "Owen", "credit_id": "52fe4bbdc3a368484e195f2b", "gender": 2, "id": 73457, "name": "Chris Pratt", "order": 0}]',
            '[{"cast_id": 3, "character": "Harry Potter", "credit_id": "52fe4267c3a36847f801be91", "gender": 2, "id": 10980, "name": "Daniel Radcliffe", "order": 0}]',
            '[{"cast_id": 1, "character": "Tony Stark / Iron Man", "credit_id": "52fe4495c3a36847f809e1d3", "gender": 2, "id": 3223, "name": "Robert Downey Jr.", "order": 0}]'
        ],
        'crew': [
            '[{"credit_id": "52fe48009251416c750aca23", "department": "Directing", "gender": 2, "id": 2710, "job": "Director", "name": "James Cameron"}]',
            '[{"credit_id": "52fe4232c3a36847f800b579", "department": "Directing", "gender": 2, "id": 1704, "job": "Director", "name": "Gore Verbinski"}]',
            '[{"credit_id": "52fe4d22c3a368484e1d8d77", "department": "Directing", "gender": 2, "id": 39, "job": "Director", "name": "Sam Mendes"}]',
            '[{"credit_id": "52fe4781c3a36847f81398c3", "department": "Directing", "gender": 2, "id": 525, "job": "Director", "name": "Christopher Nolan"}]',
            '[{"credit_id": "52fe479ac3a36847f813e13d", "department": "Directing", "gender": 2, "id": 7, "job": "Director", "name": "Andrew Stanton"}]',
            '[{"credit_id": "52fe4583c3a36847f80ce27d", "department": "Directing", "gender": 2, "id": 242, "job": "Director", "name": "David Yates"}]',
            '[{"credit_id": "52fe4bbdc3a368484e195f2b", "department": "Directing", "gender": 2, "id": 1032, "job": "Director", "name": "Colin Trevorrow"}]',
            '[{"credit_id": "52fe4267c3a36847f801be91", "department": "Directing", "gender": 2, "id": 10965, "job": "Director", "name": "Chris Columbus"}]',
            '[{"credit_id": "52fe4495c3a36847f809e1d3", "department": "Directing", "gender": 2, "id": 1920, "job": "Director", "name": "Joss Whedon"}]'
        ]
    }
    pd.DataFrame(credits_data).to_csv(os.path.join(data_dir, 'credits.csv'), index=False)

    # keywords.csv
    keywords_data = {
        'id': [19995, 285, 206647, 49026, 49529, 767, 135397, 671, 24428],
        'keywords': [
            '[{"id": 1463, "name": "culture clash"}, {"id": 2964, "name": "future"}, {"id": 3386, "name": "space war"}]',
            '[{"id": 270, "name": "ocean"}, {"id": 726, "name": "drug abuse"}, {"id": 911, "name": "exotic island"}]',
            '[{"id": 470, "name": "spy"}, {"id": 818, "name": "based on novel"}, {"id": 4289, "name": "secret agent"}]',
            '[{"id": 849, "name": "dc comics"}, {"id": 853, "name": "crime fighter"}, {"id": 949, "name": "terrorist attack"}]',
            '[{"id": 818, "name": "based on novel"}, {"id": 839, "name": "mars"}, {"id": 1456, "name": "medallion"}]',
            '[{"id": 616, "name": "witch"}, {"id": 2343, "name": "magic"}, {"id": 3872, "name": "half-blood"}]',
            '[{"id": 1299, "name": "monster"}, {"id": 1718, "name": "dna"}, {"id": 1821, "name": "tyrannosaurus rex"}]',
            '[{"id": 616, "name": "witch"}, {"id": 2343, "name": "magic"}, {"id": 2344, "name": "wizard"}]',
            '[{"id": 242, "name": "new york"}, {"id": 5539, "name": "shield"}, {"id": 9715, "name": "superhero"}]'
        ]
    }
    pd.DataFrame(keywords_data).to_csv(os.path.join(data_dir, 'keywords.csv'), index=False)

    # ratings.csv
    ratings_data = {
        'userId': [1, 1, 1, 2, 2, 3, 3, 4, 4],
        'movieId': [19995, 285, 767, 19995, 24428, 49026, 135397, 206647, 671],
        'rating': [5.0, 4.0, 4.5, 4.0, 5.0, 3.5, 4.0, 5.0, 4.5]
    }
    pd.DataFrame(ratings_data).to_csv(os.path.join(data_dir, 'ratings.csv'), index=False)


if __name__ == '__main__':
    generate_sample_data()
