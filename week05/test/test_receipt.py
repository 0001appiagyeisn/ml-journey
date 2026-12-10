from receipt import line

def test_line():
    assert line("jollof",25) == "jollof: GH₵ 25.00"
    assert line("kelewele",7.5) == "kelewele: GH₵ 7.50"