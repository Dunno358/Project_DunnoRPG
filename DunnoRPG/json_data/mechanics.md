Title: DunnoRPG
Subtitle: Wielka Księga Mechanik

## Zasada K20

Możesz spróbować działania, którego mechanika gry nie przewiduje, a nawet takiego, które wykracza poza jej zwykłe ograniczenia. Jedyny warunek jest taki, że działanie musi być fizycznie możliwe w świecie gry.

Rzuć **K20**. Bez premii próba udaje się, gdy na kości wypadnie **20**. Jeśli umiejętność lub przedmiot daje premię pasującą do tego, co robisz, dolicz ją do rzutu. Próba udaje się, gdy łączny wynik wynosi **co najmniej 20**.

**Przykład.** Opętany strzelec w chwili utraty kontroli próbuje przekonać demona, by ten odłożył przejęcie kontroli o jedną rundę. Bez premii potrzebuje 20 na K20. Jeśli zamiast prosić, wydaje demonowi rozkaz, może skorzystać z premii **+K4 do wydawania rozkazów**. Rzuca wtedy **K20 + K4**. Wyniki 17 na K20 i 3 na K4 dają razem 20, więc demon czeka jedną rundę.

## Akcje i półakcje w walce

W każdej rundzie walki postać ma do dyspozycji pulę akcji. Zwykle zaczyna rundę z **1 akcją**, którą może wydać na jedno działanie za pełną akcję albo na dwa działania po pół akcji. Pół akcji to **0,5 akcji**.

Możesz wykonywać kolejne działania, dopóki pozostała pula pokrywa ich koszt. Jeśli spróbujesz wykonać działanie, na które brakuje Ci akcji, aplikacja wyświetli komunikat. Reakcje i niektóre umiejętności są dostępne również przy **0 akcji**.

| Działanie | Koszt |
| --- | --- |
| Atak bronią jednoręczną | Zwykle 0,5 akcji |
| Atak bronią dwuręczną | Zwykle 1 akcja. Atak lekkim lub średnim łukiem kosztuje 0,5 akcji |
| Przeładowanie | 0,5 akcji |
| Użycie przedmiotu z ekwipunku | Zwykle 0,5 akcji |
| Użycie umiejętności, w tym magicznej | Zależy od umiejętności |
| Przyspieszenie | 0,5 akcji |
| Sprint | 1 akcja |

### Ruch w turze

Poruszanie się zużywa wyłącznie dostępny ruch. Możesz go wykorzystać w swojej turze, także po wydaniu wszystkich akcji. Przyspieszenie i sprint zwiększają pulę ruchu za koszt podany w tabeli.

**Przykład.** Zaczynasz turę z 1 akcją. Atak mieczem jednoręcznym i użycie przedmiotu kosztują po 0,5 akcji, więc wydajesz całą pulę. Nadal możesz wykorzystać pozostały ruch, dopóki trwa Twoja tura.

## Umiejętności

W katalogu znajdziesz kategorie **Magia**, **Zwarcie**, **Dystansowe**, **Zwinność**, **Edukacja**, **Natura**, **Ekwipunek** i **Inne**.

Część umiejętności jest uniwersalna, a pozostałe są dostępne dla określonych klas. W edycji postaci sprawdzisz, których umiejętności Twoja klasa może się nauczyć za punkty umiejętności. Dodatkowe zasady magii znajdziesz w rozdziale [Nadwyżka INT](../nadwyzka-int/).

### Użycia w walce

Umiejętności z limitem mają określoną liczbę użyć na walkę. W trakcie walki użycia zwykle się nie odnawiają. Jeśli opis umiejętności przewiduje wyjątek, stosuj jego zasady.

Po kliknięciu **Zakończ walkę** aplikacja przywraca pełną pulę użyć wszystkich umiejętności z limitem, zarówno magicznych, jak i pozostałych. Liczba użyć odnawia się do wartości przewidzianej dla aktualnego poziomu danej umiejętności.

### Koszt akcji

Przycisk **Użyj** rozlicza licznik użyć. Jeśli umiejętność ma koszt akcji, odejmij go ręcznie od puli **Akcji** na karcie postaci. Przykładowo umiejętność za pół akcji zmniejsza pulę o **0,5**.

