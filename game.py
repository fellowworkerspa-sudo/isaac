import random
import time

def start_game():
    print("---------------------------------------")
    print("🔥 전설의 드래곤 배틀에 오신 것을 환영합니다! 🔥")
    print("이노시티의 영웅 정윤형 개발자님, 준비되셨나요?")
    print("---------------------------------------")
    
    hp = 100
    dragon_hp = 120
    
    while hp > 0 and dragon_hp > 0:
        print(f"\n❤ 나의 체력: {hp} | 🐲 드래곤 체력: {dragon_hp}")
        print("1. 공격하기 ⚔")
        print("2. 마법 쓰기 ✨")
        print("3. 체력 회복 🍎")
        
        choice = input("어떤 행동을 하시겠습니까? (1/2/3): ")
        
        if choice == '1':
            damage = random.randint(10, 20)
            dragon_hp -= damage
            print(f"💥 얍! 드래곤에게 {damage}의 데미지를 입혔습니다!")
        elif choice == '2':
            damage = random.randint(5, 40)
            dragon_hp -= damage
            print(f"✨ 파이어볼! 드래곤에게 {damage}의 데미지를 입혔습니다!")
        elif choice == '3':
            heal = random.randint(15, 25)
            hp += heal
            print(f"🍎 맛있는 사과를 먹고 체력을 {heal}만큼 회복했습니다!")
        else:
            print("❗ 올바른 숫자를 입력해주세요!")
            continue
            
        # 드래곤의 공격
        if dragon_hp > 0:
            time.sleep(1)
            dragon_damage = random.randint(10, 25)
            hp -= dragon_damage
            print(f"🔥 드래곤이 불을 뿜었습니다! {dragon_damage}의 데미지를 입었습니다!")

    if hp > 0:
        print("\n✨ 축하합니다! 정윤형 개발자가 드래곤을 물리쳤습니다! ✨")
    else:
        print("\n💀 아쉽게 패배했습니다... 다시 도전해보세요!")

if __name__ == "__main__":
    start_game()
    