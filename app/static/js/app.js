const MODULES = {
  recon: {
    title: "RECON ASSISTANT",
    placeholder: `Enter a domain or target (e.g. famapp.in, starhealth.in)

AI will analyze:
- Attack surface & subdomains
- High-value endpoints to test
- Technology stack & vulnerabilities
- Top 5 attack vectors to prioritize`,
  },
  analyzer: {
    title: "BURP REQUEST ANALYZER",
    placeholder: `Paste your raw Burp Suite HTTP request here:

GET /api/v1/user/profile?id=123 HTTP/1.1
Host: target.com
Authorization: Bearer eyJhbGciOiJIUzI1NiJ9...
Cookie: session=abc123

AI will find: SQLi, IDOR, JWT issues, SSRF, and more`,
  },
  reporter: {
    title: "BUG REPORT WRITER",
    placeholder: `Describe your raw finding:

Target: target.com
Endpoint: /api/v1/admin/users
What I found: IDOR - changing user_id gives other users' data
How I found it: Burp Suite - modified id parameter
Impact: Full account takeover possible

AI will generate a clean HackerOne/Bugcrowd report`,
  },
  ctf: {
    title: "CTF WEB SOLVER",
    placeholder: `Paste your CTF challenge:

Challenge: Login Bypass
URL: http://ctf.example.com/login
Description: The admin forgot their password. Can you get in?
Hint: "SQL is everywhere"

AI will give structured hints without spoiling the flag`,
  },
};

let activeModule = "recon";

// Tab switching
document.querySelectorAll(".tab").forEach((tab) => {
  tab.addEventListener("click", () => {
    document.querySelectorAll(".tab").forEach((t) => t.classList.remove("active"));
    tab.classList.add("active");

    activeModule = tab.dataset.module;
    const mod = MODULES[activeModule];

    document.getElementById("panel-title").textContent = mod.title;
    document.getElementById("user-input").placeholder = mod.placeholder;
    document.getElementById("user-input").value = "";
    document.getElementById("output-box").classList.add("hidden");
    document.getElementById("error-box").classList.add("hidden");
  });
});

// Run module
async function runModule() {
  const input = document.getElementById("user-input").value.trim();
  const btn = document.getElementById("run-btn");
  const outputBox = document.getElementById("output-box");
  const outputContent = document.getElementById("output-content");
  const errorBox = document.getElementById("error-box");

  if (!input || input.length < 10) {
    showError("Input too short. Please provide more detail.");
    return;
  }

  // UI: loading state
  btn.disabled = true;
  btn.textContent = "[ SCANNING... ]";
  outputBox.classList.add("hidden");
  errorBox.classList.add("hidden");

  try {
    const res = await fetch(`/api/${activeModule}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ input }),
    });

    const data = await res.json();

    if (!res.ok) {
      showError(data.detail || "Something went wrong. Try again.");
      return;
    }

    // Render output
    outputBox.classList.remove("hidden");
    outputContent.innerHTML = "";
    renderMarkdown(data.result, outputContent);
    outputBox.scrollIntoView({ behavior: "smooth" });

  } catch (err) {
    showError("Network error: " + err.message);
  } finally {
    btn.disabled = false;
    btn.textContent = "[ RUN MODULE ]";
  }
}

// Render markdown-like output
function renderMarkdown(text, container) {
  const lines = text.split("\n");
  lines.forEach((line) => {
    const el = document.createElement("div");

    if (line.startsWith("## ") || line.startsWith("# ")) {
      el.className = "md-h2";
      el.textContent = line.replace(/^#+\s/, "");
    } else if (line.startsWith("- ")) {
      el.className = "md-bullet";
      el.textContent = "› " + line.slice(2);
    } else if (/^\d+\./.test(line)) {
      el.className = "md-numbered";
      el.textContent = line;
    } else if (line.startsWith("**") && line.endsWith("**")) {
      el.className = "md-bold";
      el.textContent = line.replace(/\*\*/g, "");
    } else if (line.trim() === "") {
      el.style.height = "0.5rem";
    } else {
      el.textContent = line;
    }

    container.appendChild(el);
  });
}

function showError(msg) {
  const errorBox = document.getElementById("error-box");
  errorBox.textContent = "⚠ " + msg;
  errorBox.classList.remove("hidden");
}

// Allow Ctrl+Enter to run
document.getElementById("user-input").addEventListener("keydown", (e) => {
  if (e.ctrlKey && e.key === "Enter") runModule();
});
