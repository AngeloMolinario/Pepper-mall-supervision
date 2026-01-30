#!/usr/bin/python3


class BotMemory:

    def __init__(self, max_memory=4):
        self._mem = []
        self._size = max_memory

    def append(self, data):
        if len(self._mem) == self._size:
            self._mem = self._mem[1:]
            #self._mem[:-2] = self._mem[1:-1]
            #self._mem.remove(self._mem[-1])
        
        self._mem.append(data)
    
    def getMemoryAsStr(self):
        string = "Cronologia domande:\n"
        for item in self._mem:
            string+=item
            
        return string
    def clear(self):
        self._mem.clear()
