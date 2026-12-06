print("Hello, GitHub!")

moves = ["warm up", "step", "spin"]

for move in moves:
    print("Practice:", move)
    
    users = ["mohadese", "ali", "sara"]

for user in users:
    if user=="mohadese":
       print(f"Welcome {user}! Full access granted.")
    else:
        print(f"Hello {user}! You are logged in as a guest.")

class User:
    def __init__(self, username, role):
       self.username = username
       self.role = role

user1 = User("mohadese", "admin")
user2 = User("ali", "guest")

print(f"User: {user1.username} | Role:{user1.role}")
print(f"User: {user2.username} | Role: {user2.role}")

class DanceSession:

  def __init__(self, style, duration_min): 
     self.style = style
     self.duration_min = duration_min

  def summary(self):
    return f"Style: {self.style} ({self.duration_min} min)"


class SoloRoutine(DanceSession):

  def __init__(self, style, duration_min, bpm):
     super() .__init__(style, duration_min)
     self.bpm = bpm

  def tempo_info(self):
    return f"Tempo: {self.bpm} BPM"

session1 = SoloRoutine("Hip_Hop", 15, 105)
print(session1.summary())
print(session1.tempo_info())

class DanceMove:
     def perform(self) -> str:
         return "performing a basics step"

class SpinMove(DanceMove):
       def perform(self) -> str:
           return "spinning cleanly on the beat"

class JumpMove(DanceMove):
      def perform(self) -> str:
          return "Jumping high on the drop"

moves = [DanceMove(), SpinMove(),JumpMove()]

for move in moves:
    print(move.perform())

class DanceMusic:
     def __init__(self, volume=50):
         self.__volume = 50
         self.volume = volume 
       
     @property
     def volume(self):
         return self.__volume 
       
     @volume.setter
     def volume(self, v):
         self.__volume = min(100, max(0, v))
m = DanceMusic(140)
print(m.volume)

from abc import ABC, abstractmethod

class DanceMove(ABC):
     @abstractmethod
     def perform(self) -> str: ...

class Spin(DanceMove):
      def perform(self) -> str: return "Spinning 360"

print(Spin().perform())
