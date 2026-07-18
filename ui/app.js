// ═══════════════════ DATA (HASH TABLE) ═══════════════════

const ATTRACTIONS = {
  "Royal Palace": { mainCat: "History", subCat: "Royal History", price: 10, time: 2, desc: "Beautiful royal residence and gardens", lat: 11.5639, lng: 104.9311, env: "Both", crowd: "Busy" },
  "National Museum": { mainCat: "History", subCat: "Museums", price: 5, time: 1.5, desc: "Khmer art and artifacts", lat: 11.5665, lng: 104.9302, env: "Indoor", crowd: "Moderate" },
  "Tuol Sleng Genocide Museum": { mainCat: "History", subCat: "Khmer Rouge History", price: 5, time: 2, desc: "Important dark history site", lat: 11.5494, lng: 104.9177, env: "Indoor", crowd: "Quiet" },
  "Killing Fields of Choeung Ek": { mainCat: "History", subCat: "Khmer Rouge History", price: 5, time: 1.5, desc: "Memorial site", lat: 11.4842, lng: 104.9010, env: "Outdoor", crowd: "Quiet" },
  "Central Post Office": { mainCat: "History", subCat: "Colonial Architecture", price: 0, time: 0.5, desc: "Beautiful French colonial building", lat: 11.5746, lng: 104.9221, env: "Outdoor", crowd: "Quiet" },

  "Wat Phnom": { mainCat: "Culture", subCat: "Temples", price: 1, time: 1, desc: "Historic hill temple", lat: 11.5762, lng: 104.9226, env: "Outdoor", crowd: "Moderate" },
  "Wat Ounalom": { mainCat: "Culture", subCat: "Temples", price: 0, time: 1, desc: "Ancient Buddhist temple", lat: 11.5735, lng: 104.9309, env: "Outdoor", crowd: "Quiet" },
  "Cambodian Living Arts": { mainCat: "Culture", subCat: "Traditional Arts", price: 15, time: 1.5, desc: "Traditional Apsara dance show", lat: 11.5665, lng: 104.9302, env: "Indoor", crowd: "Moderate" },
  "Koh Pich (Diamond Island)": { mainCat: "Culture", subCat: "Local Lifestyle", price: 0, time: 2, desc: "Modern local hangout area", lat: 11.5540, lng: 104.9450, env: "Outdoor", crowd: "Busy" },

  "Sisowath Quay": { mainCat: "Relax", subCat: "Riverside Walk", price: 0, time: 2, desc: "Beautiful riverside promenade", lat: 11.5725, lng: 104.9318, env: "Outdoor", crowd: "Moderate" },
  "Eclipse Sky Bar": { mainCat: "Relax", subCat: "Rooftop Bar", price: 15, time: 2, desc: "Panoramic city sunset view", lat: 11.5596, lng: 104.9269, env: "Outdoor", crowd: "Busy" },
  "Rosewood Phnom Penh": { mainCat: "Relax", subCat: "Luxury Hotel", price: 30, time: 2, desc: "Luxury tea and relaxation in the clouds", lat: 11.5744, lng: 104.9228, env: "Indoor", crowd: "Quiet" },
  "Brown Coffee Roastery": { mainCat: "Relax", subCat: "Quiet Café", price: 5, time: 1.5, desc: "Famous local coffee roaster", lat: 11.5650, lng: 104.9240, env: "Indoor", crowd: "Quiet" },

  "Malis Restaurant": { mainCat: "Food", subCat: "Fine Dining", price: 30, time: 2, desc: "Living Cambodian fine dining", lat: 11.5543, lng: 104.9288, env: "Indoor", crowd: "Moderate" },
  "Romdeng Restaurant": { mainCat: "Food", subCat: "Khmer Cuisine", price: 15, time: 1.5, desc: "Creative Khmer food (try the tarantulas!)", lat: 11.5630, lng: 104.9248, env: "Both", crowd: "Busy" },
  "Night Market Street Food": { mainCat: "Food", subCat: "Street Food", price: 5, time: 1.5, desc: "Local street food by the river", lat: 11.5750, lng: 104.9310, env: "Outdoor", crowd: "Busy" },

  "Central Market": { mainCat: "Shopping", subCat: "Souvenirs", price: 0, time: 1.5, desc: "Iconic art-deco market", lat: 11.5709, lng: 104.9216, env: "Indoor", crowd: "Busy" },
  "Russian Market": { mainCat: "Shopping", subCat: "Local Crafts", price: 0, time: 1.5, desc: "Great for carvings and local goods", lat: 11.5398, lng: 104.9224, env: "Indoor", crowd: "Busy" },
  "Aeon Mall Phnom Penh": { mainCat: "Shopping", subCat: "Luxury Mall", price: 0, time: 2.5, desc: "Modern shopping experience", lat: 11.5450, lng: 104.9350, env: "Indoor", crowd: "Busy" },

  "Pontoon Club": { mainCat: "Entertainment", subCat: "Nightlife", price: 10, time: 3, desc: "Famous nightclub", lat: 11.5624, lng: 104.9258, env: "Indoor", crowd: "Busy" },
  "Hard Rock Cafe": { mainCat: "Entertainment", subCat: "Live Music", price: 20, time: 2, desc: "Live music and burgers", lat: 11.5730, lng: 104.9210, env: "Indoor", crowd: "Moderate" },
  "Aeon Mall Arcade & Cinema": { mainCat: "Entertainment", subCat: "Family Activities", price: 10, time: 3, desc: "Movies, bowling, and arcade games", lat: 11.5450, lng: 104.9350, env: "Indoor", crowd: "Busy" }
};

