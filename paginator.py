class Paginator:
    def __init__(self,client,limit=20):
        self.limit = limit
        self.client = client
        self.offset = 0
    def currentPage(self):
        data = self.client.get_page(self.limit,self.offset)
        return data
    def nextPage(self):
        self.offset += self.limit
        self.currentPage()
    def prevPage(self):
        self.offset = max(0, self.offset-self.limit)
        self.currentPage()