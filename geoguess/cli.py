import typer
from .coordinates import random_coordinate
from .geolookup import lookup_country
from .scoring import GameSession
from .matching import normalize

app = typer.Typer()

@app.command()
def play(rounds: int = 10):
    session = GameSession()
    for _ in range(rounds):
        lat, lng = random_coordinate()
        answer = lookup_country(lat, lng)
        guess = typer.prompt(f"({lat:.2f}, {lng:.2f}) — what country/water?")
        correct = normalize(guess) == normalize(answer)
        session.record(correct)
        typer.echo("Correct!" if correct else f"Incorrect. It was {answer}")
    typer.echo(f"Final: {session.correct}/{session.total}")