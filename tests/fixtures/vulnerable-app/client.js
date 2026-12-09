const inner = window.location.hash.slice(1);
document.getElementById("out").innerHTML = inner;
fetch("/api", { rejectUnauthorized: false });
