from clases.herencia1.particular import Particular

def main():
    micoche = Particular("123-GTO","Versa",1000,"123-a")

    print(micoche)
    micoche.encender()
    micoche.acelerar()
    micoche.frenar()
    micoche.pasear()
    micoche.iralsuper()

if __name__ == '__main__':
    main()