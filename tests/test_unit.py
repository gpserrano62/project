from clean_and_level import clean_count, label_level

def test_clean_count():
    assert clean_count('17') == 17
    assert clean_count('1,836') == 1836

def test_label_level():
    assert label_level(900, 100, 500) == 'high'
    assert label_level(300, 100, 500) == 'medium'
    assert label_level(50, 100, 500) == 'low' 
