Title: DunnoRPG
Subtitle: Wielka Księga Mechanik

## Zasada K20

Możesz spróbować działania, którego mechanika gry nie przewiduje, a nawet takiego, które wykracza poza jej zwykłe ograniczenia. Jedyny warunek jest taki, że działanie musi być fizycznie możliwe w świecie gry.

Rzuć **K20**. Bez premii próba udaje się, gdy na kości wypadnie **20**. Jeśli umiejętność lub przedmiot daje premię pasującą do tego, co robisz, dolicz ją do rzutu. Próba udaje się, gdy łączny wynik wynosi **co najmniej 20**.

**Przykład.** Opętany strzelec w chwili utraty kontroli próbuje przekonać demona, by ten odłożył przejęcie kontroli o jedną rundę. Bez premii potrzebuje 20 na K20. Jeśli zamiast prosić, wydaje demonowi rozkaz, może skorzystać z premii **+K4 do wydawania rozkazów**. Rzuca wtedy **K20 + K4**. Wyniki 17 na K20 i 3 na K4 dają razem 20, więc demon czeka jedną rundę.

## Akcje i półakcje w walce

W każdej rundzie walki postać ma do dyspozycji pulę akcji. Zwykle zaczyna rundę z **1 akcją**, którą może wydać na jedno działanie za pełną akcję albo na dwa działania po pół akcji. Pół akcji to **0,5 akcji**.

Możesz wykonywać kolejne działania, dopóki pozostała pula pokrywa ich koszt. Jeśli spróbujesz wykonać działanie, na które brakuje Ci akcji, aplikacja wyświetli komunikat. Reakcje **nie kosztują akcji** i są dostępne również przy **0 akcji**, ale wymagają działania, na które postać reaguje. Niektóre umiejętności także są dostępne przy 0 akcji. Szczegóły znajdziesz w rozdziale [Reakcje](../reakcje/).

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

Więcej o zasięgu ruchu i sposobach jego zwiększenia znajdziesz w rozdziale [Mobilność](../mobilnosc/).

## Inicjatywa

Kolejność tur w każdej rundzie walki zależy od **Spostrzegawczości (SPO)**. Im więcej SPO ma postać po uwzględnieniu modyfikatorów, tym wcześniej wykonuje swoją turę.

Liczy się **wartość SPO na początku walki**. Późniejsze zmiany tej statystyki nie przestawiają kolejności tur w trwającej walce.

Postacie graczy i przeciwnicy korzystają z **jednej wspólnej kolejności**. Mogą wykonywać tury naprzemiennie - wyższe SPO oznacza wcześniejszą turę. **Przy równym SPO remis wygrywają gracze**: postacie z kategorii **Player** działają przed przeciwnikami o tej samej wartości SPO.

Jeśli postać rozpoczyna walkę swoim działaniem to rozpatrujemy to działanie **dodatkowo, przed zwykłą kolejnością tur**. Następnie rozpoczynamy rozgrywanie rundy według SPO. Działanie rozpoczynające walkę nie zastępuje zwykłej tury tej postaci.

## Reakcje

**Reakcja** jest odpowiedzią postaci na jakieś działanie, np. na atak przeciwnika. **Nie kosztuje akcji**, ale nie można jej dowolnie wykonać jako własnego działania w rundzie. Musi wystąpić sytuacja, na którą postać reaguje.

Podstawowe reakcje to **Unik**, **Parowanie** i **Blok tarczą**. Klasy mogą mieć także własne, specjalistyczne reakcje, opisane przy ich umiejętnościach.

### Limit na rundę

Każdą podstawową reakcję możesz wykonać **raz na rundę, osobno**: masz **1 Unik, 1 Parowanie i 1 Blok tarczą**. Wykorzystanie Uniku nie odbiera Parowania ani Bloku. Umiejętności lub inne wyraźnie opisane wyjątki mogą zwiększać liczbę użyć danej reakcji.

Próba zużywa odpowiednią reakcję **także wtedy, gdy się nie powiedzie**. Ochrona sojusznika korzysta z tego samego limitu co ochrona siebie - nie daje dodatkowego użycia.

### Unik

Porównaj wynik uniku z wynikiem Celności ataku:

**K20 + ZRE obrońcy > K20 + CEL atakującego**

Wynik uniku musi być **większy**. Remis oznacza nieudany Unik. Udany Unik pozwala uniknąć obrażeń tego ataku. Uwzględnij odpowiednie modyfikatory, w tym [Przewagę i Utrudnienie](../przewaga-i-utrudnienie/).

### Parowanie

Parujesz **bronią do walki w zwarciu**. Wykonaj rzut na siłę własnego ataku i porównaj go z siłą ataku napastnika. Formularze ataku i parowania w aplikacji wyliczają odpowiednie wartości.

**Siła ataku obrońcy > siła ataku napastnika**

Parowanie udaje się tylko wtedy, gdy Twój wynik jest **większy**. Wtedy powstrzymujesz atak. Przy remisie lub niższym wyniku Parowanie nie zatrzymuje żadnej części obrażeń: **cały atak przechodzi do dalszego rozliczenia obrażeń**.

### Blok tarczą

Porównaj **Blok tarczy** z siłą ataku napastnika. Aby Blok się udał, jego wartość musi być **większa od siły ataku**.

Tarcza zatrzymuje jednak obrażenia do wartości swojego Bloku **również przy przełamaniu obrony**. Do dalszego rozliczenia przechodzi tylko nadwyżka:

**Odejmij Blok tarczy od obrażeń ataku. Jeśli tarcza zatrzyma wszystkie obrażenia, nic nie przechodzi dalej. Jeśli atak jest silniejszy, dalej przechodzi tylko pozostała część obrażeń.**

**Przykład.** Atak zadaje **14 obrażeń**, a tarcza ma **13 Bloku**. Blok zostaje przełamany, ale dalej przechodzi tylko **1 obrażenie**. Przy Parowaniu tej samej siły nieudana obrona przepuściłaby pełne **14 obrażeń**. Dalszą ochronę rozlicz według zasad [Pancerza](../pancerz/) i [trafień](../ataki-w-czesci-ciaa/).

### Reakcje w obronie sojusznika

Możesz zareagować na atak skierowany w sojusznika, jeśli spełniasz warunki zasięgu danej reakcji. Próba zużywa **Twoją reakcję**, tak samo jak przy obronie siebie. Aby ochronić sojusznika, reakcja musi się udać; przy przełamaniu Bloku tarczą nadal zatrzymujesz część obrażeń zgodnie z zasadami tarczy.

