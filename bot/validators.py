class ValidationError(Exception):
    pass

def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper().strip()
    if not symbol.isalnum():
        raise ValidationError(f"Invalid symbol: '{symbol}'. Symbol must be alphanumeric (e.g., BTCUSDT).")
    return symbol

def validate_side(side: str) -> str:
    side = side.upper().strip()
    if side not in ["BUY", "SELL"]:
        raise ValidationError(f"Invalid side: '{side}'. Must be 'BUY' or 'SELL'.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper().strip()
    if order_type not in ["MARKET", "LIMIT", "STOP_MARKET"]:
        raise ValidationError(f"Invalid order type: '{order_type}'. Must be 'MARKET', 'LIMIT', or 'STOP_MARKET'.")
    return order_type

def validate_positive_float(value: str, name: str) -> float:
    try:
        val = float(value)
        if val <= 0:
            raise ValidationError(f"Invalid {name}: '{value}'. Must be a positive number greater than 0.")
        return val
    except ValueError:
        raise ValidationError(f"Invalid {name}: '{value}'. Must be a numeric value.")
