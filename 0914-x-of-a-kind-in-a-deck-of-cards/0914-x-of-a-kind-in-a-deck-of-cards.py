class Solution:
    def hasGroupsSizeX(self, deck: list[int]) -> bool:

        if len(deck) < 2:
            return False

        cards = {}

        for card in deck:
            cards[card] = cards.get(card, 0) + 1

        for x in range(2, len(deck) + 1):

            if len(deck) % x != 0:
                continue

            valid = True

            for count in cards.values():
                if count % x != 0:
                    valid = False
                    break

            if valid:
                return True

        return False