## Broń

### Wytrzymałość a obrażenia

Im bardziej zużyta broń, tym mniej obrażeń zadaje. Aplikacja oblicza obrażenia ataku, następnie mnoży wynik przez aktualny procent Wytrzymałości broni i zaokrągla w dół.

**Przykład.** Jeśli atak daje 12 obrażeń przed uwzględnieniem Wytrzymałości, broń w stanie **75%** zada **9 obrażeń**.

### Poziom broni

Broń dzieli się na tiery **T1–T6**. W obrębie podobnych broni wyższy tier zwykle oznacza większe obrażenia, wyższą wagę i wyższą cenę. Dokładne wartości sprawdzisz na karcie przedmiotu.

Koszt naprawy zależy od ceny broni i stopnia jej zużycia. Przy takim samym procentowym zużyciu droższa broń ma wyższy bazowy koszt naprawy.

## Ataki w części ciała

Wybierz cel ataku w aplikacji. Miejsce trafienia zmienia **wymagany wynik rzutu na Celność (CEL)** i określa, który element pancerza chroni trafioną postać.

| Cel ataku | Zmiana progu CEL | Pancerz |
| --- | --- | --- |
| Tors | Próg podstawowy broni | Napierśnik |
| Głowa | Próg broni +8 | Hełm |
| Ręce | Próg broni +4 | Rękawice |
| Nogi | Próg broni +4 | Buty |

**Przykład.** Jeśli broń wymaga wyniku 6 na CEL, próg trafienia w tors to 6, w ręce lub nogi 10, a w głowę 14.

Skutki naturalnego 20 i naturalnego 1 na CEL znajdziesz w rozdziale [Krytyki](../krytyki/).

### Rozliczanie trafienia

Przy przyjmowaniu obrażeń aplikacja uwzględnia barierę, AP i pancerz trafionej części ciała. Trafienie w głowę lub tors może sprowadzić postać do **0 PŻ**. Bezpośrednie trafienie w ręce lub nogi zostawia żywej postaci **co najmniej 1 PŻ**, również przy obrażeniach z AP lub odroczonych przez Adrenalinę.

### Efekty trafień

Trafienie w głowę, ręce lub nogi daje **Utrudnienie**, czyli obniża **bilans przewag o 1**. Jeśli przy rozliczeniu trafienia postać straci co najmniej połowę PŻ, które miała przed trafieniem, aplikacja uwzględnia poniższe skutki.

- **Głowa** - postać otrzymuje **Duże Utrudnienie**, które obniża bilans przewag o **2** zamiast o 1.
- **Ręce** - jedna ręka zostaje uszkodzona. Kolejne takie trafienie może uszkodzić drugą. Uszkodzoną ręką nie można atakować, parować, blokować ani przeładowywać broni. Broń dwuręczna wymaga obu sprawnych rąk.
- **Nogi** - jedna uszkodzona noga zmniejsza Mobilność o połowę. Przy każdym uniku odejmujesz dodatkowe **K6** od wyniku. Dwie uszkodzone nogi ograniczają Mobilność do **1** i uniemożliwiają uniki.

Urazy rąk i nóg trwają do usunięcia odpowiedniego efektu z karty postaci.

### Obrażenia całego ciała

Wybierz **Całe ciało** przy przyjmowaniu obrażeń, które obejmują całą postać, np. od wybuchu, ataku ogniem lub upadku z wysokości.

Aplikacja bierze średnią z pancerza hełmu, napierśnika, rękawic i butów, a wynik zaokrągla w górę. Puste miejsce liczy się jako **0 pancerza**. Obrażenia rozliczasz raz, a jeśli atak uwzględnia pancerz, trafienie może zmniejszyć wytrzymałość wszystkich założonych elementów. Obrażenia całego ciała mogą sprowadzić postać do **0 PŻ**.

## Overwatch

Jeśli przeciwnik **zaczyna ruch w zasięgu Twojego ataku w zwarciu** i przechodzi na inny heks, możesz go zaatakować w ramach Overwatcha. Liczy się pole, z którego rusza, także gdy kończy ruch poza Twoim zasięgiem. Możesz wykonać **jeden Overwatch na rundę**.

