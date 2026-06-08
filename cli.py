import os
import sys
import argparse
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_positive_float, ValidationError
from bot.logging_config import logger

console = Console()

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot CLI")
    parser.add_argument("--symbol", type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, help="Order side (BUY or SELL)")
    parser.add_argument("--type", type=str, required=True, help="Order type (MARKET, LIMIT, or STOP_MARKET)")
    parser.add_argument("--quantity", type=str, required=True, help="Quantity to trade")
    parser.add_argument("--price", type=str, help="Price for LIMIT orders")
    parser.add_argument("--stop-price", type=str, help="Stop price for STOP_MARKET orders")

    args = parser.parse_args()

    try:
        
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_positive_float(args.quantity, "quantity")
        
        price = None
        if order_type == "LIMIT":
            if not args.price:
                raise ValidationError("--price is required for LIMIT orders.")
            price = validate_positive_float(args.price, "price")

        stop_price = None
        if order_type == "STOP_MARKET":
            if not args.stop_price:
                raise ValidationError("--stop-price is required for STOP_MARKET orders.")
            stop_price = validate_positive_float(args.stop_price, "stop-price")

        
        table = Table(title="Order Summary", show_header=True, header_style="bold magenta")
        table.add_column("Parameter", style="cyan")
        table.add_column("Value", style="green")
        table.add_row("Symbol", symbol)
        table.add_row("Side", side)
        table.add_row("Type", order_type)
        table.add_row("Quantity", str(quantity))
        if price:
            table.add_row("Price", str(price))
        if stop_price:
            table.add_row("Stop Price", str(stop_price))
            
        console.print(table)
       
        api_key = os.environ.get("BINANCE_TESTNET_API_KEY")
        api_secret = os.environ.get("BINANCE_TESTNET_API_SECRET")
        
        if not api_key or not api_secret:
            console.print("[bold red]Error: API credentials not found.[/bold red]")
            console.print("Please set [bold yellow]BINANCE_TESTNET_API_KEY[/bold yellow] and [bold yellow]BINANCE_TESTNET_API_SECRET[/bold yellow] environment variables.")
            sys.exit(1)
            
        client = BinanceFuturesClient(api_key, api_secret)
        
        with console.status(f"[bold green]Placing {order_type} order...", spinner="dots"):
            response = place_order(client, symbol, side, order_type, quantity, price, stop_price)
            
        order_id = response.get('orderId') or response.get('algoId')
        status = response.get('status') or response.get('algoStatus')
        executed_qty = response.get('executedQty', '0.0')

        success_msg = f"[bold green]Order placed successfully![/bold green]\n\n" \
                      f"Order ID: [bold]{order_id}[/bold]\n" \
                      f"Status: [bold]{status}[/bold]\n" \
                      f"Executed Qty: {executed_qty}"
                      
        console.print(Panel.fit(success_msg, title="Success", border_style="green"))

    except ValidationError as e:
        console.print(f"[bold red]Validation Error:[/bold red] {e}")
        logger.warning(f"Validation Error: {e}")
        sys.exit(1)
    except Exception as e:
        console.print(f"\n[bold red]Execution Error:[/bold red] {e}")
        logger.error(f"Execution Error: {e}", exc_info=True)
        console.print("\n[dim]Please check the trading_bot.log file for more details.[/dim]")
        sys.exit(1)

if __name__ == "__main__":
    main()
