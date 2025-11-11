#!/usr/bin/env python3
"""
jokes api logic

@author:
@version: 2025.11
"""

import pathlib
import random
import tomllib

from functools import cache

import pyjokes
from pyjokes.exc import CategoryNotFoundError, LanguageNotFoundError

from .models import Joke


class Joker:
    """
    A layer to retrieve jokes from the pyjokes package

    :raises ValueError: the dataset has not been initialized
    :raises ValueError: the language is invalid
    :raises ValueError: the category is invalid
    :raises ValueError: the joke id is invalid
    :raises ValueError: requested number of jokes is below 0
    """
    
    @classmethod
    def init_dataset(cls):
        """
        Initialize the dataset

        Load jokes from the `pyjokes` package into a list of jokes
        """
        # TODO: Implement this method
        config_path = pathlib.Path(__file__).parent.parent / "config.toml"
        with open(config_path, "rb") as f:
            config = tomllib.load(f)
            cls.supported_languages = config["LANGUAGES"]
        
        cls._dataset = []

        for lang in cls.supported_languages:
            try:
                for cat in ["neutral", "chuck"]:
                    jokes = pyjokes.get_jokes(language=lang, category=cat)
                    for j in jokes:
                        cls._dataset.append(Joke(
                            lang,
                            cat,
                            j,
                        ))
            except:
                continue
        print(cls._dataset[0].text)
        return cls._dataset

    @classmethod
    def get_jokes(cls, language: str = "any", category: str = "any", number: int = 0) -> list[Joke]:
        """Get all jokes in the specified language/category combination

        :param language: language of the joke
        :param category: category of the joke
        :param number: number of jokes to return, 0 to return all
        """
        # TODO: Implement this method
        
        CATEGORY = ['any','chuck','neutral']
        if number == 0:
            number = len(cls._dataset)
        if not hasattr(cls, "_dataset"):
            raise ValueError("Dataset not initialized")
        if category not in CATEGORY:
            raise ValueError(f"Category {category} does not exist")
        if language not in cls.supported_languages:
            raise ValueError(f"Language {language} does not exist")
        if number < 0:
            raise ValueError("Number of jokes requested cannot be negative")

        filtered_jokes = [joke for joke in cls._dataset if (language == "any" or joke.language == language) and (category == "any" or joke.category == category)][:number]
        return filtered_jokes
    
        

        

    @classmethod
    def get_the_joke(cls, joke_id: int) -> Joke:
        """Get a specific joke by id

        :param joke_id: joke id
        """
        # TODO: Implement this method
        if not hasattr(cls, "_dataset"):
            raise ValueError("Dataset not initialized")
        
        if joke_id < 0 or joke_id >= len(cls._dataset):
            raise ValueError(f"Joke {joke_id} not found, try an id between 0 and {len(cls._dataset)-1}")
        return cls._dataset[joke_id]
        