Niektóre umiejętności pozwalają się przemieścić bez wywołania Overwatcha. Przykładami są **Zryw**, **Szybki Ruch** i **Bardzo Szybki Ruch**.

Przycisk **Overwatch** na karcie postaci pokazuje zasięg dla każdej ręki. Ruch przeciwnika i limit jednego Overwatcha na rundę śledzicie przy stole.

## Krytyki

Przy ataku bronią liczy się wynik na samej kości K20 w rzucie na CEL. **Naturalne 20** to trafienie krytyczne, a **naturalne 1** to krytyczne niepowodzenie.

### Trafienia krytyczne

| Rodzaj obrażeń | Krytyk | Skutek |
| --- | --- | --- |
| Cięte | **Krwawienie** | Cel otrzymuje K6 prawdziwych obrażeń na początku swojej następnej tury. |
| Sieczne | **Rozłupanie** | Suma z 2K20 daje premię do AP, co najmniej +20%. |
| Kłute | **Przebicie** | Wybierz, czy atak ignoruje blok tarczą, czy otrzymuje +25% AP. |
| Obuchowe | **Zamroczenie** | Cel traci najbliższą akcję. |
| Dystansowe | **Precyzyjny strzał** | Cel nie może wykonać uniku przed trafieniem. Atak otrzymuje +20% AP. |
| Prochowe | **Dewastujące trafienie** | Podwój podstawowe AP broni, potem dolicz AP amunicji. Końcowe AP wynosi najwyżej 100%. |
| Magiczne z przedmiotu | **Przeciążenie** | Atak ignoruje pancerz. |

Aplikacja losuje premię Rozłupania, pozwala wybrać wariant Przebicia i przelicza AP. Pozostałe skutki trafień rozliczacie przy stole według opisu w wyniku ataku.

### Umiejętności magiczne

Krytyczne powodzenie umiejętności magicznej to **Pomyślność wiatrów magii**. Zastosuj ją przy stole.

- Jeśli umiejętność zadaje obrażenia, dorzuć jedną kość tego samego rodzaju co kości obrażeń. Następnie wybierz jedną z rzuconych kości i ustaw jej wynik na najwyższą możliwą wartość.
- Jeśli umiejętność nie zadaje obrażeń, cel otrzymuje dodatkowe **Utrudnienie do obrony przed jej efektem**.

### Krytyczne niepowodzenie

Przy naturalnym 1 aplikacja losuje wynik K6.

| K6 | Krytyczne niepowodzenie |
| --- | --- |
| 1 | **Poważne uszkodzenie broni.** Broń traci 50% swojej maksymalnej Wytrzymałości. |
| 2 | **Uszkodzenie broni.** Broń traci 25% swojej maksymalnej Wytrzymałości. |
| 3 | **Pudło.** Atak kończy się bez dodatkowego skutku. |
| 4 | **Samookaleczenie.** Otrzymujesz K6 obrażeń w wylosowaną rękę lub nogę. |
| 5 | **Niefortunne trafienie.** Jeśli sojusznik stoi przy celu lub na linii ataku, otrzymuje połowę obrażeń ataku. W pozostałych przypadkach atak pudłuje. |
| 6 | **Utrata równowagi.** Przewracasz się i otrzymujesz efekt **Powalenie**. |

Aplikacja rozlicza utratę Wytrzymałości, samookaleczenie i Powalenie. Przy niefortunnym trafieniu wyświetla obliczone obrażenia, a położenie sojusznika sprawdzacie przy stole.

## Amunicja

Dobierz amunicję do broni, której używasz.

| Broń | Amunicja |
| --- | --- |
| Łuk | Strzała |
| Kusza | Bełt |
| Muszkiet lub pistolet | Pocisk |
| Granatnik | Granat |
| Armatka | Kula armatnia |
| Kostur lub różdżka | Brak |

Amunicja może mieć własne umiejętności, mnożnik obrażeń (np. **×1,2**) i modyfikator AP (np. **+20% AP**). Podczas ataku aplikacja automatycznie uwzględnia mnożnik obrażeń i modyfikator AP wybranej amunicji.

## Bariera

Bariera to magiczna osłona. Każdy punkt bariery pochłania **1 punkt obrażeń** i zostaje przy tym zużyty. Aplikacja liczy **AP dopiero od obrażeń, które przeszły przez barierę**.