- **Parowanie:** atakowany sojusznik musi znajdować się w zasięgu Twojej broni do walki w zwarciu. Przy zasięgu **1 heksa** musi stać obok Ciebie.
- **Blok tarczą:** obowiązuje taka sama zasada - sojusznik musi znajdować się w zasięgu Twojej tarczy.
- **Unik:** możesz dobiec do sojusznika i odepchnąć go o **1 heks w stronę przeciwną do Ciebie**. Musisz mieć wystarczająco dużo pozostałego **Ruchu**, aby do niego dotrzeć. Dobiegnięcie zużywa odpowiednią liczbę punktów Ruchu oraz Twoje użycie Uniku. Wykonaj test Uniku, aby rozstrzygnąć, czy ochronisz sojusznika przed atakiem.

**Przykład.** Dobiegnięcie do sojusznika wymaga **2 punktów Ruchu**, a masz jeszcze co najmniej 2. Zużywasz te **2 punkty Ruchu** i swój **Unik**. Twoja postać dobiega do sojusznika, więc po reakcji znajduje się bliżej niego. Odepchnięcie sojusznika następuje o **1 heks od Ciebie**. Sama próba nie gwarantuje uniknięcia obrażeń - musi udać się test Uniku.

## Przewaga i Utrudnienie

**Przewaga** i **Utrudnienie** reprezentują chwilowe okoliczności zwiększające lub zmniejszające skuteczność postaci podczas walki. Tworzą wspólny **Bilans Przewagi i Utrudnień**: każda otrzymana Przewaga zwiększa go o **+1**, a każde otrzymane Utrudnienie zmniejsza go o **-1**.

Przeciwne efekty automatycznie redukują się w stosunku **1:1**. Postać nigdy nie ma w Bilansie jednocześnie aktywnych Przewag i Utrudnień.

- 5 Przewag i 2 Utrudnienia = **3 Przewagi**.
- 5 Przewag i 5 Utrudnień = **Bilans 0**.
- 10 Utrudnień i 2 Przewagi = **8 Utrudnień**.

### Automatyczne wykorzystanie Bilansu

Przy najbliższej akcji lub reakcji, do której można zastosować Przewagę lub Utrudnienie, postać automatycznie wykorzystuje **maksymalnie 2 punkty Bilansu**.

| Bilans przed działaniem | Modyfikator rzutu | Zużycie |
| --- | --- | --- |
| 1 Przewaga | +K6 | 1 Przewaga |
| 2 lub więcej Przewag | +2K6 | 2 Przewagi |
| 1 Utrudnienie | -K6 | 1 Utrudnienie |
| 2 lub więcej Utrudnień | -2K6 | 2 Utrudnienia |

**2K6 oznacza sumę wyników dwóch kości K6.** Wykorzystane punkty znikają z Bilansu. Gracz ani przeciwnik nie wybiera, czy wykorzystać Bilans ani ile punktów zużyć.

Działania, do których te efekty nie mają zastosowania, **nie zużywają Bilansu**. Przykładowo zwykły ruch nie pozwala pozbyć się Utrudnienia.

Niewykorzystane punkty pozostają na kolejne odpowiednie akcje lub reakcje. Jeśli postać ma **5 Przewag**, najbliższe odpowiednie działanie otrzymuje **+2K6**, a Bilans spada do **3 Przewag**.

### Czas trwania i koniec walki

Punkty Bilansu **nie mają własnego czasu trwania**. Pozostają do wykorzystania, zredukowania przez przeciwny efekt lub zakończenia walki. Po zakończeniu walki **cały Bilans zostaje wyzerowany**.

**Duża Przewaga** oznacza otrzymanie **2 Przewag**, a **Duże Utrudnienie** - otrzymanie **2 Utrudnień**. Korzystają z tego samego Bilansu i nie są osobnym rodzajem punktów.

### Przewagi i Utrudnienia poza Bilansem

Efekty trwale lub jednoznacznie związane z konkretnym działaniem działają wyłącznie w opisanych warunkach, np.:

- „Przewaga do pierwszego ataku wręcz w walce.”
- „Przewaga do ataków wykonywanych pięściami.”
- „Utrudnienie do strzałów na daleki dystans.”

Takie efekty **nie trafiają do uniwersalnego Bilansu**, chyba że opis wyraźnie mówi o **otrzymaniu Przewagi lub Utrudnienia**. Dotyczy to zarówno warunków pilnowanych przez gracza, jak i Przewag lub Utrudnień dodawanych jako aktywne efekty postaci. Ich zastosowanie i czas trwania wynikają z opisu.

Przewagi i Utrudnienia spoza Bilansu doliczasz **niezależnie od wyniku Bilansu i jego limitu 2 punktów**. Nie usuwają punktów z Bilansu. Każda taka Przewaga daje **+K6**, a Utrudnienie **-K6**; duży efekt odpowiada dwóm takim kościom.

**Przykład.** Bilans zapewnia **2 Przewagi**, a postać ma dodatkową Przewagę do ataków pięściami. Atak pięściami otrzymuje łącznie **+3K6**, ale z Bilansu znikają tylko **2 punkty**. Jeśli zamiast dodatkowej Przewagi postać ma niezależne Utrudnienie, rzut otrzymuje **+2K6 - K6**, a Bilans nadal zużywa 2 Przewagi.

### Skrót mechaniki

**Przewaga = +1 do Bilansu. Utrudnienie = -1 do Bilansu.** Przeciwne punkty redukują się automatycznie. Najbliższa odpowiednia akcja lub reakcja zużywa maksymalnie 2 punkty i otrzymuje **±K6 lub ±2K6**. Reszta pozostaje na później, a Bilans zeruje się po walce. Efekty przypisane do konkretnych działań i niezależne efekty postaci rozliczasz dodatkowo, zgodnie z ich opisami.

## Mobilność

### Ruch podstawowy

W swojej turze możesz poruszyć się bez wydawania akcji. Bazowy ruch wynosi **4 heksy**, a dla **Juggernauta 3 heksy**.

Zręczność (ZRE) po modyfikatorach wpływa na zasięg ruchu. Aplikacja dzieli ją przez 2, zaokrągla wynik w dół i dodaje go do ruchu. Przykładowo **ZRE 4** daje **+2 heksy**, a **ZRE -1** skraca ruch o **1 heks**. Na wynik wpływają też modyfikatory Mobilności, np. z rasy lub aktywnych efektów.

### Przyspieszenie i sprint

| Działanie | Koszt | Dodatkowy ruch |
| --- | --- | --- |
| Przyspieszenie | 0,5 akcji | Połowa zwykłego ruchu, zaokrąglona w górę |
| Sprint | 1 akcja | Tyle samo heksów, ile wynosi zwykły ruch |

**Przykład.** Przy bazie 4 heksów i ZRE 4 Twój zwykły ruch wynosi **6 heksów**. Przyspieszenie zwiększa go do **9**, a sprint do **12 heksów**.