// Graph edges [a, b, weight in minutes via CAR]
const EDGES = [
  ["Royal Palace", "National Museum", 5],
  ["Royal Palace", "Sisowath Quay", 5],
  ["National Museum", "Central Post Office", 8],
  ["National Museum", "Wat Phnom", 10],
  ["Central Post Office", "Wat Phnom", 5],
  ["Wat Phnom", "Night Market Street Food", 10],
  ["Night Market Street Food", "Sisowath Quay", 5],
  ["Sisowath Quay", "Brown Coffee Roastery", 10],
  ["Brown Coffee Roastery", "Central Market", 5],
  ["Central Market", "Royal Palace", 10],
  ["Central Market", "Hard Rock Cafe", 10],
  ["Hard Rock Cafe", "Rosewood Phnom Penh", 5],
  ["Rosewood Phnom Penh", "Wat Phnom", 10],
  ["Royal Palace", "Romdeng Restaurant", 10],
  ["Romdeng Restaurant", "Tuol Sleng Genocide Museum", 15],
  ["Tuol Sleng Genocide Museum", "Russian Market", 10],
  ["Russian Market", "Aeon Mall Phnom Penh", 15],
  ["Aeon Mall Phnom Penh", "Koh Pich (Diamond Island)", 10],
  ["Koh Pich (Diamond Island)", "Malis Restaurant", 15],
  ["Malis Restaurant", "Eclipse Sky Bar", 10],
  ["Eclipse Sky Bar", "Pontoon Club", 5],
  ["Pontoon Club", "Central Market", 10],
  ["Tuol Sleng Genocide Museum", "Killing Fields of Choeung Ek", 25]
];

