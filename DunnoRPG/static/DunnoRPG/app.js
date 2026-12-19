
//Still in need to ignore values set by races(for example if race has -1 of int it doesn't take point when changed to 0)
class CharacterCreation{
    constructor() {}
    static pointsToUse = 10
    races(){
        const race = document.getElementById('id_race')
        const int = document.getElementsByTagName('label')[3]
        const sil = document.getElementsByTagName('label')[4]
        const zre = document.getElementsByTagName('label')[5]
        const char = document.getElementsByTagName('label')[6]
        const cel = document.getElementsByTagName('label')[7]
    
        const raceAttributes = {
            'Leśne Elfy (Athel Loren)': { int: '-1', sil: '+0', zre: '+2', char: '-2', cel: '+1', p: 10 },
            'Niziołek': { int: '+0', sil: '-2', zre: '+3', char: '-1', cel: '+0', p: 10 },
            'Gnom': { int: '+0', sil: '-2', zre: '+2', char: '+0', cel: '+0', p: 10 },
            'Półork': { int: '-2', sil: '+2', zre: '+1', char: '-2', cel: '+1', p: 10 },
            'Półelf': { int: '+0', sil: '-1', zre: '+1', char: '-1', cel: '+1', p: 10 },
            'Ogr': { int: '-2', sil: '+4', zre: '-2', char: '+0', cel: '+0', p: 10 },
            'Satyr': { int: '0', sil: '+1', zre: '+1', char: '-2', cel: '+1', p: 10 },
            'Wysokie Elfy (Asurii)': { int: '+0', sil: '-1', zre: '+1', char: '-3', cel: '+2', p: 10 },
            'Ork': { int: '-3', sil: '+3', zre: '-1', char: '+0', cel: '+0', p: 10 },
            'Goblin': { int: '+1', sil: '-2', zre: '+1', char: '+0', cel: '+0', p: 10 },
            'Krasnolud': { int: '+1', sil: '-0', zre: '-2', char: '+0', cel: '+1', p: 10 },
            'Człowiek(Kislev)': { int: '-2', sil: '+1', zre: '+0', char: '+1', cel: '+0', p: 10 },
            'Człowiek(Imperium)': { int: '+1', sil: '+0', zre: '+0', char: '+0', cel: '+0', p: 11 },
            'Człowiek(Bretonnia)': { int: '-2', sil: '+1', zre: '+1', char: '+0', cel: '+0', p: 10 },
            'Wampir': { int: '+1', sil: '-1', zre: '+0', char: '+0', cel: '+0', p: 10 },
          }
    
        race.addEventListener("change", function() {
            int.innerHTML = "INT:";
            sil.innerHTML = "SIŁ:";
            zre.innerHTML = "ZRE:";
            char.innerHTML = "CHAR:";
            cel.innerHTML = "CEL:";

            const selectedRace = race.value;
            const attributes = raceAttributes[selectedRace];
            console.log(attributes.int)
            int.innerHTML = "("+attributes.int+") "+int.innerHTML;
            sil.innerHTML = "("+attributes.sil+") "+sil.innerHTML;
            zre.innerHTML = "("+attributes.zre+") "+zre.innerHTML;
            char.innerHTML = "("+attributes.char+") "+char.innerHTML;
            cel.innerHTML = "("+attributes.cel+") "+cel.innerHTML;
            CharacterCreation.pointsToUse = attributes.p;
            document.getElementById('points_left').innerHTML = CharacterCreation.pointsToUse
          });
    
    }

    count_points(){
        const fields = document.querySelectorAll("input[type='number']");
        const int = parseInt(document.getElementById('id_INT').value)
        const sil = parseInt(document.getElementById('id_SIŁ').value)
        const zre = parseInt(document.getElementById('id_ZRE').value)
        const char = parseInt(document.getElementById('id_CHAR').value)
        const cel = parseInt(document.getElementById('id_CEL').value)
        let pointsLeft = document.getElementById('points_left')
        let pointsArray = [0,0,0,0,0]
    
        for (let i = 0; i < fields.length; i++) {
            fields[i].addEventListener("input", () => {
                if (fields[i].value !== '') {
                    pointsArray[i] = parseInt(fields[i].value)
                    let pointsUsed = pointsArray.reduce((a, b) => {
                            return a + b;
                          })
                    pointsLeft.innerHTML = CharacterCreation.pointsToUse - pointsUsed
                }
            });
          }
    }
}

function showOrHideBlock(instance,id){
    if (instance.classList.contains('border-warning')){
        instance.classList.remove('border-warning')
        instance.classList.add('border-primary')

        document.getElementById(id).classList.remove('d-none')
    }
    else{
        instance.classList.remove('border-primary')
        instance.classList.add('border-warning')    
        
        document.getElementById(id).classList.add('d-none')
    }
}