**Przykład.** Masz 10 punktów bariery i otrzymujesz 13 obrażeń. Bariera pochłania 10 obrażeń i spada do zera. Procent AP liczy się od pozostałych **3 obrażeń**.

Niewykorzystana bariera utrzymuje się między rundami. Jeśli umiejętność określa czas jej trwania, stosuj zasady z opisu tej umiejętności. Po walce wyzeruj pozostałą barierę ręcznie na karcie postaci.

### Blokowanie klątw

Klątwę możesz zatrzymać barierą, jeśli masz **co najmniej 10 punktów bariery** i zdecydujesz się ich użyć. Klątwa zostaje zatrzymana, a **cała bariera spada do zera**, również jeśli miała więcej niż 10 punktów.

Jeśli masz mniej niż 10 punktów bariery albo rezygnujesz z bloku, klątwa omija barierę, a jej wartość pozostaje bez zmian. Blokowanie klątw rozliczacie przy stole.

## Alkohol

### Trunki

Każdy wypity trunek zwiększa Pijaństwo postaci o liczbę punktów zależną od jego mocy.

| Rodzaj trunku | Przyrost Pijaństwa |
| --- | --- |
| Lekki | +1 |
| Średni | +2 |
| Mocny | +3 |
| Wyjątkowo mocny | +4 |

W walce wypicie trunku kosztuje **0,5 akcji** i zużywa **jedną sztukę alkoholu z ekwipunku**.

### Limit Pijaństwa

Domyślny Limit Pijaństwa wynosi **3**. Każdy poziom umiejętności **Mocna głowa** podnosi go o 1.

| Poziom umiejętności | Limit Pijaństwa |
| --- | --- |
| Bez umiejętności | 3 |
| Mocna głowa 1 | 4 |
| Mocna głowa 2 | 5 |
| Mocna głowa 3 | 6 |
| Mocna głowa 4 | 7 |

### Stany upojenia

| Stan | Pijaństwo | Efekty |
| --- | --- | --- |
| **Trzeźwy** | 0 | - |
| **Podpity** | Od 1 do Limitu Pijaństwa włącznie | +1 Siły (SIŁ), +1 Charyzmy (CHAR), -2 Celności (CEL) |
| **Pijany** | Powyżej Limitu Pijaństwa | +2 Siły (SIŁ), -4 Celności (CEL), -1 Mobilności i **Utrudnienie** do reakcji |

### Dalsze picie po przekroczeniu limitu

Jeśli Twoja postać jest już **Pijana** i wypija kolejny trunek, rzuć **K20**.

- **1-5** - postać odpada lub zasypia. Wraca do działania, gdy ktoś ją ocuci.
- **6-20** - postać pozostaje Pijana i może dalej działać.

### Kac

Jeśli postać kończy wydarzenie lub dzień w stanie **Pijany**, dostaje **Kaca**, chyba że chroni ją przed nim inny efekt. Kac trwa do końca następnego wydarzenia. Efekt oczyszczający może zakończyć go wcześniej.

- **Ogólne Utrudnienie** do rzutów przez pierwszą rundę następnego wydarzenia.
- **-1 Mobilności** przez cały czas trwania Kaca.

## Rozmiar

Broń i pancerze pasują do postaci niezależnie od jej rozmiaru. Na planszy rozmiar decyduje o tym, jak skutecznie postać może skorzystać z przeszkody.

### Osłona na planszy

Porównaj wysokość przeszkody z rozmiarem postaci. Zwykły kamień może mieć wysokość **1**, niska skałka **0,5**, a drzewo **2**.

| Wysokość przeszkody względem postaci | Efekt |
| --- | --- |
| Równa rozmiarowi postaci lub większa | Postać może się za nią ukryć |
| Mniejsza o 0,5 | Atakujący otrzymuje **Utrudnienie do rzutu na CEL** |
| Mniejsza o 1 lub więcej | Przeszkoda nie daje osłony |

**Przykład.** Za skałką o wysokości **0,5** goblin o rozmiarze **0,5** może się ukryć. Atakujący człowieka o rozmiarze **1** otrzymuje Utrudnienie do rzutu na CEL. Dla postaci o rozmiarze **1,5** ta skałka jest za niska, by dać osłonę.