const IMAGE_MAP = {
  "Royal Palace": "../PHNOMPENH PLACES/Royal Palace.jpg",
  "National Museum": "../PHNOMPENH PLACES/National Museum.jpg",
  "Tuol Sleng Genocide Museum": "../PHNOMPENH PLACES/Toul Sleng genocide musuem.jpg",
  "Killing Fields of Choeung Ek": "../PHNOMPENH PLACES/Choeung Ek killing field.jpg",
  "Central Post Office": "../PHNOMPENH PLACES/Central Post Office.jpg",
  "Wat Phnom": "../PHNOMPENH PLACES/Wat Phnom.jpg",
  "Wat Ounalom": "../PHNOMPENH PLACES/Wat Ounalom.jpg",
  "Koh Pich (Diamond Island)": "../PHNOMPENH PLACES/Koh pich.jpg",
  "Sisowath Quay": "../PHNOMPENH PLACES/Sisowat Quay.jpg",
  "Malis Restaurant": "../PHNOMPENH PLACES/malis restaurant.jpg",
  "Romdeng Restaurant": "../PHNOMPENH PLACES/Romdeng Restaurant.jpg",
  "Night Market Street Food": "../PHNOMPENH PLACES/night-market-phnom-penh.png",
  "Central Market": "../PHNOMPENH PLACES/Central_Market_Phsar_Thmei.jpg",
  "Russian Market": "../PHNOMPENH PLACES/Russian market.jpg",
  "Aeon Mall Phnom Penh": "../PHNOMPENH PLACES/aeon mall.jpg",
  "Pontoon Club": "../PHNOMPENH PLACES/Poonton Club.jpg",
  "Hard Rock Cafe": "../PHNOMPENH PLACES/hard rock.jpg",
  "Aeon Mall Arcade & Cinema": "../PHNOMPENH PLACES/aeon mall arcade.jpg"
};

const TRANSPORT_MULTIPLIERS = { "Walking": 3.0, "Bicycle": 1.5, "Tuk Tuk": 1.2, "Car": 1.0 };

const graph = {};
for (const name of Object.keys(ATTRACTIONS)) graph[name] = [];
for (const [a, b, w] of EDGES) {
  graph[a].push({ to: b, w });
  graph[b].push({ to: a, w });
}

// ═══════════════════ FORM LOGIC ═══════════════════

const SUB_QUESTIONS = {
  "History": {
    q: "What kind of history interests you?",
    opts: ["Khmer Empire", "Royal History", "Khmer Rouge History", "Museums", "Colonial Architecture"]
  },
  "Culture": {
    q: "What cultural experience do you prefer?",
    opts: ["Temples", "Local Markets", "Traditional Arts", "Silk & Handicrafts", "Local Lifestyle"]
  },
  "Relax": {
    q: "What's your relaxing vibe?",
    opts: ["Riverside Walk", "Quiet Café", "Garden/Park", "Luxury Hotel", "Rooftop Bar", "Sunset View"]
  },
  "Food": {
    q: "What food experience do you want?",
    opts: ["Street Food", "Khmer Cuisine", "Fine Dining", "Café Hopping", "Dessert"]
  },
  "Shopping": {
    q: "What do you like shopping for?",
    opts: ["Souvenirs", "Fashion", "Local Crafts", "Night Market", "Luxury Mall"]
  },
  "Entertainment": {
    q: "What type of entertainment?",
    opts: ["Nightlife", "Live Music", "Escape Room", "Cinema", "Family Activities"]
  }
};

const $ = (sel) => document.querySelector(sel);
const mainInterestBtns = document.querySelectorAll(".pill-btn");
const step1 = $("#step1");
const step2 = $("#step2");
const step3 = $("#step3");
const stepIndicator = $("#stepIndicator");

let selectedMainInterest = "";
let selectedSubInterest = "";

function goToStep(step) {
  step1.classList.add("hidden");
  step2.classList.add("hidden");
  step3.classList.add("hidden");

  if (step === 1) step1.classList.remove("hidden");
  if (step === 2) step2.classList.remove("hidden");
  if (step === 3) step3.classList.remove("hidden");

  stepIndicator.textContent = `Step ${step} / 3`;
}

$("#btnBackTo1").addEventListener("click", () => goToStep(1));
$("#btnBackTo2").addEventListener("click", () => goToStep(2));