Efekty mogą skrócić ruch, narzucić maksymalny zasięg lub zablokować poruszanie się. Narzucony limit obowiązuje także przy przyspieszeniu i sprincie. Utrudnienia terenowe, np. błoto lub woda, rozliczacie przy stole.

## Umiejętności

W katalogu znajdziesz kategorie **Magia**, **Zwarcie**, **Dystansowe**, **Zwinność**, **Edukacja**, **Natura**, **Ekwipunek** i **Inne**.

Część umiejętności jest uniwersalna, a pozostałe są dostępne dla określonych klas. W edycji postaci sprawdzisz, których umiejętności Twoja klasa może się nauczyć za punkty umiejętności. Dodatkowe zasady magii znajdziesz w rozdziale [Nadwyżka INT](../nadwyzka-int/).

### Użycia w walce

Umiejętności z limitem mają określoną liczbę użyć na walkę. W trakcie walki użycia zwykle się nie odnawiają. Jeśli opis umiejętności przewiduje wyjątek, stosuj jego zasady.

Po kliknięciu **Zakończ walkę** aplikacja przywraca pełną pulę użyć wszystkich umiejętności z limitem, zarówno magicznych, jak i pozostałych. Liczba użyć odnawia się do wartości przewidzianej dla aktualnego poziomu danej umiejętności.

### Koszt akcji

Po użyciu umiejętności aplikacja zużywa jedno użycie, jeśli obowiązuje limit. W trakcie walki automatycznie odejmuje też koszt z puli **Akcji**. Umiejętność za pół akcji zmniejsza pulę o **0,5**.

W formularzu ataku możesz skorygować AP przed zatwierdzeniem. Jeśli umiejętność wymaga wyłącznie testu celności, wpisz końcowy wynik CEL po uwzględnieniu modyfikatorów. Aplikacja porówna go z wymaganym CEL i pokaże wynik trafienia.

## Przedmioty

### Zakładanie wyposażenia

Broń, pancerz i inne wyposażenie zakładasz na **karcie postaci**. Wybierz odpowiednie miejsce, np. rękę, miejsce przy pasie albo miejsce na napierśnik. Większość pozostałych przedmiotów nosisz w **Ekwipunku**.

Broń dwuręczna zwykle zajmuje obie ręce. Jeśli nosisz ją jako broń zapasową, zajmuje oba miejsca przy pasie. **Wojskowe przeszkolenie** pozwala trzymać tarczę razem z dwuręczną bronią drzewcową o zasięgu 3 heksów.

### Używanie i przekazywanie

Jeśli przedmiot ma w Ekwipunku przycisk **Użyj**, kliknij go, aby zastosować opisany efekt. Niektóre przedmioty, np. część łupów, służą głównie do sprzedaży. Przedmiot możesz też przekazać innej postaci przez **Przekaż do innego gracza**, o ile zasady przedmiotu na to pozwalają.

Przedmioty zużywalne mogą mieć kilka użyć. Przycisk pokazuje, ile ich pozostało, gdy jest ich więcej niż jedno. Po ostatnim użyciu egzemplarz znika z Ekwipunku. Osobne zasady czytania znajdziesz w rozdziale [Książki](../ksiazki/).

### Puste naczynia

Po wypiciu niektórych napojów lub mikstur w Ekwipunku zostaje **Pusta buteleczka** albo **Pusty bukłak**. Jeżeli przy naczyniu widzisz przycisk **Napełnij wodą**, użyj go przy dostępnym źródle wody. Aplikacja zamieni puste naczynie na pełne. Dostęp do źródła ustalacie przy stole.

### Umiejętności przedmiotów

Przedmioty mogą **nadawać nowe umiejętności lub ulepszać umiejętności postaci niezależnie od jej klasy**. Korzyść działa tak długo, jak przedmiot znajduje się we właściwym miejscu:

- **Pancerz** musi być założony na ciało.
- **Broń** musi być trzymana w slocie ręki.

Przeniesienie przedmiotu na pas lub do Ekwipunku odbiera dostęp do nadawanej przez niego umiejętności albo jej ulepszenia. Umiejętność poznana przez postać niezależnie od przedmiotu pozostaje dostępna na swoim zwykłym poziomie.

**Przykład.** Różdżka nadająca **Kulę ognia na 2. poziomie** pozwala używać tego czaru nawet **berserkerowi**, dopóki trzyma ją w slocie ręki. Po przełożeniu różdżki na pas lub do Ekwipunku berserker traci dostęp do czaru nadawanego przez różdżkę.

Umiejętność z przedmiotu ma **taką samą liczbę ładunków jak ta sama umiejętność na tym samym poziomie zdobyta w zwykły sposób**. Schowanie przedmiotu i ponowne założenie go lub wzięcie do ręki **nie odnawia ładunków**. Ponownie udostępniona umiejętność zachowuje liczbę pozostałych użyć; ładunki odnawiają się według zwykłych zasad danej umiejętności.

Po wykorzystaniu jednorazowej właściwości przedmiotu możesz kliknąć jej opis na karcie postaci, aby go przekreślić. Ponowne kliknięcie przywraca opis. To znacznik na otwartej karcie postaci, który znika po jej odświeżeniu.

## Broń

### Wytrzymałość a obrażenia

Im bardziej zużyta broń, tym mniej obrażeń zadaje. Aplikacja mnoży obrażenia ataku przez aktualny procent Wytrzymałości broni i zaokrągla końcowy wynik do najbliższej liczby całkowitej. Połówki zaokrągla w górę.

**Procent Wytrzymałości = obecna Wytrzymałość ÷ maksymalna Wytrzymałość × 100%**

**Obrażenia po zużyciu broni = obrażenia ataku × obecna Wytrzymałość ÷ maksymalna Wytrzymałość**, z zaokrągleniem końcowego wyniku do najbliższej liczby całkowitej.

**Przykład.** Atak za **100 obrażeń** przy **63% Wytrzymałości** zada **63 obrażenia**. Atak za **1 obrażenie** przy **90% Wytrzymałości** daje **0,9**, czyli **1 obrażenie** po zaokrągleniu.

### Poziom broni

Broń dzieli się na tiery **T1-T6**. W obrębie podobnych broni wyższy tier zwykle oznacza większe obrażenia, wyższą wagę i wyższą cenę. Dokładne wartości sprawdzisz na karcie przedmiotu.

Koszt naprawy zależy od ceny broni i stopnia jej zużycia. Przy takim samym procentowym zużyciu droższa broń ma wyższy bazowy koszt naprawy.

## Pancerz

