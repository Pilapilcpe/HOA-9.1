from FileReaderWriter import FileReaderWriter

class TextFileReaderWriter(FileReaderWriter):
    def read(self, filepath):
        with open(filepath, "r") as file:
            data = file.read()
            print(data)
            return data

    def write(self, filepath, data):
        with open(filepath, "w") as file:
            file.write(data)
            
t = TextFileReaderWriter()
t.write("sample.txt", "Hello, this is a text file example.")
t.read("sample.txt")