mainInterestBtns.forEach(btn => {
  btn.addEventListener("click", () => {
    // Remove active class from all
    mainInterestBtns.forEach(b => b.classList.remove("active"));
    // Add to clicked
    btn.classList.add("active");
    selectedMainInterest = btn.dataset.value;

    const sub = SUB_QUESTIONS[selectedMainInterest];
    $("#subInterestLabel").textContent = sub.q;

    const subGroup = $("#subInterestGroup");
    subGroup.innerHTML = sub.opts.map(opt => `<button class="pill-btn sub-pill-btn" type="button" data-value="${opt}">${opt}</button>`).join("");

    // Add event listeners to dynamically created sub-pill buttons
    document.querySelectorAll(".sub-pill-btn").forEach(subBtn => {
      subBtn.addEventListener("click", () => {
        document.querySelectorAll(".sub-pill-btn").forEach(b => b.classList.remove("active"));
        subBtn.classList.add("active");
        selectedSubInterest = subBtn.dataset.value;

        // Slight delay for visual feedback before auto-advancing
        setTimeout(() => goToStep(3), 150);
      });
    });

    // Slight delay for visual feedback before auto-advancing
    setTimeout(() => goToStep(2), 150);
  });
});

// ═══════════════════ DECISION TREE ═══════════════════

function recommend(mainCat, subCat, crowd, env, budget) {
  const scored = [];

  for (const [name, a] of Object.entries(ATTRACTIONS)) {
    let score = 0;

    // Hard filter: Must match Main Category
    if (a.mainCat !== mainCat) continue;

    // Budget filter: Skip if attraction price exceeds budget (only if budget is provided)
    if (budget > 0 && a.price > budget) continue;

    // Level 2: Sub Interest exact match gets massive boost
    if (a.subCat === subCat) score += 50;

    // Level 3: Crowd preference
    if (crowd === a.crowd) score += 10;

    // Level 4: Environment
    if (env === a.env || a.env === "Both") score += 10;

    if (score > -20) {
      scored.push({ name, score, ...a });
    }
  }

  scored.sort((a, b) => b.score - a.score);
  return scored.slice(0, 7);
}

// ═══════════════════ DIJKSTRA ═══════════════════

function dijkstra(start, end, transport) {
  const mult = TRANSPORT_MULTIPLIERS[transport] || 1.0;

  const dist = {}, prev = {};
  for (const n of Object.keys(ATTRACTIONS)) { dist[n] = Infinity; prev[n] = null; }
  dist[start] = 0;

  const pq = [{ node: start, d: 0 }];

  while (pq.length) {
    pq.sort((a, b) => a.d - b.d);
    const { node: cur, d } = pq.shift();
    if (d > dist[cur]) continue;

    for (const { to, w } of (graph[cur] || [])) {
      const travelTime = Math.round(w * mult);
      const nd = d + travelTime;
      if (nd < dist[to]) {
        dist[to] = nd;
        prev[to] = cur;
        pq.push({ node: to, d: nd });
      }
    }
  }

  const path = [];
  let cur = end;
  while (cur) { path.push(cur); cur = prev[cur]; }
  path.reverse();
  return path[0] === start ? { path, totalTime: dist[end] } : null;
}

// ═══════════════════ RECOMMENDATION CLICK ═══════════════════