Przy trafieniu w jedną część ciała aplikacja bierze pod uwagę pancerz założony właśnie w tym miejscu. Trafienie w tors rozliczasz z pancerzem napierśnika, a trafienie w głowę z pancerzem nakrycia głowy. Zasady trafień oraz obrażeń całego ciała są w rozdziale [Ataki w części ciała](../ataki-w-czesci-ciaa/).

### Części wyposażenia

| Miejsce | Przykładowe wyposażenie |
| --- | --- |
| Głowa | Hełm, czapka, kapelusz, kaptur |
| Tors | Napierśnik, przeszywanica, koszula, tunika, kolczuga |
| Ręce | Karwasze, rękawice, rękawy |
| Nogi | Buty, nogawice |
| Amulet | Naszyjnik, pierścień, bransoleta |
| Akcesoria | Płaszcz, peleryna, kaptur, gorget |

O przeznaczeniu przedmiotu decyduje miejsce wskazane na jego karcie. Przykładowo jeden kaptur może zajmować miejsce na głowie, a inny miejsce na akcesoria.

### Waga i tier

Kategorie wagowe od najlżejszej do najcięższej to **Lekkie**, **Lekkie+**, **Średnie**, **Średnie+** i **Ciężkie**. Klasa wyznacza najwyższą kategorię, jaką postać może nosić na głowie, torsie, rękach i nogach. Jeśli limit klasy to **Średnie**, możesz założyć również pancerz Lekki lub Lekki+.

Elementy pancerza mają też tiery **T1-T6**. Waga założonego pancerza wlicza się do udźwigu i wpływa na kary do Zręczności (ZRE) i Celności (CEL). Szczegóły są w rozdziale [Udźwig](../udzwig/).

### Wytrzymałość a ochrona

Każdy element pancerza ma własną Wytrzymałość. Jego maksymalna wartość wynosi:

**Maksymalna Wytrzymałość = bazowy Pancerz elementu × 50**

Element dający **5 Pancerza** ma więc **250 maksymalnej Wytrzymałości**. Dopóki Wytrzymałość jest większa od zera, aktualną ochronę obliczasz następująco:

**Aktualny Pancerz = zaokrąglenie w dół(obecna Wytrzymałość ÷ 50) + 1**, najwyżej do bazowej wartości Pancerza elementu. Przy **0 Wytrzymałości** element daje **0 Pancerza**.

| Obecna Wytrzymałość elementu o bazowym Pancerzu 5 | Aktualny Pancerz |
| --- | --- |
| 200-250 | 5 |
| 150-199 | 4 |
| 100-149 | 3 |
| 50-99 | 2 |
| 1-49 | 1 |
| 0 | 0 |

**Przykład.** Pancerz o maksymalnej Wytrzymałości **250** i obecnej **123** daje **3 Pancerza**. Jego ochrona spadnie do **2 Pancerza**, gdy Wytrzymałość spadnie poniżej **100**. Każdy element przeliczaj osobno według jego aktualnego stanu.

### Naprawa

Zużyty pancerz może chronić słabiej. W mieście, które oferuje usługę **Naprawa**, wybierz postać i przedmiot do naprawy. Możesz naprawić zarówno założony pancerz, jak i element schowany w ekwipunku.

Aplikacja pokazuje cenę przed naprawą. Zależy ona od wartości przedmiotu, stopnia zużycia i Charyzmy postaci. Po opłaceniu naprawy przedmiot odzyskuje pełną Wytrzymałość.

### Pancerz wierzchowca

Na karcie postaci najpierw załóż wierzchowca, a potem wybierz dla niego zbroję w miejscu **Pancerz wierzchowca**. Ochrona zbroi dolicza się do własnego pancerza zwierzęcia. Zbroja ma osobną Wytrzymałość i można ją naprawić w mieście tak jak inne elementy pancerza.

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

## Napojenie i Nasycenie

**Napojenie** pokazuje, ile postaci zostało wody, a **Nasycenie** ile zapasu z jedzenia. Oba wskaźniki mieszczą się między **0% a 100%**.

### Zużycie w walce

Potwierdzony atak, parowanie, unik, blok tarczą, przeładowanie, użycie umiejętności oraz przyspieszenie lub sprint kosztują po **1 punkcie Napojenia i Nasycenia**. Aplikacja odejmuje je przy zatwierdzeniu działania, także gdy atak chybi. Zwykły ruch i ręczna korekta licznika akcji pozostawiają te wskaźniki bez zmian.

### Głód i pragnienie

Przy **20% lub mniej** Nasycenia postać odczuwa **Głód**, a przy **20% lub mniej** Napojenia odczuwa **Pragnienie**. Każdy z tych stanów daje jedno dodatkowe **Utrudnienie (-K6)** do testów akcji i reakcji. Jeśli oba występują naraz, odejmij wyniki **dwóch K6**. Stan ustępuje po podniesieniu odpowiedniego wskaźnika powyżej 20%. W pozostałych testach poza formularzem ataku lub reakcji uwzględnij te kości przy stole.

Jeśli wskaźnik miałby spaść poniżej zera, zostaje na zerze, a brakujące punkty odejmujesz od PŻ. **Przykład.** Masz 2% Napojenia i tracisz 5 punktów. Napojenie spada do zera, a postać traci 3 PŻ.

Jeśli poza walką przez głód lub pragnienie postać spadnie do **0 PŻ**, traci przytomność. Moment wybudzenia ustalacie przy stole. Po wybudzeniu postać ma **K4 PŻ**. Jeśli postać gracza spadnie do 0 PŻ w trakcie walki, zastosuj zasady [Wykrwawiania](../wykrwawianie/).

### Jedzenie, picie i awans

Użyj jedzenia lub napoju z ekwipunku, żeby uzupełnić odpowiedni wskaźnik. Posiłki zamówione do spożycia na miejscu w karczmie aplikacja rozlicza od razu.

Za każdy zdobyty poziom aplikacja odejmuje **20 punktów Napojenia i 20 punktów Nasycenia**. Karty postaci zwierzęcych są zwolnione z tego kosztu.

### Spędzenie nocy

Po nocy tracisz tyle samo punktów Napojenia co Nasycenia. Wysokość utraty zależy od tego, jak spędzisz noc.

| Sposób spędzenia nocy | Utrata każdego wskaźnika |
| --- | --- |
| Nocleg w Szopie | 40 punktów |
| Kiepski Pokój | 30 punktów |
| Zwykły Pokój | 15 punktów |
| Dobry Pokój | 5 punktów |
| Luksusowy Pokój | 0 punktów |
| Spanie pod gołym niebem | 50 punktów |
| Noc bez snu | 70 punktów |

Nocleg w karczmie rozlicza aplikacja. Po spaniu pod gołym niebem lub nocy bez snu gracze sami odejmują podaną liczbę punktów od Napojenia i od Nasycenia.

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