function hideById(id){
    document.getElementById(id).classList.add("d-none")
}
function showById(id){
    document.getElementById(id).classList.remove("d-none")
}

function openInfoSideMenu(){
    const menu = document.getElementById("info-side-menu");
    const backdrop = document.getElementById("info-side-menu-backdrop");
    const button = document.getElementById("tb-info");

    if (!menu || !backdrop) {
        return;
    }

    menu.classList.add("is-open");
    menu.setAttribute("aria-hidden", "false");
    backdrop.classList.remove("d-none");

    if (button) {
        button.setAttribute("aria-expanded", "true");
    }
}

function closeInfoSideMenu(){
    const menu = document.getElementById("info-side-menu");
    const backdrop = document.getElementById("info-side-menu-backdrop");
    const button = document.getElementById("tb-info");

    if (!menu || !backdrop) {
        return;
    }

    menu.classList.remove("is-open");
    menu.setAttribute("aria-hidden", "true");
    backdrop.classList.add("d-none");

    if (button) {
        button.setAttribute("aria-expanded", "false");
    }
}

function toggleInfoSideMenu(){
    const menu = document.getElementById("info-side-menu");

    if (menu && menu.classList.contains("is-open")) {
        closeInfoSideMenu();
    }
    else {
        openInfoSideMenu();
    }
}

function openCharacterDetailSideMenu(){
    const menu = document.getElementById("character-detail-side-menu");
    const backdrop = document.getElementById("character-detail-side-menu-backdrop");
    const button = document.getElementById("tb-character-detail-menu");

    if (!menu || !backdrop) {
        return;
    }

    closeInfoSideMenu();
    menu.classList.add("is-open");
    menu.setAttribute("aria-hidden", "false");
    backdrop.classList.remove("d-none");

    if (button) {
        button.setAttribute("aria-expanded", "true");
    }
}

function closeCharacterDetailSideMenu(){
    const menu = document.getElementById("character-detail-side-menu");
    const backdrop = document.getElementById("character-detail-side-menu-backdrop");
    const button = document.getElementById("tb-character-detail-menu");

    if (!menu || !backdrop) {
        return;
    }

    menu.classList.remove("is-open");
    menu.setAttribute("aria-hidden", "true");
    backdrop.classList.add("d-none");

    if (button) {
        button.setAttribute("aria-expanded", "false");
    }
}

function toggleCharacterDetailSideMenu(){
    const menu = document.getElementById("character-detail-side-menu");

    if (menu && menu.classList.contains("is-open")) {
        closeCharacterDetailSideMenu();
    }
    else {
        openCharacterDetailSideMenu();
    }
}

function trackValueChanges(id){
    document.getElementById(id).oninput = () => {
        document.getElementById(id).setAttribute('value', document.getElementById(id).value);
    } 
}