Typowe bazowe PŻ małych, średnich i dużych ras znajdziesz w rozdziale [Punkty życia](../punkty-zycia/).

## Przewagi i utrudnienia terenowe

### Różnica wysokości

- Gdy atakujesz cel znajdujący się **niżej** od Ciebie, otrzymujesz **Przewagę** do rzutu na Celność (CEL) tego ataku.
- Gdy atakujesz cel znajdujący się **wyżej** od Ciebie, otrzymujesz **Utrudnienie** do rzutu na CEL tego ataku.

### Atak z zaskoczenia

Zaskoczona postać otrzymuje **Duże Utrudnienie** do reakcji na atak. W zależności od okoliczności może też stracić możliwość reakcji.

Jeśli postać ma szansę zauważyć atak, rzuć **K20 i dodaj Spostrzegawczość (SPO)**. Przy wyniku **12 lub więcej** postać dostrzega atak i może zareagować ze zwykłym **Utrudnieniem**. Przy niższym wyniku obowiązują skutki zaskoczenia.

### Ograniczona widoczność i trudny teren

Dym lub mgła mogą dać **Utrudnienie do rzutu na CEL**. Błoto, woda i inne trudne podłoże mogą ograniczyć **Mobilność** postaci. Zasady korzystania z przeszkód znajdziesz w rozdziale [Rozmiar](../rozmiar/).

## Poziomy i doświadczenie

### Zdobywanie doświadczenia

Postać zdobywa doświadczenie (EXP) za wykonywanie zadań, pokonywanie przeciwników i wydarzenia losowe. Najwięcej EXP dają zwykle zadania. Nagroda za pokonanie przeciwnika jest zazwyczaj mniejsza i przypada postaci, która zadała ostatni cios.

### Dodawanie EXP w aplikacji

Na karcie postaci lub w jej edycji kliknij **Exp+**, wpisz liczbę punktów i wybierz **Dodaj**. W sekcji **Dodaj też do** możesz zaznaczyć karty swoich zwierząt, np. formy ze zmiennokształtności. Każda zaznaczona karta otrzyma tę samą liczbę EXP.

Nagroda zdobyta przez postać zwykle trafia też na pozostałe karty jej gracza. Jeśli zdobywasz EXP w formie zwierzęcej, wpisz je tylko na karcie tej formy.

### Awans na kolejny poziom

Każde **100 EXP** daje **1 poziom** i **1 punkt umiejętności**. Nadwyżka EXP przechodzi na kolejny poziom. Punkty wydajesz w edycji postaci na dostępne umiejętności lub na podnoszenie statystyk.

Za każdy zdobyty poziom aplikacja obniża **Nawodnienie i Nasycenie o 20 punktów procentowych**. Karty zwierząt są z tego zwolnione. Na poziomach 5, 10, 15 i kolejnych wielokrotnościach 5 rosną też [Punkty życia](../punkty-zycia/).

## Książki

Książka uczy umiejętności na wskazanym poziomie. Żeby później rozwinąć ją za punkty umiejętności, musisz mieć do niej dostęp w edycji postaci.

### Rodzaje książek

| Rodzaj | Kto może przeczytać |
| --- | --- |
| **Podręcznik** | Każda postać, która spełnia wymagania poznawanego poziomu umiejętności. |
| **Zaawansowana Księga** | Postać, która ma dostęp do wszystkich umiejętności z księgi w edycji postaci. Liczą się umiejętności uniwersalne i te dostępne dla jej klasy. |
| **Grymuar** | Postać z klasy należącej do kategorii **Magiczne**. Rozwój poznanej umiejętności za punkty dalej wymaga dostępu do niej w edycji postaci. |

Przy lekturze wciąż obowiązują wymagania poznawanego poziomu, np. minimalna wartość statystyki. Jeśli książka uczy poziomu 2 lub wyższego, postać musi już znać poprzedni poziom tej samej umiejętności. Możesz więc poznać **Kulę Ognia na poziomie 1** z jednej książki, a w późniejszym rozdziale sięgnąć po książkę uczącą **poziomu 2**, o ile spełniasz wymagania obu lektur.

