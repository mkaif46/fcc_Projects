class HashTable:
    def __init__(self):
        self.collection = {}

    def hash(self, string):
        return sum(ord(char) for char in string)

    def add(self, key, value):
        hashed_key = self.hash(key)

        if hashed_key not in self.collection:
            self.collection[hashed_key] = {}

        self.collection[hashed_key][key] = value

    def remove(self, key):
        hashed_key = self.hash(key)

        if hashed_key in self.collection and key in self.collection[hashed_key]:
            del self.collection[hashed_key][key]

            # Remove empty hash bucket
            if not self.collection[hashed_key]:
                del self.collection[hashed_key]

    def lookup(self, key):
        hashed_key = self.hash(key)

        if hashed_key in self.collection and key in self.collection[hashed_key]:
            return self.collection[hashed_key][key]

        return None
    

# table = HashTable()

# table.add("golf", "sport")
# print(table.collection)
# # {424: {'golf': 'sport'}}

# print(table.lookup("golf"))
# # sport

# table.remove("golf")
# print(table.lookup("golf"))
# # None


# collision example
# table = HashTable()

# table.add("fcc", "coding")
# table.add("cfc", "chemical")

# print(table.collection)