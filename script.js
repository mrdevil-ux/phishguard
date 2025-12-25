function checkURL() {
  const url = document.getElementById("urlInput").value.trim();
  const result = document.getElementById("result");

  result.className = "result";
  result.innerText = "Scanning... ⏳";

  setTimeout(() => {
    if (!url) {
      result.className = "result phish";
      result.innerText = "Please enter a URL";
      return;
    }

    const suspiciousWords = ["login", "verify", "bank", "free", "secure"];
    const risky =
      suspiciousWords.some(w => url.toLowerCase().includes(w)) ||
      url.startsWith("http://") ||
      url.includes("@");

    if (risky) {
      result.className = "result phish";
      result.innerText = "⚠️ Phishing Website Detected";
    } else {
      result.className = "result safe";
      result.innerText = "✅ Website Looks Safe";
    }
  }, 700);
}
