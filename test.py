from src.commands import CommandDispatcher

dispatcher = CommandDispatcher()

print(dispatcher.execute("close window"))

print(dispatcher.execute("yes"))