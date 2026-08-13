/* =========================================================
   SURYA MANDIR GULABJHARI
   MAIN JAVASCRIPT
========================================================= */


/* =========================================================
   WELCOME BUTTON
========================================================= */

const btn = document.getElementById("visitBtn");

if (btn) {

    btn.addEventListener("click", function () {

        alert(
            "🙏 जय सूर्य देव 🙏\n\n" +
            "सूर्य मंदिर गुलाबझरी में आपका हार्दिक स्वागत है।\n\n" +
            "☀️ आस्था • सेवा • संस्कार ☀️"
        );

    });

}


/* =========================================================
   MOBILE NAVIGATION
========================================================= */

const menuToggle = document.getElementById("menuToggle");

const mainNav = document.getElementById("mainNav");


if (menuToggle && mainNav) {


    /* OPEN / CLOSE MENU */

    menuToggle.addEventListener("click", function () {

        mainNav.classList.toggle("open");


        /* Change menu icon */

        if (mainNav.classList.contains("open")) {

            menuToggle.innerHTML = "✕";

        } else {

            menuToggle.innerHTML = "☰";

        }

    });


    /* CLOSE MENU AFTER CLICKING LINK */

    const navLinks = mainNav.querySelectorAll("a");


    navLinks.forEach(function (link) {

        link.addEventListener("click", function () {

            mainNav.classList.remove("open");

            menuToggle.innerHTML = "☰";

        });

    });


    /* CLOSE MENU WHEN CLICKING OUTSIDE */

    document.addEventListener("click", function (event) {

        const clickedInsideNav =
            mainNav.contains(event.target);

        const clickedMenuButton =
            menuToggle.contains(event.target);


        if (
            !clickedInsideNav &&
            !clickedMenuButton
        ) {

            mainNav.classList.remove("open");

            menuToggle.innerHTML = "☰";

        }

    });

}


/* =========================================================
   TEAM SLIDER
========================================================= */

const teamSlider = document.querySelector(".team-slider");

const teamTrack = document.querySelector(".team-track");


if (teamSlider && teamTrack) {


    /* Pause slider when mouse is over it */

    teamSlider.addEventListener("mouseenter", function () {

        teamTrack.style.animationPlayState = "paused";

    });


    /* Resume slider */

    teamSlider.addEventListener("mouseleave", function () {

        teamTrack.style.animationPlayState = "running";

    });


    /* Mobile touch support */

    teamSlider.addEventListener("touchstart", function () {

        teamTrack.style.animationPlayState = "paused";

    });


    teamSlider.addEventListener("touchend", function () {

        setTimeout(function () {

            teamTrack.style.animationPlayState = "running";

        }, 1500);

    });

}


/* =========================================================
   PAGE LOAD
========================================================= */

document.addEventListener("DOMContentLoaded", function () {

    console.log(
        "☀️ सूर्य मंदिर गुलाबझरी वेबसाइट सफलतापूर्वक लोड हुई।"
    );

});