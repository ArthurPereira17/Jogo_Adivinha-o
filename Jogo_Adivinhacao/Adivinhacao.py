import random

def jogo_adivinhacao():
    print("=== JOGO DE ADIVINHAÇÃO ===")
    print("Pensei em um número entre 1 e 100!")
    
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    max_tentativas = 7
    
    while tentativas < max_tentativas:
        try:
            palpite = int(input(f"\nTentativa {tentativas + 1}/{max_tentativas}. Seu palpite: "))
            tentativas += 1
            
            if palpite < numero_secreto:
                print("Muito baixo! Tente um número maior.")
            elif palpite > numero_secreto:
                print("Muito alto! Tente um número menor.")
            else:
                print(f"🎉 Parabéns! Você acertou em {tentativas} tentativas!")
                break
                
        except ValueError:
            print("Por favor, digite um número válido!")
    
    else:
        print(f"\n💀 Fim de jogo! O número era {numero_secreto}")

def main():
    while True:
        jogo_adivinhacao()
        
        jogar_novamente = input("\nDeseja jogar novamente? (s/n): ").lower()
        if jogar_novamente != 's':
            print("Obrigado por jogar!")
            break

if __name__ == "__main__":
    main()