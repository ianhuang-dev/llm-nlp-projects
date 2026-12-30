import requests

def getDuck():
    response = requests.get("https://random-d.uk/api/v2/random")
    response = response.json()
    print(response)


def getUselessFact():
    response = requests.get("https://uselessfacts.jsph.pl/api//v2/facts/random")
    response = response.json()
    print(response)

def getRecipe():
    response = requests.get("https://www.themealdb.com/api/json/v1/1/search.php?s=pancakes")
    response = response.json()
    print(response)

def getRandomJoke():
    response = requests.get("https://official-joke-api.appspot.com/random_joke")
    response = response.json()
    print(response)


getDuck()
getUselessFact()
getRecipe()
getRandomJoke()