from currency_converter import converter, get_exchange_rate
from currency_converter.exchange_rates import exchange_rates
amount =400
from_currency = 'USD'
to_currency = 'EUR'

converted_amount = converter(amount, from_currency, to_currency, exchange_rates)
exchange_rate = get_exchange_rate(from_currency, to_currency, exchange_rates)

print(converted_amount)