import click
from rich.console import Console


from cli import CLI

app = CLI()
console = Console()

@click.group()
def cli():
    pass


@cli.command()
@click.option("--coin_id", default="bitcoin")
@click.option("--currency", default="usd")
def price(coin_id, currency):
    result = app.get_price(coin_id, currency)
    click.echo(f"{coin_id}: ${result}")


@cli.command()
@click.option("--coin", required=True, help="Coin ID (e.g., btc)")
@click.option("--amount", type=float, required=True, help="Amount of coins")
@click.option("--price", type=float, default=None, help="Price per coin (uses current if not provided)")
@click.option("--currency", default="usd", help="Currency (default: usd)")
@click.option("--sell", is_flag=True, help="Mark as sell transaction")
def add(coin, amount, price, currency, sell):
    """Add buy/sell transaction"""
    used_price = app.add_investment(coin, amount, price, currency, sell)

    action = "Sold" if sell else "Bought"

    if price is None:
        console.print(f"No price provided for {coin} - will be using the current market price")

    console.print(
        f"✓ {action} {amount} {coin} at {used_price:.2f} {currency.upper()}",
        style="green"
    )

if __name__ == "__main__":
    cli()
