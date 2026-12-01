

### Założenia programu:





#### (minimalne)

- [ ] modularność: model geometrii, symulacji i źródła powinny być wymienne w zależności od potrzeb bez wpływu na pozostałe elementy
- [ ] możliwość wizualizaji funkcji transferu oraz spektografów
- [ ] konfigurowanie i wczytywanie eksperymentów za pomocą pliku json
- [x] implemntacja modelu głośni LF albo Rosenberga
- [x] implementacja modelu parametrycznego Birkholz'a
- [ ] znajdowanie funkcji przekroju na podstawie formantów
- [ ] odczytywanie formantów z spektogramu
- [ ] eksperymenty: przejścia między głoskami, porównanie z syntezą formantową
- [x] implmenentacja podstawowaego solvera falowego KL


#### (docelowe)
- [ ] dokładniejsze modelowanie strat energii
- [ ] możliwość syntezy fryktyw(turbulence injection)
- [ ] prosta maniuplacja cecham głosu mówcy 
- [ ] implementacja ulepszonych wersji KL
- [ ] wykrywanie f0 oraz formantów z nagrania i modelowanie traktu na ich podstawie?


#### Podstawowe parametry kontroli modelu:

##### Trakt:

- 16 lub 11 parametrów kotrolujących kształt traktu (zależne od trybu)
    - 3 określające punkt x
    - 4 określające A(x)
    - 4 określające stromość przejsćia funkcji między A(x) i A(x-1) 


##### Źródło:

(W przypadku wyboru żródła Rosenberga)
- 1 parametr kontrolujący % okresu pulsu sygnału źródłowego odpowiadającego otwarciu głośni
- 1 parametr kontrolujący szybkość przejścia między otwartą a zamkniętą głośnią
- 1 parametr odpowiadający amplitudzie


##### Dalsze przetwarzanie:

- możliwie zostaną dodane parametry kontrolujące stopień i/lub sposób sygnału po przejściu przez trakt 






### architektura plików

- Dyplom-styl/ - kod źródłowy dokmentu na podstawie templatki, kompliacja za pomocą programu latexmk
- pics/ - folder w którym zawate wyniki
- tests/main.py
- tests/source.py -  
- tests/tract.py
- tests/wav_io.py
- tests/plot.py
- tests/kl.py
- tests/area_stuff.py - 
- tests/





### kowencja nazywania plików

- litera_srcfuncpulsefreq_noise/nothing.png/wav

np. dla sz do którego użyto źródła 
Rosenberga o pulsacji 200hz oraz dodano szum bedzie:

- sz_ros200hz_noise.png



### Obecny stan(14.11.26):

- trwa implementacja sterowania za pomocą plików .json
-



#### Obecne problemy:


- metoda przejścia między głoskami


kl:


### do zrobienia ogólnie:


-  [X] napisać podstawowe kl i wydobyć z niego dźwięk
-  [X] napisać source
-  [X] uzależnić fs od długości traktu


src:
- [ ] add jitter

rowzinięcie slovera kl:
- [x] rozbudować o uwzględnienie tłumienia(basic model)
- [ ] zmienić by sterowanie długością traktu było niezależne do fs

rozinięcie sterowania traktem:
- [x] przetestować działanie modelu przy zmianie paramterów
- [x] dodać przejścia mięzy literami
- [ ] inne metody interpolacji


f0:
- [ ] zimplementować model kontroli f0 Fujisakiego 
- [ ] dodać parsowanie liter na fonemy za pomoca biboteki



część testowa/badawcza:
- [ ] dodać funckję wyznaczjącą formanty z spektogramów 
- [ ] opracować sposób aproksymacji przejść między kolejnymi literami





other:
- [X] zaimplementować model parametryczny brickholza(16/11 paramtrów) 
- [ ] dodać możliwość ustawiania scenariuszy za pomocą jsona
- [x] refaktoryzacja
- [x] uzupełnić źródła i zaktualizować .md pod obecne plany


