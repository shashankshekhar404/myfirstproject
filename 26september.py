
d = {'a': 10, 'b': 20, 'c': 50, 'd': 30}
max_key=""
max_value=0
for key ,value in d.items():
    if value> max_value:
        max_value=value
        max_key= key
print(max_value)


numbers = [10, 25, 5, 40, 15]

maximum = numbers[0]

for i in numbers:
    if i > maximum:
        maximum = i

print("Maximum:", maximum)

numbers = [1, 2, 3, 5, 6]
n=6
expected=n*(n+1)//2

actual=0
for i in numbers:
    actual+=i
missing =expected-actual

print(missing)


def decorator(func):
    def wrapper():
        print("before function")
        func()
        print("after function")
    return wrapper

@decorator
def hello():
    print("hello_func")

hello()


numbers = [1, 2, 3, 4, 5]
target = 5

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
      if numbers[i] + numbers[j] == target:
        print(numbers[i], numbers[j])

print(target)



text = "aabcdccbcaaa"
freq = {}
for ch in text:
    if ch not in freq:
        freq[ch] = 1
    else:
        freq[ch] += 1
print(freq)
result = ""
for key, value in freq.items():
    result += key + str(value)

print(result)


text = "aabcdccbcaaa"

freq={}

for i in text:
    if i not in  freq:
        freq[i]=1
    else:
        freq[i]+=1

print(freq)


age = 75

print(age > 18 and age < 60)

# True




text=input("enter the word")
vo="aeiouAEIOU"
count=0
for i in text:
    if  i in vo:
        count+=1
print(count)



list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]


common=[]


for i in  list1:
    if i in list2:
        common.append(i)

print(common)



text = "hello"
reverse = ""

for i in text:
     reverse= i + reverse

print(reverse)





numbers = [1, 2, 2, 3, 3, 3, 4]
freq={}
for i in  numbers:
    if i in freq:
        freq[i]= freq[i]+ 1

    else:
        freq[i]=1

print(freq)


import string


def analyze_reviews(reviews):
    if not reviews:
        print("Average Rating: 0.0")
        print("Most Common Words: []")
        print("Month with Most Reviews: None")
        return

    total_rating = 0
    word_count = {}
    monthly_reviews = {}

    # Expanded stopwords list
    STOPWORDS = set(["the", "and", "a", "to", "of", "in", "but", "some", "is", "was", "it", "this", "that"])

    for review in reviews:
        # 1. Accumulate ratings
        total_rating += review.get("rating", 0)

        # 2. Clean text and count words (removing punctuation)
        text = review.get("review", "")
        clean_text = text.translate(str.maketrans('', '', string.punctuation)).lower()
        words = clean_text.split()

        for word in words:
            if word and word not in STOPWORDS:
                word_count[word] = word_count.get(word, 0) + 1

        # 3. Extract month from date (assuming format 'YYYY-MM-DD')
        date_str = review.get("date", "")
        if len(date_str) >= 7:
            month = date_str[5:7]  # Extracts 'MM'
            monthly_reviews[month] = monthly_reviews.get(month, 0) + 1

    # Calculate average rating
    avg_rating = total_rating / len(reviews)

    # Find most common word(s)
    if word_count:
        max_count = max(word_count.values())
        most_common_words = [word for word, count in word_count.items() if count == max_count]
    else:
        most_common_words = []

    # Map month number to month name
    month_name = {
        "01": "January", "02": "February", "03": "March", "04": "April",
        "05": "May", "06": "June", "07": "July", "08": "August",
        "09": "September", "10": "October", "11": "November", "12": "December"
    }

    if monthly_reviews:
        top_month_code = max(monthly_reviews, key=monthly_reviews.get)
        most_reviews_month = month_name.get(top_month_code, "Unknown")
    else:
        most_reviews_month = "None"

    # Print results as required
    print(f"Average Rating: {avg_rating}")
    print(f"Most Common Words: {most_common_words}")
    print(f"Month with Most Reviews: {most_reviews_month}")


# Test the function below with sample data
reviews = [
    {"id": 1, "rating": 5, "review": "The coffee was fantastic.", "date": "2023-01-15"},
    {"id": 2, "rating": 4, "review": "Great service and amazing coffee!", "date": "2023-01-20"},
    {"id": 3, "rating": 5, "review": "Fantastic coffee and wonderful atmosphere.", "date": "2023-02-10"}
]

analyze_reviews(reviews)


import re
from collections import Counter

STOPWORDS = {"the", "and", "is", "a", "to", "of", "in"}


def analyze_reviews(reviews):
    total_rating = 0
    rated = 0
    word_count = Counter()
    monthly_reviews = Counter()

    for review in reviews:
        # 1. Calculate average rating
        rating = review.get("rating")

        if rating is not None:
            total_rating += rating
            rated += 1

        # 2. Count meaningful words in reviews
        text = (review.get("review") or "").lower()
        words = re.findall(r"[a-z']+", text)

        word_count.update(
            word for word in words if word not in STOPWORDS
        )

        # 3. Count reviews by month
        date = review.get("date")

        if date:
            monthly_reviews[date[:7]] += 1

    # 4. Return the final analysis
    return {
        "average_rating": (
            round(total_rating / rated, 2) if rated else 0
        ),
        "most_common_words": word_count.most_common(5),
        "month_with_most_reviews": (
            monthly_reviews.most_common(1)[0][0]
            if monthly_reviews else None
        ),
    }


# Sample input
reviews = [
    {
        "rating": 5,
        "review": "The product is great and great quality",
        "date": "2026-01-10"
    },
    {
        "rating": 4,
        "review": "Good quality product",
        "date": "2026-01-15"
    },
    {
        "rating": 3,
        "review": "The product is good",
        "date": "2026-02-05"
    },
    {
        "rating": 5,
        "review": "Great product and excellent quality",
        "date": "2026-02-20"
    }
]

# Call the function
result = analyze_reviews(reviews)

# Print the result
print(result)