## Gry karczemne

Partie rozgrywacie przy stole. Do zakładów używacie **Monety** na swoich kartach postaci.

### Karczmy, gry i stawki

MG ustala typ lokalu oraz to, czy w danej scenie jest wolny stół i można znaleźć przeciwników. Wielkość miejscowości pomaga dobrać lokal. W dużym mieście może działać zarówno mała karczma, jak i salon gry.

| Lokal | Dostępne gry | Kość | Minimalna stawka | Maksymalna stawka | Prowizja właściciela |
| --- | --- | --- | --- | --- | --- |
| Mała karczma | Kości, jeśli znajdzie się drugi chętny | K6 | 1 × wynik | 2 × wynik | Bez prowizji |
| Gospoda przy trakcie | Kości przez cały dzień. Blackjack wieczorem, gdy jest co najmniej dwóch chętnych | K10 | 1 × wynik | 3 × wynik | Kości 0%, blackjack 2-3% |
| Karczma miejska | Kości i blackjack, gdy lokal jest otwarty. Poker z wymianą wieczorem przy czynnym stole karcianym | K10 | 2 × wynik | 5 × wynik | Kości 0%, poker 5%, blackjack 2-3% |
| Salon gry | Blackjack i poker z kartami wspólnymi w godzinach gry. Kości przy prywatnym stoliku, jeśli obsługa go udostępni | K20 | 5 × wynik | 10 × wynik | Poker 5%, blackjack 3%, kości 0-5% zależnie od organizacji stolika |

Przed pierwszą partią przy danym stole MG rzuca raz kością wskazaną dla lokalu. Ten sam wynik podstawia do obu limitów stawek i używa go do końca sceny. Jeśli w gospodzie przy trakcie na K10 wypadnie **7**, można zagrać o **7-21 monet od osoby**. Domyślny budżet każdego przeciwnika prowadzonego przez MG wynosi **dwukrotność maksymalnej stawki**, czyli w tym wypadku 42 monety. Zmienia się po każdej partii.

Przed rzutami lub rozdaniem kart uzgodnijcie jedną stawkę w pełnych monetach w granicach limitu. Każdy uczestnik wpłaca tyle samo i musi mieć na to środki. MG ogłasza wysokość prowizji przed wpłatą. Jeśli tabela podaje przedział, MG wybiera stawkę w jego granicach.

Przy wypłacie właściciel pobiera prowizję od **całej puli**, zaokrąglając ją w dół do **0,1 monety**. Wygrany bierze resztę. Przy remisie zwycięzcy dzielą wypłatę możliwie po równo z dokładnością do 0,1 monety. Ewentualną resztę rozdajcie po 0,1 monety w kolejności gry, od pierwszego ze zwycięzców. Gdy zasady nakazują zwrot wpłat, każdy odzyskuje pełną wpłatę.

**Przykład.** Cztery osoby grają w pokera w karczmie miejskiej i wpłacają po 15 monet. Z puli **60 monet** właściciel zatrzymuje **3 monety** prowizji (5%), a zwycięzca dostaje **57 monet**.

Do rzutów w Kościach i testów oszustwa stosuj premie, kary i przerzuty zgodnie z opisem efektu lub umiejętności. Okoliczności dotyczące danego testu rozliczacie jako **+K6 za Przewagę** i **−K6 za Utrudnienie**. Partie odbywają się poza walką, więc nie korzystają z [Bilansu Przewagi i Utrudnień](../przewaga-i-utrudnienie/). Wartości kart wynikają z zasad danej gry.

### Kości

Gra dla **dwóch osób**. Każdy rzuca **K100**, a wygrywa wyższy wynik. Przy remisie obaj rzucają **K20** i porównują wyniki dogrywki. Powtarzają dogrywkę aż do rozstrzygnięcia.

Po ujawnieniu K100, przed ustaleniem zwycięzcy lub rozpoczęciem dogrywki, każdy może raz potajemnie zgłosić MG próbę podmiany rzutu. Obaj podejmują tę decyzję przed rozliczeniem prób. Oszukujący rzuca **K20 + Zręczność (ZRE)**, a przeciwnik rzuca **K20 + Spostrzegawczość (SPO)**. Użyjcie wartości po modyfikatorach.

- **Wyższy wynik oszukującego** pozwala mu przerzucić K100. Nowy wynik zastępuje poprzedni, nawet jeśli jest niższy.
- **Remis lub wyższy wynik obserwatora** oznacza, że dostrzega próbę. Wynik K100 się nie zmienia. Obserwator może zignorować próbę, zgłosić ją obsłudze albo zażądać unieważnienia partii. MG rozstrzyga reakcję obsługi.

Jeśli obaj próbują oszukać, wykonajcie dwa osobne testy. Po rozliczeniu obu prób i reakcji na wykrycie porównajcie ostateczne wyniki K100, o ile partia nadal trwa.

### Blackjack

Gra dla **2-6 osób** jedną talią zawierającą **52 zwykłe karty, dwa Jokery, jedną Pustą Kartę i jedną Czarną Kartę**. Każdy dostaje dwie zakryte karty. W swojej kolejce może dobierać po jednej albo spasować. Kończy dobieranie, gdy skończy się talia lub gdy suma przekracza **21** nawet po policzeniu asów po 1. Gdy wszyscy skończą dobierać, przejdźcie do sprawdzenia kart. Po rozliczeniu kart specjalnych wygrywa największa suma do **21** włącznie. Jeśli wszyscy przekroczą 21, każdy odzyskuje swoją wpłatę.

- **2-10** mają wartość z karty. **Walet, dama i król** są warte po 10.
- **As** ma wartość **1 albo 11**. Wybierz wartości asów tak, żeby uzyskać najwyższą sumę do 21.

#### Karty specjalne

Karty specjalne rozliczcie w podanej kolejności. Ich efekty mogą przywrócić do gry rękę, która wcześniej przekroczyła 21.

1. **Joker** jest wart 0. Przed odkryciem rąk jego właściciel wybiera jedno z dwóch zagrań. Jeśli ma oba Jokery, używa ich w ten sam sposób i rozlicza efekt każdego osobno.

    - **Dobranie.** Wyłóż całą rękę wraz z Jokerem. Wybrany przez Ciebie przeciwnik musi dobrać jedną losową kartę z talii i wyłożyć ją do sprawdzenia. Jeśli talia jest pusta, pomiń dobieranie.
    - **Odrzucenie.** Wyłóż samego Jokera lub oba Jokery. Za każdego z nich wskaż przeciwnika, który wybiera w ciemno jedną z Twoich zakrytych kart. Odrzuć wybrane karty bez rozliczania ich efektów, a potem odkryj pozostałe karty. Możesz wybrać to zagranie również po przekroczeniu 21, jeśli masz co najmniej jedną zakrytą kartę do odrzucenia za każdego wyłożonego Jokera.

    Najpierw rozliczcie wszystkie odrzucenia. Potem, gdy wszystkie pozostałe karty są odkryte, rozliczcie dobrania w kolejności graczy. Jeśli w ten sposób dobierzecie Jokera, rozliczcie jego efekt dobrania. Pustą lub Czarną Kartę dobraną w ten sposób rozliczcie w następnym właściwym kroku.

