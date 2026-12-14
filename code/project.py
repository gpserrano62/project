def clean_delay_count(value) -> int:
    '''
    takes the "," and "" out of an int value and returns it 
    '''
    return int(str(value).replace(',', ''))


def classify_delay_level(avg_monthly_delays: float, q25: float, q75: float) -> str:
    '''
    returns high, medium, or low as a result to the amount of delays per month 
    '''
    if avg_monthly_delays >= q75:
        return 'high'
    if avg_monthly_delays <= q25:
        return 'low'
    return 'medium'
