from http.client import PARTIAL_CONTENT


class Artpiece:
    def __init__(self, title, artist, price):
        self._title = title
        self._artist = artist
        self._price = price

    def price(self):
        return self._price
    
    def increase_price(self, amount):
        if amount > 0:
            self._price += amount

    def __str__(self):
        return (f"Title: {self._title}\n"
                f"Artist: {self._artist}\n"
                f"Price: {self._price}")


class Exhibition:
    def __init__(self, name, start_date, end_date):
        self._name = name
        self._start_date = start_date
        self._end_date = end_date
        self._num_art = []

    def add_art(self, art_piece):
        self._num_art.append(art_piece)

    def remove_art(self, art_piece):
        if art_piece in self._num_art:
            self._num_art.remove(art_piece)

    def total_value(self):
        total = 0
        for art in self._num_art:
            total += art.price()
        return total

    def __str__(self):
        output = (
            f"Exhibition: {self._name}\n"
            f"Start date is {self._start_date}\n"
            f"End date is {self._end_date}\n"
            f"Total value: {self.total_value()}"
        )
        return output

class Gallery:
    def __init__(self, galName):
        self._galName = galName
        self._exhib_list = []

    def host_exhib(self, exhibtion):
        self._exhib_list.append(exhibtion)

    def __str__(self):
        output = f"Gallery: {self._galName}"
        for exhibs in self._exhib_list:
            output += f"{exhibs}\n"
        return output

############TESTING############

def test_art_piece():   
    artwork = Artpiece("Monalisa", "Cameron. C", 160)
    print(artwork)


def test_exhibition():
    exhib = Exhibition("Building", "12th Jan", "29th Jan")
    art1 = Artpiece("Monalisa", "Stevie Williams", 200)
    art2 = Artpiece("Caves", "John Smith", 250)

    exhib.add_art(art1)
    exhib.add_art(art2)
    

    exhib.remove_art(art1)
    return exhib 


def test_gallery():
    gallery = Gallery("The National Gallery\n")
    exhib = test_exhibition()

    gallery.host_exhib(exhib)
    print(gallery)

test_gallery()