2. **Pusta Karta** przyjmuje wynik rzutu wybraną przez właściciela kością K4, K6, K8, K10, K12 lub K20.
3. **Czarna Karta** jest warta 0. Niszczy kartę o największej wartości spośród wszystkich kart wyłożonych na stół do sprawdzenia. Jeśli kilka kart ma tę samą najwyższą wartość, niszczy je wszystkie. Na potrzeby tego efektu każdy as jest wart 11, a Pusta Karta ma wylosowaną wartość. Zniszczone karty wypadają z punktacji.

### Poker

W obu wariantach gra **2-5 osób** jedną talią 52 kart. Wygrywa gracz z najsilniejszym układem pięciu kart.

#### Karczma miejska - poker z wymianą

Każdy dostaje **pięć zakrytych kart**. W swojej kolejce może raz wymienić dowolną liczbę kart na tyle samo nowych. Odrzucone karty odkłada się na bok. Następnie wszyscy odkrywają swoje ręce.

#### Salon gry - poker z kartami wspólnymi

Każdy dostaje **dwie zakryte karty**, a krupier wykłada **trzy wspólne karty** zakryte na stole. Przy sprawdzeniu krupier odkrywa wszystkie trzy naraz, a gracze pokazują swoje karty. Każdy tworzy układ z obu kart z ręki i wszystkich trzech kart wspólnych.

#### Układy kart

| Układ od najsilniejszego | Karty |
| --- | --- |
| Poker | Pięć kolejnych kart w jednym kolorze |
| Kareta | Cztery karty tej samej wartości |
| Full | Trójka i para |
| Kolor | Pięć kart tego samego znaku, np. pięć kierów |
| Strit | Pięć kolejnych kart |
| Trójka | Trzy karty tej samej wartości |
| Dwie pary | Dwie pary różnych wartości |
| Para | Dwie karty tej samej wartości |
| Wysoka karta | Ręka bez powyższych układów |

Przy tym samym układzie porównajcie najpierw tworzące go wartości. Przy fullu najpierw liczy się trójka, przy dwóch parach najpierw wyższa para, a w stricie i pokerze najwyższa karta sekwencji. As jest najwyższy, ale może też otwierać sekwencję **A-2-3-4-5**, w której najwyższą kartą jest 5. Przy kolorze i wysokiej karcie porównajcie wszystkie karty od najwyższej. Przy parze, dwóch parach, trójce i karecie po porównaniu układu porównajcie pozostałe karty od najwyższej. Przy identycznych wartościach obowiązuje remis bez rozstrzygania według znaku karty.

## Mutacje

Postać może otrzymać mutację, która nadaje jej specjalną właściwość. Mutacje są fizycznymi zmianami ciała i utrzymują się po użyciu czarów oczyszczających.

Jeśli postać ma mutację, na jej karcie otwórz **Efekty → Mutacje**. Znajdziesz tam nazwy i opisy posiadanych mutacji.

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

## Plansza

### Oznaczenia i wysokość

Kamienie, drzewa i inne przeszkody mogą mieć podaną wysokość. Ich przydatność jako osłony zależy od [rozmiaru postaci](../rozmiar/).

| Oznaczenie | Znaczenie |
| --- | --- |
| Skośne kreski | Obszar niedostępny dla postaci |
| Pionowe kreski | Schody |
| Wielokolorowe linie | Tłum |
| Niebieskie pola | Woda |
| Zielone pola | Zarośla |

Na schodach postać stojąca wyżej ma **Przewagę** do akcji przeciw postaci stojącej niżej. Postać stojąca niżej ma **Utrudnienie** do akcji przeciw tej stojącej wyżej. Reakcje rozliczacie według zwykłych zasad.

### Tłum

W tłumie postać porusza się z **połową Mobilności**. Atakując z sąsiedniego heksu, rozliczasz trafienie na zwykłych zasadach. Z dalszej odległości wykonaj osobny rzut **K20 za każdy heks tłumu między atakującym a celem**, zaczynając od najbliższego atakującemu. Wynik **1-10** zatrzymuje atak na tym heksie i oznacza śmierć postronnej osoby z tłumu. Przy **11-20** przejdź do następnego heksu. Jeśli atak przejdzie przez cały tłum, rozlicz go wobec zamierzonego celu.

**Przykład.** Między atakującym a celem są trzy heksy tłumu. Jeśli na pierwszym wypadnie 14, a na drugim 8, atak zatrzymuje się na drugim heksie.

Tłum może ukryć postać o rozmiarze równym rozmiarowi osób w tłumie lub mniejszym. Jeśli ukryta postać zaatakuje, przeciwnicy poznają sektor, z którego zaatakowała. Sektor tłumu ma najwyżej **3 × 3 heksy**.

### Woda

| Głębokość | Ruch i skutki |
| --- | --- |
| 25 | Utrata jednej czwartej Mobilności |
| 50 | Utrata połowy Mobilności |
| 75 | Ruch do 1 heksu. **Pływanie** pozwala doliczyć premię do ruchu ze Zręczności. |
| 100 | Ruch do 1 heksu i **Tonięcie**. Z **Pływaniem** zachowujesz premię do ruchu ze Zręczności, unikasz Tonięcia, a w tej głębokości możesz wykonywać wyłącznie ruch. |

**Tonięcie** zadaje **K6 obrażeń ignorujących pancerz** na początku tury postaci. Na karcie postaci dodaj je w **Efektach**, a aplikacja poprosi o rzut przy rozliczaniu rundy. Po wyjściu z głębokiej wody usuń efekt.

### Zarośla

Gęste zarośla dzielicie na sektory o wymiarach do **5 × 5 heksów**. Kiedy ukryta postać zaatakuje z zarośli, przeciwnicy poznają sektor, z którego zaatakowała.

Wejście do sektora odsłania jego teren i przedmioty. Aby zauważyć ukryte postacie, wykonaj rzut **K20**. Podstawowy próg to **6**. Jeśli ukrywająca się postać ma premie do ukrywania, dodaj ich wyniki do progu. Przykładowo przy premiach K4 i K6 próg wynosi **6 + wynik K4 + wynik K6**. Dalsze przeszukanie sektora kosztuje **pełną akcję**.