jak będzie czas:

- [ ] dodać funkcje mapującą model na formanty 



tekst:
- [x] rozpisać rozdziały

- [ ] ch1-Teroia artykulacyjnej syntezy mowy:
    - [ ] Anatomia traktu głoswoego
    - [ ] Trakt jako tuba otwarta z jednaj strony oraz Równanie Webstera
    - [ ] model źródło-filtr
        - [ ] źródło
        - [ ] filtr
    - [ ] składowe sygnału mowy formanty(?)
    - [ ] porównanie z innymi metodami: FDTD,FEM,synteza formantowa
    - [ ] modele 1d?

- [ ] ch2-Model Kellyego-Lochbauma, jego ograniczenia oraz rozwinięcia:(wyzwania modelu?)
    - [ ] Trakt jako filtr iir
    - [ ] wyprowadzenie scattering eq
    - [ ] Modelowanie strat energii
    - [ ] częstotliwość próbkowania
    - [ ] plosives, frictives

- [ ] ch3:Architektura oraz sterowanie systemem:
    - [ ] omówienie klas oraz "interfejsu"
    - [ ] źródło pobudzenia
    - [ ] f0 i prozodia
    - [ ] Sterowanie geometrią
        - [ ] metody interpolacji, heurystyki
    - [ ] zczytywanie danych z pliku
    - [ ] walidacja działania modelu
    - [ ] analiza poprawności numeycznej
    - [ ] parametry kontrolne


- [ ] ch4- eksperymenty:
    - [ ] metodyka badań
        - [ ] analiza spektogramów za pomocą lpc
        - [ ] synteza formantowa
    - [ ] synnteza pojedynczych fonemów 
    - [ ] porównanie przejść między fonemami za pomocą syntezy formantowej oraz kl
    - [ ] synteza pełnych słów interpolaca llinowa




errs:
- [x] obsłużyć A(x)=0 
- [ ] przy szybkich przejściach traktu(rzędu ~30 ms) pojawia się nadmiar energii w wysokich pasmach 
"kliknięcia", -> albo lepsze modelowanie strat energii, lepsze moetody interpolacji, albo wyższa rozdzielczość

#### Najważniejsze źródła:



Model sterowania geometrią traktu:
[ Construction and Evaluation of a Parametric One-Dimensional Vocal Tract Model Simon Stone, Member, IEEE, Michael Marxen, and Peter Birkholz, Member, IEEE ](https://www.researchgate.net/publication/324492892_Construction_and_Evaluation_of_a_Parametric_One-Dimensional_Vocal_Tract_Model)


Książka/Kurs efektywnej implmentacji FDTD (napisana z myślą o symulacjach elektro-megnetycznych ale niektóre rozdziały są uniwersalne, a jeden jest nawet w całości poświęcony symulacjom akustycznym)
[Understanding FDTD Method](https://eecs.wsu.edu/~schneidj/ufdtd/)

Artykuły opisujące dokładną metodę którą chcę zaimplementować:

[2.5D Vocal Tract Modeling: Bridging Low-Dimensional Efficiency with 3D  Accuracy](https://www.researchgate.net/publication/383624006_25D_Vocal_Tract_Modeling_Bridging_low-dimensional_efficiency_with_3D_accuracy)

[A comparative study of two-dimensional vocal tract acoustic modeling based  on Finite-Difference Time-Domain methods](https://arxiv.org/abs/2102.04588)



Model paramteyczny traktu głosowego, w artykule jest też kilka gotowych funkcji przekroju 
[A parametric model of the vocal tract area function for vowel and consonant simulation](scihub)



Arytkuł modelu głośni:
[Stochastic models of glottal pulses from the Rosenberg and Liljencrants-Fant models with unified parameters](https://www.sciencedirect.com/science/article/pii/S0885230821000322)



### Założenia programu:
