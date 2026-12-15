const languageButton = document.getElementById("lang");
let isUrdu = false;

function setLanguage(urdu) {
  isUrdu = urdu;
  document.documentElement.lang = urdu ? "ur" : "en";
  document.body.classList.toggle("urdu", urdu);

  document.querySelectorAll("[data-en][data-ur]").forEach(element => {
    element.innerHTML = element.getAttribute(urdu ? "data-ur" : "data-en");
  });

  languageButton.textContent = urdu ? "English" : "اردو";
}

languageButton.addEventListener("click", () => setLanguage(!isUrdu));

const menuButton = document.getElementById("menu");
const navigation = document.getElementById("navigation");

menuButton.addEventListener("click", () => {
  navigation.classList.toggle("open");
});

navigation.querySelectorAll("a").forEach(link => {
  link.addEventListener("click", () => navigation.classList.remove("open"));
});
