import typer
from .coordinates import random_coordinate

app = typer.Typer()

@app.command()
def play(rounds: int = 10):
    for _ in range(rounds):
        lat, long = random_coordinate()