### Wspinanie

W walce wejście na przeszkodę o wysokości własnej postaci kosztuje **cały ruch i pełną akcję**. Umiejętność **Niebywała zręczność** pozwala rozliczyć wspinanie w heksach ruchu.

| Poziom | Maksymalna wysokość przeszkody | Koszt ruchu |
| --- | --- | --- |
| 1 | Wysokość postaci | 1 heks |
| 2 | Dwie wysokości postaci | 2 heksy |
| 3 | Trzy wysokości postaci | 3 heksy |

Poza walką Niebywała zręczność daje Przewagę do wspinania i balansowania.

## Włamywanie

Przy otwieraniu zamka wykonaj test **K20 + ZRE + SPO**. Zamek otwiera się, jeśli wynik osiągnie próg trudności.

| Rodzaj zamka | Minimalny wynik |
| --- | ---: |
| Prosty | 15 |
| Zaawansowany | 20 |
| Magicznie wzmocniony | 25 |

Prosty zamek można próbować otworzyć odpowiednim narzędziem bez umiejętności włamywania. Nieudana próba niszczy użyty wytrych.

Umiejętności włamywania mogą dawać Przewagę przy prostych zamkach. Do próby otwarcia zamka zaawansowanego lub magicznie wzmocnionego potrzebna jest umiejętność pozwalająca otwierać zamki danego rodzaju.

## Ucieczka i pościg

Ucieczkę i pościg można rozegrać na **dwa sposoby**: przez serię testów statystyk albo na planszy.

### Standard - testy statystyk

Uciekający i goniący wykonują kolejne przeciwstawne testy:

**K20 + ZRE + stosowne modyfikatory**

Liczba testów oraz liczba wygranych potrzebnych uciekającemu do ucieczki **zależą od sytuacji**.

Gdy goniący uzyska **wyższy wynik** od uciekającego, obie postacie wykonują **test powalenia**:

- **Goniący:** K20 + SIŁ + stosowne modyfikatory.
- **Uciekający:** K20 + SIŁ + stosowne modyfikatory, z **Utrudnieniem do tego testu (-K6)**.

Jeśli goniący wygra także test powalenia, **łapie uciekającego**. Samo wygranie testu ZRE nie wystarcza do złapania. Jeśli próba powalenia się nie powiedzie, pościg trwa dalej. Uciekający ucieka, gdy wygra wymaganą w danej sytuacji liczbę testów.

W tym sposobie pościgu wykonujesz **wyłącznie testy statystyk**. Nie możesz używać aktywnych umiejętności postaci. Możesz natomiast korzystać z **umiejętności biernych**, np. **+K6 do testów związanych z Siłą**. Opis premii nie musi dosłownie wymieniać danej sytuacji. Szukaj pomysłowych zastosowań swoich umiejętności - jeśli potrafisz uzasadnić, jak pomagają w działaniu postaci, możesz dzięki nim zyskać przewagę.

### Plansza - ruch i zasady walki

Jeśli rozgrywacie pościg jako osobną sytuację, uciekający i goniący zaczynają na początku planszy. **Plansza może być pusta** - nie musi mieć narysowanego terenu ani przeszkód. W takim pościgu **najpierw rusza się uciekający, a potem goniący**.

Jeśli przeciwnik zacznie uciekać **w trakcie walki**, kontynuujecie ją normalnie, **w dotychczasowej kolejności tur**. Uciekający rusza z pola, na którym właśnie stał. Postać, która chce go gonić, także zaczyna ze swojego aktualnego pola. Nie przestawiacie postaci na początek planszy ani nie ustawiacie od nowa kolejności tur.

Obie postacie działają **tak jak podczas walki**. Mogą wydawać akcje na **przyspieszenie lub sprint**, korzystać z broni i używać umiejętności. Dotyczy to zarówno goniącego, jak i uciekającego. Koszty akcji i zasięgi ruchu opisują rozdziały [Akcje i półakcje w walce](../akcje-i-poakcje-w-walce/) oraz [Mobilność](../mobilnosc/).

- **Złapanie:** wystarczy, że goniący **wejdzie na heks zajmowany przez uciekającego**.
- **Ucieczka:** uciekający musi **przebyć całą długość planszy**, nie dając się złapać.

W trakcie takiego pościgu można próbować uszkodzić kończyny przeciwnika, zatrzymać go umiejętnością albo go zabić. Stosuj zwykłe zasady ataków, reakcji, obrażeń i efektów.

Ten sposób przyda się szczególnie wtedy, gdy przeciwnik **zacznie uciekać w trakcie walki**, ale można go używać również w innych sytuacjach pościgu.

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

Gdy używasz umiejętności magicznej, odejmij od bazowej Inteligencji (INT) postaci minimum INT wymagane na używanym poziomie umiejętności. Dodatnia różnica to **Nadwyżka INT**. Jeśli postać przewyższa wpisane wymaganie INT, aplikacja pokazuje dostępne bonusy w formularzu ataku albo w szczegółach umiejętności.

Wzmocnienie z Nadwyżki INT wybierasz i rozliczasz przy stole.

### Siła wzmocnienia

| Nadwyżka INT | Wzmocnienie przed uwzględnieniem limitu poziomu |
| --- | --- |
| 0 | Brak |
| 1-2 | Lekkie |
| 3-4 | Średnie |
| 5 lub więcej | Duże, a na poziomie 4 **Potężne** |

Poziom umiejętności ogranicza siłę wzmocnienia. Na **poziomie 1** maksimum to Lekkie, na **poziomie 2** Średnie, na **poziomie 3** Duże, a na **poziomie 4** Potężne.

### Co wzmacnia zaklęcie?

Zastosuj jeden bonus pasujący do głównego efektu zaklęcia. Poniższe wartości odpowiadają kolejno wzmocnieniu **Lekkiemu, Średniemu, Dużemu i Potężnemu**.

| Główny efekt zaklęcia | Lekkie | Średnie | Duże | Potężne |
| --- | --- | --- | --- | --- |
| Obrażenia | +K4 | +K6 | +K8 | +K10 |
| Kontrola, klątwa lub iluzja | -1 do obrony | -2 do obrony | -3 do obrony | -4 do obrony |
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

## Wykrwawianie

Gdy **postać gracza spadnie w trakcie walki do 0 PŻ**, nie ginie automatycznie. Pada nieprzytomna na ziemię i zaczyna się **wykrwawiać**.

Jej miejsce w kolejności tur **nie zmienia się**. Gdy przychodzi jej tura, gracz rzuca **K20**, aby sprawdzić, czy stan postaci się pogarsza, czy poprawia.

### Rzuty na wykrwawianie

