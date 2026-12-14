def clean_count(value) -> int:
    '''
    removes the "," and returns " " from str and returns them as int
    '''
    return int(str(value).replace(',', ''))


def label_level(avg_monthly_delays: float, q25: float, q75: float) -> str:
    '''
    returns high, medium , or low depending on amount of delays per month 
    '''
    if avg_monthly_delays >= q75:
        return 'high'
    if avg_monthly_delays <= q25:
        return 'low'
    return 'medium'