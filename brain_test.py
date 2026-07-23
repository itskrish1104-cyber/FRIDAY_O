from core.brain.cognition.brain import brain

tests = [

    "open spotify",

    "research latest ai news",

    "solve x^2 + 5x + 6",

    "build a blender addon",

    "I'm stressed because of exams",

]

for test in tests:

    print("=" * 50)

    print(brain.inspect(test))