$("#btnRecommend").addEventListener("click", () => {
  const mainCat = selectedMainInterest;
  const subCat = selectedSubInterest;
  const transport = $("#transport").value;
  const crowd = $("#crowd").value;
  const env = $("#environment").value;
  
  const userName = $("#userName") ? $("#userName").value.trim() : "";
  const budget = $("#userBudget") ? parseFloat($("#userBudget").value) : 0;

  if (!mainCat || !subCat) return; // Prevent empty submission

  const recs = recommend(mainCat, subCat, crowd, env, budget);

  const grid = $("#cardsGrid");
  grid.innerHTML = "";

  const nameDisplay = userName ? userName : "Traveler";
  $("#summaryBadge").textContent = `For ${nameDisplay} | Budget: $${budget} | Category: ${mainCat} - ${subCat} | Transport: ${transport}`;

  recs.forEach((r, i) => {
    const card = document.createElement("div");
    card.className = "place-card";
    card.style.animationDelay = `${i * .07}s`;
    card.innerHTML = `
      <span class="card-rank">#${i + 1}</span>
      <h4>${r.name}</h4>
      <p class="card-desc">${r.desc}</p>
      <div class="card-meta">
        <span class="chip chip-price">${r.price === 0 ? "Free" : "$" + r.price}</span>
        <span class="chip chip-time">${r.time} hrs</span>
        <span class="chip chip-category">${r.subCat}</span>
      </div>
      <p class="card-hint">Click to view on map</p>`;
    card.addEventListener("click", () => openMap(r.name));
    grid.appendChild(card);
  });

  const routeBox = $("#routeBox");
  const routeVis = $("#routeVisual");
  routeVis.innerHTML = "";

  if (recs.length >= 2) {
    const result = dijkstra(recs[0].name, recs[1].name, transport);
    if (result) {
      $("#transportBadge").textContent = `Via ${transport}`;

      const mult = TRANSPORT_MULTIPLIERS[transport] || 1.0;
      const edgeMap = {};
      for (const [a, b, w] of EDGES) {
        const time = Math.round(w * mult);
        edgeMap[`${a}|${b}`] = time;
        edgeMap[`${b}|${a}`] = time;
      }

      result.path.forEach((node, idx) => {
        const span = document.createElement("span");
        span.className = "route-node";
        span.textContent = node;
        routeVis.appendChild(span);

        if (idx < result.path.length - 1) {
          const next = result.path[idx + 1];
          const w = edgeMap[`${node}|${next}`] || "?";
          const arrow = document.createElement("span");
          arrow.className = "route-arrow";
          arrow.innerHTML = `→ <span class="route-time">${w} min</span> `;
          routeVis.appendChild(arrow);
        }
      });

      const total = document.createElement("span");
      total.className = "route-time";
      total.style.marginLeft = "8px";
      total.textContent = `(Total Time: ${result.totalTime} min)`;
      routeVis.appendChild(total);

      routeBox.classList.remove("hidden");
    } else {
      routeBox.classList.add("hidden");
    }
  } else if (recs.length === 0) {
    grid.innerHTML = "<p>No exact matches found for your criteria. Try loosening your budget.</p>";
    routeBox.classList.add("hidden");
  } else {
    routeBox.classList.add("hidden");
  }

  $("#results-section").classList.remove("hidden");
  $("#results-section").scrollIntoView({ behavior: "smooth", block: "start" });
});

// ═══════════════════ MAP MODAL ═══════════════════

function openMap(name) {
  const data = ATTRACTIONS[name];
  if (!data || data.lat == null) return;

  $("#modalTitle").textContent = name;
  $("#modalDesc").textContent = data.desc;

  const imgData = IMAGE_MAP[name];
  if (imgData) {
    $("#modalImage").src = imgData;
    $("#modalImage").classList.remove("hidden");
  } else {
    $("#modalImage").src = "";
    $("#modalImage").classList.add("hidden");
  }

  const directUrl = `https://www.google.com/maps/search/?api=1&query=${data.lat},${data.lng}`;
  $("#modalLink").href = directUrl;

  $("#mapModal").classList.remove("hidden");
  document.body.style.overflow = "hidden";
}

function closeMap() {
  $("#mapModal").classList.add("hidden");
  $("#modalImage").src = "";
  $("#modalImage").classList.add("hidden");
  document.body.style.overflow = "";
}

$("#modalClose").addEventListener("click", closeMap);
$("#mapModal").addEventListener("click", (e) => {
  if (e.target === $("#mapModal")) closeMap();
});
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") closeMap();
});