document.addEventListener("DOMContentLoaded", () => {
    const searchForms = document.querySelectorAll("[data-dynamic-search]");

    searchForms.forEach((form) => {
        const targetSelector = form.dataset.resultsTarget;
        const target = document.querySelector(targetSelector);
        const searchInput = form.querySelector("input[name='search-input']");
        let searchTimeout = null;
        let abortController = null;

        if (!target) {
            return;
        }

        const runSearch = async () => {
            if (abortController) {
                abortController.abort();
            }

            abortController = new AbortController();

            const formData = new FormData(form);
            const params = new URLSearchParams(formData);
            const publicParams = new URLSearchParams(formData);
            const action = form.getAttribute("action") || window.location.pathname;
            const requestUrl = new URL(action, window.location.origin);
            const publicUrl = new URL(action, window.location.origin);

            params.set("partial", "1");
            requestUrl.search = params.toString();
            publicUrl.search = publicParams.toString();

            target.setAttribute("aria-busy", "true");

            try {
                const response = await fetch(requestUrl.toString(), {
                    headers: {
                        "X-Requested-With": "XMLHttpRequest",
                    },
                    signal: abortController.signal,
                });

                if (!response.ok) {
                    throw new Error(`Search request failed: ${response.status}`);
                }

                target.innerHTML = await response.text();
                form.dispatchEvent(new Event("dynamic-search-updated"));
                window.history.replaceState({}, "", publicUrl.toString());
            } catch (error) {
                if (error.name !== "AbortError") {
                    console.error(error);
                }
            } finally {
                target.removeAttribute("aria-busy");
            }
        };

        form.addEventListener("submit", (event) => {
            event.preventDefault();
            runSearch();
        });

        if (searchInput) {
            searchInput.addEventListener("input", () => {
                clearTimeout(searchTimeout);
                searchTimeout = setTimeout(runSearch, 300);
            });
        }
    });

    const infoSideMenu = document.getElementById("info-side-menu");

    if (infoSideMenu) {
        infoSideMenu.querySelectorAll("a").forEach((link) => {
            link.addEventListener("click", closeInfoSideMenu);
        });
    }

    const book = document.querySelector("[data-book-navigation]");

    if (book) {
        let swipeStart = null;
        let pageRequest = null;
        let bookQuery = "";

        function normalizeSearch(text) {
            return text.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")
                .replace(/ł/g, "l").replace(/\s+/g, " ").trim();
        }

        function setupBookSearch() {
            const input = book.querySelector("#book-search");
            if (!input) return;

            const status = book.querySelector("[data-book-results]");
            const chapters = Array.from(book.querySelectorAll("[data-search-text]"), item => ({
                item, text: normalizeSearch(item.dataset.searchText)
            }));

            function filterContents() {
                bookQuery = input.value;
                const query = normalizeSearch(bookQuery);
                let matches = 0;
                for (const {item, text} of chapters) {
                    item.hidden = !text.includes(query);
                    if (!item.hidden) matches++;
                }
                status.textContent = !query ? "" : matches ? `Znalezione rozdziały: ${matches}` : "Nie znaleziono rozdziałów.";
            }

            input.value = bookQuery || input.value;
            input.addEventListener("input", filterContents);
            filterContents();
        }

        setupBookSearch();

        async function openBookPage(url, {fromHistory = false, focusPage = false} = {}) {
            pageRequest?.abort();
            const request = new AbortController();
            pageRequest = request;
            book.setAttribute("aria-busy", "true");
            const fragmentUrl = new URL(url);
            fragmentUrl.searchParams.set("partial", "1");

            try {
                const response = await fetch(fragmentUrl, {signal: request.signal});
                if (!response.ok) {
                    throw new Error("Nie udało się pobrać strony księgi.");
                }
                const html = await response.text();
                if (request.signal.aborted) {
                    return;
                }
                const page = new DOMParser().parseFromString(html, "text/html").querySelector("[data-book-page]");
                if (!page) {
                    throw new Error("Brakuje treści strony księgi.");
                }
                if (!fromHistory) {
                    window.history.pushState(null, "", url);
                }
                book.replaceChildren(page);
                setupBookSearch();
                if (page.hasAttribute("data-book-title")) {
                    document.title = page.dataset.bookTitle;
                }
                if (focusPage) {
                    book.focus({preventScroll: true});
                }
                if (!fromHistory && book.hasAttribute("data-book-scroll-top")) {
                    window.scrollTo(0, 0);
                }
            } catch (error) {
                if (!request.signal.aborted) {
                    if (fromHistory) {
                        window.location.reload();
                    } else {
                        window.location.assign(url);
                    }
                }
            } finally {
                if (pageRequest === request) {
                    pageRequest = null;
                    book.removeAttribute("aria-busy");
                }
            }
        }

        book.addEventListener("click", (event) => {
            const link = event.target.closest("a[data-book-link]");
            if (!link || event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) {
                return;
            }
            event.preventDefault();
            openBookPage(link.href, {focusPage: event.detail === 0});
        });

        window.addEventListener("popstate", () => {
            openBookPage(window.location.href, {fromHistory: true});
        });

        book.addEventListener("pointerdown", (event) => {
            if (event.pointerType === "touch" && book.hasAttribute("data-book-swipe")) {
                swipeStart = event.isPrimary ? event : null;
            }
        });

        book.addEventListener("pointercancel", () => {
            swipeStart = null;
        });

        book.addEventListener("pointerup", (event) => {
            if (!swipeStart || event.pointerId !== swipeStart.pointerId) {
                return;
            }

            const deltaX = event.clientX - swipeStart.clientX;
            const deltaY = event.clientY - swipeStart.clientY;
            swipeStart = null;

            if (Math.abs(deltaX) < 48 || Math.abs(deltaX) <= Math.abs(deltaY)) {
                return;
            }

            const link = book.querySelector(deltaX < 0 ? 'a[rel="next"]' : 'a[rel="prev"]');
            if (link) {
                openBookPage(link.href);
            }
        });
    }

    const characterDetailSideMenu = document.getElementById("character-detail-side-menu");

    if (characterDetailSideMenu) {
        characterDetailSideMenu.querySelectorAll("button").forEach((button) => {
            button.addEventListener("click", closeCharacterDetailSideMenu);
        });
    }

    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") {
            closeInfoSideMenu();
            closeCharacterDetailSideMenu();
        }
    });
});
