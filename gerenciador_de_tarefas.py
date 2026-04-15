def menu():
    print('='*50)
    print('MENU DE OPÇÕES:')
    print('='*50)
    print('1 - Adiciona a tarefa')
    print('2 - Remover alguma tarefa')
    print('3 - Ver tarefas')
    print('4 - Salvar tarefas')
    print('5 - Sair')
    print('='*50)

def listar():
    try:
        with open("tarefas.txt", "r") as arquivo:
            linhas = [l for l in arquivo.read().splitlines() if l.strip()]
            if linhas:
                for i, t in enumerate(linhas):
                    print(f"{i+1}. {t}")
            else:
                print("Nenhuma tarefa cadastrada!")
    except FileNotFoundError:
        print("Nenhuma tarefa cadastrada ainda!")

while True:
    menu()
    escolha = input('Escolha uma das opções acima: ')

    if escolha == '1':
        nova_tarefa = input('Escreva a tarefa a ser adicionada na lista: ')
        with open('tarefas.txt', 'a') as f:
            f.write(nova_tarefa + '\n')
        listar()

    elif escolha == '2':
        listar()
        try:
            del_tarefa = int(input('Qual tarefa você quer remover? '))
            with open('tarefas.txt', 'r') as f:
                linhas = f.readlines()
                del_index = del_tarefa - 1
                if 0 <= del_index < len(linhas):
                    linhas.pop(del_index)
                with open('tarefas.txt', 'w') as f:
                    f.writelines(linhas)
        
        except ValueError as e:
            print('Apenas números!!')

    elif escolha == '3':
        listar()

    elif escolha == '4':
        print('Suas tarefas já estão salvas automaticamente!')    

    elif escolha == '5':
        break

    else: 
        print('Escolha uma opção válida!')