// ==========================================
// SILK WAVE ANIMATION
// ==========================================
const canvas = document.getElementById('silkCanvas');
if (canvas) {
    const ctx = canvas.getContext('2d');
    const dpr = Math.min(window.devicePixelRatio || 1, 2);

    function resize() {
        const w = canvas.clientWidth || window.innerWidth;
        const h = canvas.clientHeight || 220;
        canvas.width = w * dpr;
        canvas.height = h * dpr;
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    window.addEventListener('resize', resize);
    resize();

    let time = 0;

    // Build a smoothly wandering centerline + variable width ("twist") ribbon,
    // then layer strand lines + highlights on top so it reads as folded silk
    // rather than a flat stroked line.
    function drawRibbon() {
        const W = canvas.width / dpr;
        const H = canvas.height / dpr;
        ctx.clearRect(0, 0, W, H);

        const midY = H * 0.52;
        const segments = 140;
        const baseWidth = H * 0.30;

        const top = [];
        const bottom = [];
        const mid = [];

        for (let i = 0; i <= segments; i++) {
            const t = i / segments;
            const x = t * W;

            const centerY = midY
                + Math.sin(t * Math.PI * 2.1 + time) * H * 0.20
                + Math.sin(t * Math.PI * 4.3 - time * 1.6) * H * 0.055;

            // "twist" factor: dips near 0 periodically so the ribbon looks
            // like it turns edge-on there, then opens back up — same visual
            // language as the reference photo's braided folds.
            const twist = Math.abs(Math.cos(t * Math.PI * 3.4 + time * 1.3));
            const w = baseWidth * (0.12 + 0.88 * Math.pow(twist, 1.4));

            top.push([x, centerY - w / 2]);
            bottom.push([x, centerY + w / 2]);
            mid.push([x, centerY]);
        }

        // Filled ribbon body
        const grad = ctx.createLinearGradient(0, 0, W, 0);
        grad.addColorStop(0.00, '#8b6508');
        grad.addColorStop(0.14, '#d4af37');
        grad.addColorStop(0.30, '#fff3c4');
        grad.addColorStop(0.45, '#b8860b');
        grad.addColorStop(0.60, '#ffe98a');
        grad.addColorStop(0.75, '#caa032');
        grad.addColorStop(0.90, '#fff8dc');
        grad.addColorStop(1.00, '#8b6508');

        ctx.beginPath();
        ctx.moveTo(top[0][0], top[0][1]);
        for (const p of top) ctx.lineTo(p[0], p[1]);
        for (let i = bottom.length - 1; i >= 0; i--) ctx.lineTo(bottom[i][0], bottom[i][1]);
        ctx.closePath();
        ctx.shadowColor = 'rgba(255, 210, 90, 0.45)';
        ctx.shadowBlur = 28;
        ctx.fillStyle = grad;
        ctx.fill();
        ctx.shadowBlur = 0;

        // Inner strand lines to read as woven silk threads
        const strandCount = 9;
        for (let s = 1; s < strandCount; s++) {
            const frac = s / strandCount;
            ctx.beginPath();
            for (let i = 0; i <= segments; i++) {
                const x = top[i][0];
                const y = top[i][1] + (bottom[i][1] - top[i][1]) * frac;
                if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
            }
            ctx.lineWidth = 1;
            ctx.strokeStyle = s % 2 === 0
                ? 'rgba(255, 250, 225, 0.35)'
                : 'rgba(110, 74, 8, 0.30)';
            ctx.stroke();
        }

        // Bright shine along the upper third — mimics light catching the fold
        ctx.beginPath();
        for (let i = 0; i <= segments; i++) {
            const x = top[i][0];
            const y = top[i][1] + (bottom[i][1] - top[i][1]) * 0.22;
            if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.lineWidth = 2;
        ctx.strokeStyle = 'rgba(255, 252, 230, 0.75)';
        ctx.stroke();

        // Thin dark edge lines for definition
        ctx.beginPath();
        top.forEach((p, i) => i === 0 ? ctx.moveTo(p[0], p[1]) : ctx.lineTo(p[0], p[1]));
        ctx.strokeStyle = 'rgba(90, 60, 5, 0.4)';
        ctx.lineWidth = 1;
        ctx.stroke();

        ctx.beginPath();
        bottom.forEach((p, i) => i === 0 ? ctx.moveTo(p[0], p[1]) : ctx.lineTo(p[0], p[1]));
        ctx.stroke();
    }

    function animateSilk() {
        drawRibbon();
        time += 0.006;
        requestAnimationFrame(animateSilk);
    }
    animateSilk();
}