### Czytanie i handel

W ekwipunku wybierz **Przeczytaj**. Aplikacja od razu dopisze poznaną umiejętność, a egzemplarz zostanie w ekwipunku ze statusem **W trakcie czytania**.

Każda postać może przeczytać **jedną książkę na rozdział kampanii**. W trakcie czytania dany egzemplarz jest zablokowany do sprzedaży i przekazania. Gdy w aplikacji zmieni się rozdział kampanii, książka znów jest dostępna do handlu i możesz rozpocząć następną lekturę.

## Nadwyżka INT

Gdy używasz umiejętności magicznej, odejmij od bazowej Inteligencji (INT) postaci minimum INT wymagane na używanym poziomie umiejętności. Dodatnia różnica to **Nadwyżka INT**. Po kliknięciu **Użyj** aplikacja pokazuje opis bieżącego poziomu i podpowiada bonusy, jeśli postać przewyższa wpisane wymaganie INT.

W formularzu możesz wpisać obrażenia, AP i zasięg. Jeśli wpiszesz przynajmniej jeden parametr, możesz użyć bilansu przewag. Przy wpisanych obrażeniach aplikacja uwzględni w nich wynik K6 lub K12. Bez parametrów **Wykonaj** zużywa użycie i pokazuje krótkie powiadomienie. Wzmocnienie z Nadwyżki INT wybierasz i rozliczasz przy stole.

### Siła wzmocnienia

| Nadwyżka INT | Wzmocnienie przed uwzględnieniem limitu poziomu |
| --- | --- |
| 0 | Brak |
| 1–2 | Lekkie |
| 3–4 | Średnie |
| 5 lub więcej | Duże, a na poziomie 4 **Potężne** |

Poziom umiejętności ogranicza siłę wzmocnienia. Na **poziomie 1** maksimum to Lekkie, na **poziomie 2** Średnie, na **poziomie 3** Duże, a na **poziomie 4** Potężne.

### Co wzmacnia zaklęcie?

Zastosuj jeden bonus pasujący do głównego efektu zaklęcia. Poniższe wartości odpowiadają kolejno wzmocnieniu **Lekkiemu, Średniemu, Dużemu i Potężnemu**.

| Główny efekt zaklęcia | Lekkie | Średnie | Duże | Potężne |
| --- | --- | --- | --- | --- |
| Obrażenia | +K4 | +K6 | +K8 | +K10 |
| Kontrola, klątwa lub iluzja | −1 do obrony | −2 do obrony | −3 do obrony | −4 do obrony |
| Bariera lub ochrona | +2 | +K4 | +K6 | +K8 |
| Leczenie | +1 PŻ | +K4 PŻ | +K6 PŻ | +K8 PŻ |
| Ruch lub zasięg | +1 heks | +2 heksy | +3 heksy | +4 heksy |

Przy czarach kontroli, klątwach i iluzjach możesz zastosować karę do testu obronnego albo podnieść próg sukcesu obrony o tę samą wartość. Jeśli obrona normalnie udaje się od **11**, Średnie wzmocnienie podnosi próg do **13**.

Bonus do leczenia dolicz raz na użycie umiejętności. Przy czarze użytkowym bez efektu z tabeli dobierz wzmocnienie do jego działania, np. dłuższy czas trwania albo premię do testu. To rozwiązanie zastępuje bonus z tabeli.

### Przykłady obrażeń

- **Poziom 1.** Postać ma INT 5, a czar wymaga INT 2. Nadwyżka 3 pozwala na Średnie wzmocnienie, ale limit poziomu obniża je do Lekkiego. Obrażenia wynoszą **K8 + K4**.
- **Poziom 3.** Postać ma INT 9, a czar wymaga INT 5. Nadwyżka 4 daje Średnie wzmocnienie. Obrażenia wynoszą **2K8 + K6**.
- **Poziom 4.** Postać ma INT 12, a czar wymaga INT 7. Nadwyżka 5 daje Potężne wzmocnienie. Obrażenia wynoszą **2K10 + K10**.

## Punkty życia

### Bazowe PŻ

Każda rasa ma własną bazową liczbę punktów życia (PŻ). Zwykle rośnie ona wraz z rozmiarem rasy.

