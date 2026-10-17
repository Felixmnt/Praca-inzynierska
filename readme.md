

### Założenia programu:
#### (minimalne)
- implmenetacja stabilnego algorytmu fdtd dla symulacji fal oraz jego walidacja
- w wstępnej wersji „ładowanie” gotowych funkcji przekroju dla poszcególnych głosek
- możliwość wizualizaji funkcji transferu oraz spektografów
- podstawowe ui(command line prawdopodbnie)
- implemntacja modelu głośni LF albo Rosenberga (początkowe testy na impulsach spektrum częstotliwości)

#### (docelowe)
- możliwość syntezy fryktyw(turbulence injection)
- proste przejścia między głoskami
- prosta maniuplacja cecham głosu mówcy (na podstawie modelu storyego)



### architektura plików

- Dyplom-styl/ - kod źródłowy dokmentu na podstawie templatki, kompliacja za pomocą programu latexmk
- main_code/ - kod źródłowy programu. Docelowo w cpp. 
- tests/ - folder w którym są proste implementacje potencjalnie wykorzystywnaych algorytmów napisanych w pythonie, by upewnić się że logika jest poprawana, i lepiej zroumieć algorytmy.
- pics/ - folder w którym zawate wyniki

### kowencja nazywania plików

- F0_litera_srcfuncpulsefreq_noise/nothing.png/wav

np. dla sz o częstotliwości podstawowej 100hz do którego użyto źródła 
Rosenberga o pulsacji 200hz oraz dodano szum bedzie:

- 100hz_sz_ros200hz_noise.png



### Obecny stan(17.10.26):

- dodano source rosenberga, z czasem sama funkcja źródła się rozjżdża, jutro się temu pryjrzę
- spektogram testu wykonanego na a i wav są w odpowiednich folderach, brzmi dużo lepiej niż dla samego sin
- tesowałem różne okresy dla funkcji najlepiej sprawdza się 1/400 s, z tego co wyczytałem to jest
to mniej-więcej połowa podstawowego tonu (700-850hz) krtaniowego dla a (będę musiał o tym poczytać nie wiedziałe że coś takiego istnieje)




#### Obecne problemy:

- problem ze stabilnością obecneje testowej implmentacji fdtd 1D
- sposoby walidacji poprawnego działania fdtd (poza porównaniem do rozwiązań analitycznych dla prostych układów)
- translacja funckji przekroju na siatkę fdtd(doczytać jak to robią w )

kl:
- obecnie dźwięk mocno metaliczny, brzmi fajowo ale nie przypomnia w ogóle głosek
- dla głoski a symulacja się wycisza, o dziwo dla sz problem nie występuje(spektogramy ilustrujące w Pics/)


ros:
- funkcja się rozjeżdża z czasem

### do zrobienia ogólnie:

-  [ ] zacząć pisać wprowadzenie:
    - [ ] zdefiniować problem
    - [ ] opisać
-  [ ] skończyć implementacje testową FDTD w jednym wymiarze

### Plan tydzień 12.10.26-18.10.26

-  [X] napisać podstawowe kl i wydobyć z niego dźwięk
-  [X] napisać source(lepszy iż sin)
-  [ ] prównać obecna implementacje z bilbano
-  [ ] uzależnić fs od długości traktu


#### Najważniejsze źródła:


Teoria syntezy:





Książka/Kurs efektywnej implmentacji FDTD (napisana z myślą o symulacjach elektro-megnetycznych ale niektóre rozdziały są uniwersalne, a jeden jest nawet w całości poświęcony symulacjom akustycznym)
[Understanding FDTD Method](https://eecs.wsu.edu/~schneidj/ufdtd/)

Artykuły opisujące dokładną metodę którą chcę zaimplementować:

[2.5D Vocal Tract Modeling: Bridging Low-Dimensional Efficiency with 3D  Accuracy](https://www.researchgate.net/publication/383624006_25D_Vocal_Tract_Modeling_Bridging_low-dimensional_efficiency_with_3D_accuracy)

[A comparative study of two-dimensional vocal tract acoustic modeling based  on Finite-Difference Time-Domain methods](https://arxiv.org/abs/2102.04588)



Model paramteyczny traktu głosowego, w artykule jest też kilka gotowych funkcji przekroju 
[A parametric model of the vocal tract area function for vowel and consonant simulation](scihub)



Arytkuł modelu głośni:
[Stochastic models of glottal pulses from the Rosenberg and Liljencrants-Fant models with unified parameters](https://www.sciencedirect.com/science/article/pii/S0885230821000322)

