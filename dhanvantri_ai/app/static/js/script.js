// Theme Management
function toggleTheme() {
  const body = document.body;
  const currentTheme = body.classList.contains("dark-mode") ? "light" : "dark";

  if (currentTheme === "dark") {
    body.classList.add("dark-mode");
    localStorage.setItem("theme", "dark");
    document.querySelector(".theme-toggle").textContent = "☀️ Light";
  } else {
    body.classList.remove("dark-mode");
    localStorage.setItem("theme", "light");
    document.querySelector(".theme-toggle").textContent = "🌙 Dark";
  }

  // Save to backend
  saveProfile({ theme: currentTheme });
}

// Load saved theme
function loadTheme() {
  const savedTheme = localStorage.getItem("theme") || "light";
  if (savedTheme === "dark") {
    document.body.classList.add("dark-mode");
    if (document.querySelector(".theme-toggle")) {
      document.querySelector(".theme-toggle").textContent = "☀️ Light";
    }
  }
}

// Language translations
const translations = {
  english: {
    home: "Home",
    opd_slip: "OPD Slip",
    medication: "Medication",
    history: "History",
    settings: "Settings",
    profile: "Profile",
    logout: "Logout",
    create_opd: "Create OPD Slip",
    patient_name: "Patient Name",
    age: "Age",
    gender: "Gender",
    symptoms: "Symptoms",
    hospital: "Hospital",
    emergency_level: "Emergency Level",
    download: "Download",
    print: "Print",
    theme: "Theme",
    language: "Language",
    dark_mode: "Dark Mode",
    light_mode: "Light Mode",
    login: "Login",
    register: "Register",
    username: "Username",
    password: "Password",
    email: "Email",
    submit: "Submit",
    cancel: "Cancel",
    back: "Back",
    welcome: "Welcome",
  },
  kannada: {
    home: "ಮುಖ್ಯ ಪುಟ",
    opd_slip: "OPD ಸ್ಲಿಪ್",
    medication: "ಔಷಧ",
    history: "ಇತಿಹಾಸ",
    settings: "ಸಿದ್ಧತೆಗಳು",
    profile: "ಪ್ರೊಫೈಲ್",
    logout: "ಲಾಗ್ ಔಟ್",
    create_opd: "OPD ಸ್ಲಿಪ್ ರಚಿಸಿ",
    patient_name: "ರೋಗಿಯ ಹೆಸರು",
    age: "ವಯಸ್ಸು",
    gender: "ಲಿಂಗ",
    symptoms: "ರೋಗಲಕ್ಷಣಗಳು",
    hospital: "ಆಸ್ಪತ್ರೆ",
    emergency_level: "ತುರ್ತು ಮಟ್ಟ",
    download: "ಡೌನ್‌ಲೋಡ್",
    print: "ಪ್ರಿಂಟ್",
    theme: "ಥೀಮ್",
    language: "ಭಾಷೆ",
    dark_mode: "ಡಾರ್ಕ್ ಮೋಡ್",
    light_mode: "ಲೈಟ್ ಮೋಡ್",
  },
  hindi: {
    home: "होम",
    opd_slip: "OPD स्लिप",
    medication: "दवा",
    history: "इतिहास",
    settings: "सेटिंग्स",
    profile: "प्रोफ़ाइल",
    logout: "लॉग आउट",
    create_opd: "OPD स्लिप बनाएं",
    patient_name: "रोगी का नाम",
    age: "उम्र",
    gender: "लिंग",
    symptoms: "लक्षण",
    hospital: "अस्पताल",
    emergency_level: "आपातकालीन स्तर",
    download: "डाउनलोड",
    print: "प्रिंट",
  },
  tamil: {
    home: "முகப்பு",
    opd_slip: "OPD சீட்டு",
    medication: "மருந்து",
    history: "வரலாறு",
    settings: "அமைப்புகள்",
    profile: "சுயவிவரம்",
    logout: "வெளியேறு",
    create_opd: "OPD சீட்டு உருவாக்கவும்",
    patient_name: "நோயாளியின் பெயர்",
    age: "வயது",
    gender: "பாலினம்",
    symptoms: "அறிகுறிகள்",
    hospital: "மருத்துவமனை",
    emergency_level: "জরুরী স্তর",
  },
  telugu: {
    home: "హోమ్",
    opd_slip: "OPD స్లిప్",
    medication: "మందు",
    history: "చరిత్ర",
    settings: "సెట్టింగ్‌లు",
    profile: "ప్రోఫైల్",
    logout: "లాగ్ అవుట్",
    create_opd: "OPD స్లిప్ సృష్టించు",
    patient_name: "రోగి పేరు",
    age: "వయస్సు",
    gender: "లింగం",
    symptoms: "లక్షణాలు",
    hospital: "ఆసుపత్రి",
    emergency_level: "అత్యవసర స్థాయి",
  },
};

// Change language
function changeLanguage(lang) {
  localStorage.setItem("language", lang);
  updatePageTranslations(lang);
  saveProfile({ language: lang });
}

// Update translations on page
function updatePageTranslations(lang) {
  const textElements = document.querySelectorAll("[data-i18n]");
  const translation = translations[lang] || translations["english"];

  textElements.forEach((element) => {
    const key = element.getAttribute("data-i18n");
    if (translation[key]) {
      element.textContent = translation[key];
    }
  });
}

// Load saved language
function loadLanguage() {
  const savedLang = localStorage.getItem("language") || "english";
  updatePageTranslations(savedLang);
}

// Save profile settings
function saveProfile(data) {
  fetch("/profile/update", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${localStorage.getItem("access_token")}`,
    },
    body: JSON.stringify(data),
  })
    .then((response) => response.json())
    .then((data) => console.log("Profile updated:", data))
    .catch((error) => console.error("Error:", error));
}

// Initialize on page load
document.addEventListener("DOMContentLoaded", function () {
  loadTheme();
  loadLanguage();

  // Theme toggle button
  const themeBtn = document.querySelector(".theme-toggle");
  if (themeBtn) {
    themeBtn.addEventListener("click", toggleTheme);
  }

  // Language select
  const langSelect = document.querySelector(".language-select");
  if (langSelect) {
    langSelect.addEventListener("change", (e) =>
      changeLanguage(e.target.value)
    );
    langSelect.value = localStorage.getItem("language") || "english";
  }
});

// Logout function
function logout() {
  fetch("/auth/logout", { method: "POST" }).then(() => {
    localStorage.removeItem("access_token");
    localStorage.removeItem("user_id");
    window.location.href = "/auth/login";
  });
}
