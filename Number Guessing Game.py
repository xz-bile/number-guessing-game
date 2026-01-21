import time
import random

def get_game_difficulty():
    print('please select the difficulty level')
    print('1.Easy(10 chances)')
    print('2.Medium(5 chances)')
    print('3.Hard(3 chances)')
  
    max_number=0
    while True:   
      choice=input('enter your choice: 1,2,or 3:').strip()
      if choice=='1': 
        return 10,'Easy'
      elif choice=='2':
        return 5,'Medium'
      elif choice=='3':
        return 3,'Hard'
      else:
        print('invalid choice,enter the correct choice in 1,2,3')

def start_game():
    
    attempts_limit,difficulty_level=get_game_difficulty()

    max_number=0
    if difficulty_level=='Easy':
        max_number=100
    elif difficulty_level=='Medium':
        max_number=500
    elif difficulty_level=='Hard':
        max_number=1000

    print('\n'+'='*20)
    print('Welcome to the Number Guessing Game!')
    print(f'Guess the number between 1 and {max_number}')
    random_number=random.randint(1,max_number)

    attempts=0
    last_guess_number=1

    start_time=time.time()
    
    while attempts<attempts_limit:
      guess_number=int(input(f'enter your guess between {last_guess_number} and {max_number}: ').strip())
      attempts+=1
      
      if guess_number<1 or guess_number>max_number:
        print(f'invalid guess,enter the correct guess between 1 and {max_number}')
        continue

      
      if guess_number==random_number:
        print(f'Congrats! You guessed the number in {attempts} attempts')
        break
      elif guess_number<random_number:
        print('your guess is too low')
        last_guess_number=guess_number
      elif guess_number>random_number:
        print('your guess is too high')
        max_number=guess_number
      else:
        print(f'Sorry, you have run out of attempts. The number was {random_number}')
    
    end_time=time.time()
    print(f'一共用了{end_time-start_time}秒!!!!!')
    print('游戏结束，谢谢参与！')
    
if __name__=='__main__':
  while True:
    start_game()
    print('想要游戏继续吗?y or n ')
    choice=input().strip()
    if choice=='y':
      continue
    else:
      break
  