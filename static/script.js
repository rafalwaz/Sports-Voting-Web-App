function wyslijGlos(wybrany_sport, w_ktory_licznik_wstrzyknac) {
    fetch(`/glosuj/${wybrany_sport}`, {
        method: "POST"
    })
        .then(odpowiedz => odpowiedz.text())

        .then(nowa_liczba => {
            document.getElementById(w_ktory_licznik_wstrzyknac).innerText = nowa_liczba
        });
}

document.getElementById("btn-siłownia").addEventListener("click",
    function () {
        wyslijGlos("Siłownia", "licznik-siłownia");
    });

document.getElementById("btn-bieganie").addEventListener("click",
    function () {
        wyslijGlos("Bieganie", "licznik-bieganie");
    });

document.getElementById("btn-pilka").addEventListener("click",
    function () {
        wyslijGlos("Piłka nożna", "licznik-pilka");
    });

document.getElementById("btn-brak").addEventListener("click",
    function () {
        wyslijGlos("Brak aktywności", "licznik-brak");
    });