Zliczaj osobno **udane i nieudane próby**:

| Wynik K20 | Co się dzieje? |
| --- | --- |
| 1 | Stan gwałtownie się pogarsza. Zapisz **2 nieudane próby**. |
| 2-10 | Postać krwawi coraz mocniej. Zapisz **1 nieudaną próbę**. |
| 11-19 | Postać powoli się stabilizuje. Zapisz **1 udaną próbę**. |
| 20 | Postać **odzyskuje przytomność**. Rzuć **K4** - tyle PŻ odzyskuje. |

**3 nieudane próby oznaczają [śmierć postaci](../smierc-postaci/).** Przy **3 udanych próbach postać jest ustabilizowana**: pozostaje nieprzytomna do końca walki, ale nie umiera z wykrwawienia. Wyjątkiem jest wybudzenie się po wyrzuceniu 20, opisane poniżej.

### Pomoc sojusznika

Inny **przytomny gracz**, którego postać **stoi obok wykrwawiającego się**, może poświęcić **1 akcję na stabilizację**. Taka pomoc daje **1 automatycznie udaną próbę**, tak jak wynik powyżej 10 na K20. Nie trzeba wykonywać rzutu.

Jedna taka pomoc nie musi wystarczyć do pełnej stabilizacji - postać potrzebuje łącznie **3 udanych prób**.

### Rzuty po ustabilizowaniu

Gracz ustabilizowanej postaci **może, ale nie musi**, dalej rzucać K20 w jej turze. W tych rzutach znaczenie mają już tylko dwa wyniki:

- **20:** postać budzi się i odzyskuje **K4 PŻ**.
- **1:** postać ponownie zaczyna się wykrwawiać. Rozpocznij cały proces **od początku**, z wyzerowanymi udanymi i nieudanymi próbami.

Pozostałe wyniki nie zmieniają stanu ustabilizowanej postaci. Dalsze rzuty dają więc szansę na wybudzenie, ale niosą też ryzyko ponownego wykrwawiania.

## Śmierć postaci

**Śmierć postaci jest definitywna.** W tej wersji gry przy śmierci nie ma **Athel Khene** ani powrotu poległej postaci.

Jeśli Twoja postać umrze, **stwórz nową albo wybierz inną, którą masz już przygotowaną**. Nowa postać zaczyna na **poziomie 0**.

### Co dzieje się z postępem i dobytkiem?

Postęp poległej postaci **nie przechodzi na nową postać**. Dotyczy to doświadczenia, przedmiotów, zwierząt i pozostałego dorobku. **EXP postaci, jej zwierząt, form i innych powiązanych kart przepada definitywnie.**

Reszta drużyny może zabrać przedmioty poległego towarzysza. **Nie ma jednak obowiązku oddawać ich nowej postaci tego samego gracza.** Odzyskanie części dobytku w ten sposób zależy od tego, co wydarzy się w rozgrywce i co postanowią pozostali gracze.

### Śmierć całej drużyny

Zasada definitywnej śmierci obowiązuje także wtedy, gdy **cała drużyna zginie naraz**. Ustalcie wtedy przy stole, jak i od którego momentu kontynuować grę nowymi postaciami - czy od tego samego, czy od innego momentu rozgrywki.

### Zapasowa postać

Warto rozważnie podejmować decyzje, aby pochopnie nie stracić swojej postaci. Dobrze też mieć **przygotowaną postać zapasową albo przynajmniej pomysł na nią**. Dzięki temu po śmierci głównej postaci szybciej wrócisz do rozgrywki.

## Udźwig

### Łączny udźwig

Do łącznego udźwigu liczy się **wszystko, co postać ma przy sobie**, w tym **założony pancerz i broń**. Broń zajmuje udźwig również wtedy, gdy trzymasz ją w ręku, masz ją przy pasie lub nosisz na plecach. Do limitu wlicza się też cała zawartość ekwipunku.

Przy **Sile (SIŁ) równej 0** możesz nosić **30 kg**. Każdy punkt Siły powyżej zera zwiększa limit o **7,5 kg**, a każdy punkt poniżej zera zmniejsza go o tyle samo.

Do limitu doliczają się premie do udźwigu, np. z torby lub wierzchowca. Jeśli po doliczeniu premii wynik jest niższy niż **10 kg**, Twój limit wynosi **10 kg**.

**Przykład.** Przy Sile 2 Twój limit to 45 kg. Torba dająca dodatkowe 5 kg podnosi go do 50 kg.

| SIŁ | Udźwig bez dodatkowych premii |
| --- | --- |
| -3 | 10 kg |
| -1 | 22,5 kg |
| 0 | 30 kg |
| 1 | 37,5 kg |
| 2 | 45 kg |
| 4 | 60 kg |
| 6 | 75 kg |
| 8 | 90 kg |

Dodatkowy udźwig mogą zapewnić wierzchowiec (także poza slotem wierzchowca), juki założone na wierzchowca, pasy będące akcesoriami, niektóre założone pancerze oraz torby. W ekwipunku możesz mieć maksymalnie **dwie torby** naraz.

### Kary za wagę założonego wyposażenia

Aplikacja oblicza kary z wagi założonego pancerza (w tym hełmu, rękawic i butów), amuletu i przedmiotów przy pasie. Przedmioty w rękach i przedmiot w slocie akcesoriów liczą się wyłącznie do łącznej wagi.

- **-1 ZRE** za każde pełne **6 kg**.
- **-1 CEL** za każde pełne **15 kg**.

Niektóre klasy mają własne modyfikatory tych kar.

**Przykład.** Twój pancerz i przedmioty przy pasie ważą 18 kg, a broń w ręku waży 2 kg. Do udźwigu liczy się **20 kg**. Bez modyfikatorów klasy kary od **18 kg** wynoszą **-3 ZRE** i **-1 CEL**.

## Handel

### Jak charyzma wpływa na ceny?

Gra bierze pod uwagę charyzmę postaci po uwzględnieniu modyfikatorów z wyposażenia i efektów.

| Charyzma | Zakup, leczenie i naprawa | Sprzedaż |
| --- | --- | --- |
| Każdy punkt powyżej zera | Płacisz o 2% mniej | Dostajesz o 4% więcej |
| Każdy punkt poniżej zera | Płacisz o 2% więcej | Dostajesz o 4% mniej |

**Przykład.** Przy charyzmie **-3** zapłacisz **106 monet** za zakup o cenie wyjściowej 100 monet. Jeśli wyjściowa kwota sprzedaży wynosi 100 monet, dostaniesz **88 monet**.

Korekta ceny zależy od kwoty wyjściowej. Gra zaokrągla ją do 0,1 monety przy zakupie, leczeniu i naprawie oraz do pełnej monety przy sprzedaży.