| Rozmiar rasy | Typowe bazowe PŻ | Przykład |
| --- | --- | --- |
| Mały | 13 | Goblin |
| Średni | 16 | Człowiek |
| Duży | 19 | Ork lub ogr |

Przy tworzeniu postaci aplikacja dodaje do bazowych PŻ rasy modyfikator klasy. **Juggernaut** otrzymuje w ten sposób **+1 PŻ** na start.

### PŻ za awans

Za każdym razem, gdy osiągasz poziom będący wielokrotnością 5 (poziom **5, 10, 15** itd.), aplikacja zwiększa maksymalne i bieżące PŻ o **1**. Jeśli awansujesz o kilka poziomów naraz, dostajesz po 1 PŻ za każdy osiągnięty próg.

**Przykład.** Goblin w klasie Juggernaut zaczyna z 14 PŻ. Po osiągnięciu poziomu 5 jego maksymalne PŻ rosną do 15.

## Udźwig

### Łączny udźwig

Do łącznego udźwigu liczy się **wszystko, co postać ma przy sobie**, w tym **założony pancerz i broń**. Broń zajmuje udźwig również wtedy, gdy trzymasz ją w ręku, masz ją przy pasie lub nosisz na plecach. Do limitu wlicza się też cała zawartość ekwipunku.

Przy **Sile (SIŁ) równej 0** możesz nosić **30 kg**. Każdy punkt Siły powyżej zera zwiększa limit o **7,5 kg**, a każdy punkt poniżej zera zmniejsza go o tyle samo.

Do limitu doliczają się premie do udźwigu, np. z torby lub wierzchowca. Jeśli po doliczeniu premii wynik jest niższy niż **10 kg**, Twój limit wynosi **10 kg**.

**Przykład.** Przy Sile 2 Twój limit to 45 kg. Torba dająca dodatkowe 5 kg podnosi go do 50 kg.

| SIŁ | Udźwig bez dodatkowych premii |
| --- | --- |
| −3 | 10 kg |
| −1 | 22,5 kg |
| 0 | 30 kg |
| 1 | 37,5 kg |
| 2 | 45 kg |
| 4 | 60 kg |
| 6 | 75 kg |
| 8 | 90 kg |

Dodatkowy udźwig mogą zapewnić wierzchowiec (także poza slotem wierzchowca), juki założone na wierzchowca, pasy będące akcesoriami, niektóre założone pancerze oraz torby. W ekwipunku możesz mieć maksymalnie **dwie torby** naraz.

### Kary za wagę założonego wyposażenia

Aplikacja oblicza kary z wagi założonego pancerza (w tym hełmu, rękawic i butów), amuletu i przedmiotów przy pasie. Przedmioty w rękach i przedmiot w slocie akcesoriów liczą się wyłącznie do łącznej wagi.

- **−1 ZRE** za każde pełne **6 kg**.
- **−1 CEL** za każde pełne **15 kg**.

Niektóre klasy mają własne modyfikatory tych kar.

**Przykład.** Twój pancerz i przedmioty przy pasie ważą 18 kg, a broń w ręku waży 2 kg. Do udźwigu liczy się **20 kg**. Bez modyfikatorów klasy kary od **18 kg** wynoszą **−3 ZRE** i **−1 CEL**.

## Handel

### Jak charyzma wpływa na ceny?

Gra bierze pod uwagę charyzmę postaci po uwzględnieniu modyfikatorów z wyposażenia i efektów.

| Charyzma | Zakup, leczenie i naprawa | Sprzedaż |
| --- | --- | --- |
| Każdy punkt powyżej zera | Płacisz o 2% mniej | Dostajesz o 4% więcej |
| Każdy punkt poniżej zera | Płacisz o 2% więcej | Dostajesz o 4% mniej |

**Przykład.** Przy charyzmie **-3** zapłacisz **106 monet** za zakup o cenie wyjściowej 100 monet. Jeśli wyjściowa kwota sprzedaży wynosi 100 monet, dostaniesz **88 monet**.

Korekta ceny zależy od kwoty wyjściowej. Gra zaokrągla ją do 0,1 monety przy zakupie, leczeniu i naprawie oraz do pełnej monety przy sprzedaży.
