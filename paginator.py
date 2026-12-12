from math import ceil


class Paginator:
    def __init__(self, client, limit=20):
        self.client = client
        self.limit = limit
        self.offset = 0
        self._total = None

    @property
    def total(self):
        if self._total is None:
            self._total = self.client.getPage(offset=0, limit=1)["count"]
        return self._total

    @property
    def max_page(self):
        return ceil(self.total / self.limit)

    @property
    def current_page(self):
        return self.offset // self.limit + 1

    def current(self):
        """The data for the page the paginator is on."""
        return self.client.getPage(offset=self.offset, limit=self.limit)

    def nextPage(self):
        if self.offset + self.limit >= self.total:
            self.offset = self.limit * (self.max_page - 1)
            return False
        self.offset += self.limit
        return True

    def prevPage(self):
        if self.offset - self.limit < 0:
            self.offset = 0
            return False
        self.offset -= self.limit
        return True

    def goToPage(self, page):
        if not 1 <= page <= self.max_page:
            return False
        self.offset = self.limit * (page - 1)
        return True