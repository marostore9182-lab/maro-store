from flask import Flask, render_template_string
import json

app = Flask(__name__)
WHATSAPP = "201213690424"

GAMES = {
    "Free Fire": {
        "image": "/static/images/freefire.jpg",
        "description": "جواهر وعروض خاصة",
        "normal": [
            ("110 جوهرة",60),("231 جوهرة",115),
            ("341 جوهرة",180),("460 جوهرة",230),
            ("510 جوهرة",265),("583 جوهرة",290),
            ("693 جوهرة",350),("814 جوهرة",410),
            ("924 جوهرة",530),("1045 جوهرة",580),
            ("1188 جوهرة",600),("1298 جوهرة",640),
            ("1419 جوهرة",690),("1529 جوهرة",740),
            ("1650 جوهرة",790),("1771 جوهرة",850),
            ("1880 جوهرة",900),("2002 جوهرة",1000),
            ("2233 جوهرة",1100),("2420 جوهرة",1200),
            ("3000 جوهرة",1460),("3999 جوهرة",2000),
            ("5000 جوهرة",2400),("5600 جوهرة",2800),
            ("6028 جوهرة",3000),("7000 جوهرة",3500),
            ("8000 جوهرة",4000),("9031 جوهرة",4300),
            ("10021 جوهرة",4800)
        ],
        "cumulative": [
            ("المستوى 6 - 220 جوهرة",40),
            ("المستوى 10 - 400 جوهرة",50),
            ("المستوى 15 - 400 جوهرة",50),
            ("المستوى 20 - 400 جوهرة",50),
            ("المستوى 25 - 400 جوهرة",50),
            ("المستوى 30 - 650 جوهرة",70)
        ],
        "booyah": [
            ("BOOYAH PASS",70,"/static/images/booyah-pass.jpg")
        ]
    },

    "PUBG Mobile": {
        "image": "/static/images/pubg.jpg",
        "description": "شدات واشتراكات",
        "normal": [
            ("30 شدة",34),("60 شدة",58),
            ("300 + 25 شدة",250),("600 + 60 شدة",490),
            ("1500 + 300 شدة",1210),
            ("3000 + 850 شدة",2410),
            ("6000 + 2100 شدة",4810)
        ],
        "subscriptions": [
            ("اشتراك أسبوعي",20,"/static/images/pubg-weekly.jpg"),
            ("اشتراك شهري",55,"/static/images/pubg-monthly.jpg"),
            ("اشتراك سنوي",515,"/static/images/pubg-annual.jpg")
        ]
    },

    "eFootball": {
        "image": "/static/images/efootball.jpg",
        "description": "لاعبون مميزون وعملات",
        "special": [
            ("Luis Suárez - 99 CF",50,"/static/images/suarez.png"),
            ("Essam El Hadary - 97 GK",30,"/static/images/el-hadary.png"),
            ("Iker Casillas - 100",135,"/static/images/casillas.png"),
            ("Thiago Alcântara - 98 CMF",50,"/static/images/thiago.png")
        ],
        "normal": [
            ("137 عملة",75),("315 عملة",159),
            ("578 عملة",270),("788 عملة",360),
            ("1092 عملة",490),("2237 عملة",960),
            ("3413 عملة",1410),("5985 عملة",2410),
            ("13440 عملة",5110)
        ]
    },

    "FC Mobile": {
        "image": "/static/images/fc-mobile.jpg",
        "description": "باقات نقاط FC",
        "normal": [
            ("40 نقطة FC",30),("100 نقطة FC",60),
            ("520 نقطة FC",260),("1070 نقطة FC",510),
            ("2200 نقطة FC",1010),("5750 نقطة FC",2510),
            ("12000 نقطة FC",5010)
        ]
    },

    "Roblox": {
        "image": "/static/images/roblox.jpg",
        "description": "باقات روبوكس",
        "normal": [
            ("270 روبوكس",171),("500 روبوكس",278),
            ("1000 روبوكس",547),("1500 روبوكس",815),
            ("2000 روبوكس",1084),("3625 روبوكس",1890),
            ("5250 روبوكس",2696),("11000 روبوكس",5382),
            ("24000 روبوكس",10754)
        ]
    }
}


PAGE = r"""
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MARO STORE</title>

<style>
*{
    box-sizing:border-box;
    -webkit-tap-highlight-color:transparent;
}

:root{
    --bg:#080d18;
    --card:#111d30;
    --card2:#172943;
    --blue:#287cff;
    --blue2:#55a2ff;
    --gold:#e8bd68;
    --text:#f5f8ff;
    --muted:#91a5c1;
    --border:#263d5c;
}

body{
    margin:0;
    background:var(--bg);
    color:var(--text);
    font-family:Tahoma,Arial,sans-serif;
}

button,input{
    font-family:inherit;
}

header{
    padding:18px;
    background:#0c1525;
    border-bottom:1px solid #233b5c;
    display:flex;
    align-items:center;
    justify-content:space-between;
}

.logo{
    font-size:25px;
    font-weight:900;
    direction:ltr;
}

.logo span{
    color:var(--blue2);
}

.header-label{
    color:var(--muted);
    font-size:10px;
    margin-top:5px;
}

.header-icon{
    width:44px;
    height:44px;
    border-radius:14px;
    background:linear-gradient(145deg,#275a9b,#102744);
    border:1px solid #477dbb;
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:23px;
    font-weight:bold;
}

/* INTRO VIDEO */

#introScreen{
    position:fixed;
    inset:0;
    z-index:99999;
    background:#000;
    display:flex;
    align-items:center;
    justify-content:center;
    transition:opacity .5s;
}

#introScreen video{
    width:100%;
    height:100%;
    object-fit:contain;
}

#introScreen.hide{
    opacity:0;
    pointer-events:none;
}

/* BANNER */

.hero-video{
    margin:17px;
    height:190px;
    border-radius:20px;
    overflow:hidden;
    position:relative;
    border:1px solid #315b8c;
    background:#101b2c;
}

.hero-video video{
    width:100%;
    height:100%;
    object-fit:cover;
}

.hero-overlay{
    position:absolute;
    inset:0;
    display:flex;
    flex-direction:column;
    align-items:center;
    justify-content:center;
    text-align:center;
    background:linear-gradient(90deg,#030914aa,#03091433,#030914aa);
    pointer-events:none;
}

.hero-tag{
    color:#a7ccff;
    font-size:10px;
    letter-spacing:2px;
    direction:ltr;
}

.hero-overlay h1{
    margin:12px 0 5px;
    font-size:24px;
}

.hero-overlay p{
    color:#d3e2f6;
    font-size:12px;
    line-height:1.8;
}

/* HOME */

.section{
    padding:10px 17px;
}

.section-heading{
    font-size:20px;
    font-weight:bold;
    margin:10px 0 7px;
}

.section-sub{
    color:var(--muted);
    font-size:12px;
    margin-bottom:17px;
}

.games{
    display:grid;
    grid-template-columns:repeat(2,minmax(0,1fr));
    gap:13px;
}

.game-card{
    height:175px;
    position:relative;
    border-radius:17px;
    overflow:hidden;
    border:1px solid #2b466b;
    background:linear-gradient(145deg,#1d3a60,#101a2c);
    cursor:pointer;
}

.game-card img{
    width:100%;
    height:100%;
    object-fit:cover;
    position:absolute;
    inset:0;
}

.game-card:after{
    content:"";
    position:absolute;
    inset:0;
    background:linear-gradient(to top,#050b18 0%,transparent 75%);
}

.game-info{
    position:absolute;
    bottom:13px;
    right:13px;
    z-index:2;
}

.game-info h3{
    font-size:16px;
    margin:0 0 5px;
    direction:ltr;
    text-align:right;
}

.game-info small{
    font-size:10px;
    color:#c6d8f0;
}

.game-arrow{
    position:absolute;
    left:12px;
    top:12px;
    z-index:2;
    background:#102c4ddd;
    width:30px;
    height:30px;
    display:flex;
    align-items:center;
    justify-content:center;
    border-radius:50%;
    color:#a8d0ff;
}

.game-card:last-child{
    grid-column:1/-1;
    width:calc(50% - 6.5px);
    justify-self:center;
}

/* STORE PANEL */

.panel{
    display:none;
    margin:17px;
    padding:16px;
    background:#0d1829;
    border:1px solid var(--border);
    border-radius:19px;
}

.back{
    border:0;
    background:transparent;
    color:#8fc1ff;
    padding:8px 0 17px;
    font-size:14px;
    cursor:pointer;
}

.panel-title{
    font-size:22px;
    margin:0 0 8px;
}

.panel-description{
    font-size:12px;
    color:var(--muted);
    margin-bottom:18px;
}

/* CATEGORY OPTIONS */

.options{
    display:grid;
    gap:12px;
}

.option-card{
    display:flex;
    align-items:center;
    gap:13px;
    padding:13px;
    border:1px solid #2c4b73;
    border-radius:15px;
    background:linear-gradient(120deg,#182e4c,#101b2d);
    cursor:pointer;
}

.option-card img{
    width:76px;
    height:76px;
    object-fit:cover;
    border-radius:11px;
}

.option-number{
    color:#7eb7ff;
    font-size:10px;
    margin-bottom:7px;
}

.option-card h3{
    font-size:15px;
    margin:0 0 6px;
}

.option-card p{
    color:var(--muted);
    font-size:11px;
    margin:0;
}

/* PACKAGES */

.packages{
    display:grid;
    grid-template-columns:repeat(2,minmax(0,1fr));
    gap:12px;
}

.subheading{
    grid-column:1/-1;
    color:#a8ceff;
    font-size:14px;
    font-weight:bold;
    padding:12px 2px 9px;
    border-bottom:1px solid #294361;
    margin-bottom:2px;
}

.package{
    position:relative;
    overflow:hidden;
    border:1px solid #2a4569;
    border-radius:16px;
    background:linear-gradient(160deg,#192c47,#101a2a);
    padding:12px 9px;
    text-align:center;
    min-width:0;
}

.package:before{
    content:"";
    position:absolute;
    width:90px;
    height:90px;
    top:-55px;
    left:-30px;
    background:#347fff22;
    border-radius:50%;
}

.package-image{
    height:90px;
    width:100%;
    display:flex;
    align-items:center;
    justify-content:center;
    margin-bottom:9px;
}

.package-image img{
    max-width:100%;
    max-height:90px;
    object-fit:contain;
    border-radius:10px;
}

.package-image .diamond{
    font-size:43px;
    color:#75baff;
    text-shadow:0 0 20px #287cff88;
}

.package-name{
    font-size:13px;
    font-weight:bold;
    min-height:38px;
    display:flex;
    align-items:center;
    justify-content:center;
    line-height:1.6;
    overflow-wrap:anywhere;
}

.package-price{
    color:#80baff;
    font-size:19px;
    font-weight:bold;
    margin:10px 0 12px;
}

.currency{
    color:#a9bad1;
    font-size:10px;
    font-weight:normal;
}

.choose-btn{
    width:100%;
    border:1px solid #4389e8;
    background:linear-gradient(110deg,#1764ce,#328cff);
    color:white;
    border-radius:10px;
    padding:11px 4px;
    font-size:12px;
    font-weight:bold;
    cursor:pointer;
    box-shadow:0 5px 15px #1265d533;
}

.choose-btn:active{
    transform:scale(.97);
}

.notice{
    display:none;
    background:#142a45;
    border:1px solid #355b85;
    color:#b8d7ff;
    padding:12px;
    border-radius:12px;
    font-size:11px;
    line-height:1.9;
    margin:12px 0;
}

/* ORDER FORM */

.order{
    display:none;
    margin-top:20px;
    padding:16px;
    border:1px solid #3a6390;
    border-radius:17px;
    background:linear-gradient(150deg,#142943,#0d192b);
}

.order-header{
    display:flex;
    align-items:center;
    justify-content:space-between;
    margin-bottom:15px;
}

.order-header h3{
    margin:0;
    font-size:17px;
}

.order-tag{
    color:#8fc0ff;
    background:#1b3b61;
    padding:6px 9px;
    border-radius:20px;
    font-size:10px;
}

.selected-box{
    border:1px solid #2c4b70;
    background:#0a1627;
    border-radius:12px;
    padding:13px;
    margin-bottom:17px;
}

.selected-label{
    font-size:10px;
    color:var(--muted);
    margin-bottom:8px;
}

.selected-name{
    font-size:14px;
    font-weight:bold;
    margin-bottom:8px;
}

.selected-price{
    color:#8bbfff;
    font-size:20px;
    font-weight:bold;
}

.form-label{
    display:block;
    color:#c5d7ed;
    font-size:12px;
    margin:13px 2px 7px;
}

.form-input{
    width:100%;
    padding:14px;
    background:#081321;
    border:1px solid #304e72;
    border-radius:11px;
    color:white;
    font-size:14px;
    outline:none;
}

.form-input:focus{
    border-color:#4b9bff;
    box-shadow:0 0 0 3px #287cff22;
}

.form-hint{
    color:#7f94af;
    font-size:10px;
    margin:7px 2px;
    line-height:1.7;
}

.send-btn{
    width:100%;
    padding:15px;
    margin-top:16px;
    border:0;
    border-radius:12px;
    color:white;
    background:linear-gradient(110deg,#167a55,#20a879);
    font-weight:bold;
    font-size:14px;
    cursor:pointer;
    box-shadow:0 6px 18px #13a87825;
}

.send-btn:active{
    transform:scale(.98);
}

.cancel-btn{
    width:100%;
    padding:11px;
    margin-top:9px;
    border:1px solid #344b67;
    background:transparent;
    color:#a9bad0;
    border-radius:10px;
    cursor:pointer;
}

/* SUPPORT */

.support{
    margin:20px 17px;
    padding:18px;
    background:#101d30;
    border:1px solid #263f60;
    border-radius:16px;
}

.support h3{
    margin-top:0;
}

.support p{
    color:var(--muted);
    font-size:12px;
    line-height:1.9;
}

.support a{
    display:block;
    text-align:center;
    text-decoration:none;
    padding:13px;
    background:#216fe0;
    border-radius:10px;
    color:white;
    font-size:13px;
    font-weight:bold;
}

footer{
    padding:25px;
    text-align:center;
    color:#7186a2;
    font-size:11px;
    line-height:2;
}

.empty{
    grid-column:1/-1;
    text-align:center;
    color:var(--muted);
    padding:20px;
}

@media(min-width:600px){
    body{
        max-width:650px;
        margin:auto;
        border-left:1px solid #1b2b42;
        border-right:1px solid #1b2b42;
    }
}
</style>
</head>

<body>

<div id="introScreen">
    <video id="introVideo" autoplay muted playsinline preload="auto">
        <source src="/static/videos/intro.mp4" type="video/mp4">
    </video>
</div>

<header>
    <div>
        <div class="logo">MARO <span>STORE</span></div>
        <div class="header-label">متجرك المفضل للألعاب</div>
    </div>
    <div class="header-icon">M</div>
</header>

<div class="hero-video">
    <video autoplay muted loop playsinline preload="auto">
        <source src="/static/maro-video.mp4" type="video/mp4">
    </video>

    <div class="hero-overlay">
        <div class="hero-tag">WELCOME TO MARO STORE</div>
        <h1>ارتقِ بمستوى لعبك</h1>
        <p>كل باقات الألعاب في مكان واحد<br>اختر لعبتك واطلب بسهولة</p>
    </div>
</div>

<div class="section" id="homeSection">
    <div class="section-heading">متجر الألعاب</div>
    <div class="section-sub">اختر اللعبة لعرض الباقات والأسعار</div>
    <div class="games" id="gamesGrid"></div>
</div>

<div class="panel" id="panel">

    <button class="back" onclick="goBack()">← الرجوع</button>

    <h2 class="panel-title" id="panelTitle"></h2>
    <div class="panel-description" id="panelDescription"></div>

    <div class="notice" id="notice">
        عروض الشحن التراكمي مخصصة للحسابات المؤهلة.
    </div>

    <div class="options" id="options"></div>
    <div class="packages" id="packages"></div>

    <div class="order" id="order">

        <div class="order-header">
            <h3>إتمام طلبك</h3>
            <span class="order-tag">MARO STORE</span>
        </div>

        <div class="selected-box">
            <div class="selected-label">الباقة المختارة</div>
            <div class="selected-name" id="selectedName"></div>
            <div class="selected-price" id="selectedPrice"></div>
        </div>

        <label class="form-label" for="playerId">
            ID اللاعب <span style="color:#ff7777">*</span>
        </label>

        <input
            class="form-input"
            id="playerId"
            type="text"
            placeholder="اكتب ID اللاعب هنا"
            autocomplete="off"
        >

        <div class="form-hint">
            تأكد من كتابة ID بشكل صحيح قبل إرسال الطلب.
        </div>

        <label class="form-label" for="playerName">
            اسم العميل (اختياري)
        </label>

        <input
            class="form-input"
            id="playerName"
            type="text"
            placeholder="اكتب اسمك"
            autocomplete="off"
        >

        <button class="send-btn" onclick="sendOrder()">
            إرسال الطلب عبر واتساب
        </button>

        <button class="cancel-btn" onclick="cancelOrder()">
            إلغاء الاختيار
        </button>

    </div>
</div>

<div class="support">
    <h3>خدمة العملاء</h3>
    <p>للاستفسارات أو المساعدة في الطلبات، تواصل مع فريق MARO STORE.</p>
    <a href="https://wa.me/{{ whatsapp }}" target="_blank">
        التواصل مع الدعم
    </a>
</div>

<footer>
    MARO STORE © 2026<br>
    جميع الحقوق محفوظة
</footer>

<script>

const games = {{ games_json|safe }};
const whatsapp = "{{ whatsapp }}";

const intro = document.getElementById("introScreen");
const introVideo = document.getElementById("introVideo");

function closeIntro(){
    if(!intro || intro.classList.contains("hide")) return;

    intro.classList.add("hide");

    setTimeout(()=>{
        if(intro.parentNode){
            intro.remove();
        }
    },500);
}

introVideo.addEventListener("ended",closeIntro);
introVideo.addEventListener("error",closeIntro);
setTimeout(closeIntro,7000);

let currentGame = "";
let currentType = "normal";
let selected = null;
let currentScreen = "home";

function el(id){
    return document.getElementById(id);
}

function resetOrder(){
    selected = null;
    el("order").style.display = "none";
    el("playerId").value = "";
    el("playerName").value = "";
}

function renderGames(){

    const grid = el("gamesGrid");
    grid.innerHTML = "";

    Object.entries(games).forEach(([name,game])=>{

        const card = document.createElement("div");
        card.className = "game-card";

        const img = document.createElement("img");
        img.src = game.image;
        img.alt = name;

        img.onerror = function(){
            this.style.display = "none";
        };

        const info = document.createElement("div");
        info.className = "game-info";

        const title = document.createElement("h3");
        title.textContent = name;

        const desc = document.createElement("small");
        desc.textContent = game.description;

        const arrow = document.createElement("div");
        arrow.className = "game-arrow";
        arrow.textContent = "←";

        info.append(title,desc);
        card.append(img,arrow,info);

        card.onclick = ()=>openGame(name);

        grid.appendChild(card);
    });
}

function showPanel(){

    el("homeSection").style.display = "none";
    el("panel").style.display = "block";

    el("panel").scrollIntoView({
        behavior:"smooth"
    });
}

function openGame(name){

    currentGame = name;
    currentType = "normal";
    currentScreen = "game";

    resetOrder();
    showPanel();

    el("panelTitle").textContent = name;
    el("panelDescription").textContent =
        "اختر نوع الخدمة المطلوبة";

    el("packages").innerHTML = "";
    el("notice").style.display = "none";

    if(name === "Free Fire"){
        showFreeFireMenu();
        return;
    }

    if(name === "eFootball"){
        showEfootball();
        return;
    }

    if(name === "PUBG Mobile"){
        showPUBG();
        return;
    }

    showPackages("normal");
}

function showFreeFireMenu(){

    currentScreen = "freefire-menu";
    resetOrder();

    el("panelTitle").textContent = "Free Fire";
    el("panelDescription").textContent =
        "اختر نوع الشحن المطلوب";

    el("options").style.display = "grid";
    el("packages").style.display = "none";

    const opts = [
        {
            type:"normal",
            number:"01",
            title:"شحن الجواهر",
            description:"جميع باقات الجواهر والأسعار"
        },
        {
            type:"cumulative",
            number:"02",
            title:"العروض التراكمية",
            description:"عروض المستويات والشحن التراكمي"
        },
        {
            type:"booyah",
            number:"03",
            title:"BOOYAH PASS",
            description:"باقة البويا باس المميزة",
            image:"/static/images/booyah-pass.jpg"
        }
    ];

    const box = el("options");
    box.innerHTML = "";

    opts.forEach(o=>{

        const c = document.createElement("div");
        c.className = "option-card";

        if(o.image){

            const img = document.createElement("img");
            img.src = o.image;
            img.alt = o.title;

            img.onerror = function(){
                this.style.display = "none";
            };

            c.appendChild(img);
        }

        const details = document.createElement("div");

        const n = document.createElement("div");
        n.className = "option-number";
        n.textContent = "الخدمة رقم " + o.number;

        const h = document.createElement("h3");
        h.textContent = o.title;

        const p = document.createElement("p");
        p.textContent = o.description;

        details.append(n,h,p);
        c.appendChild(details);

        c.onclick = ()=>showPackages(o.type);

        box.appendChild(c);
    });
}

function showEfootball(){

    currentScreen = "efootball";
    currentType = "special";

    resetOrder();

    el("options").style.display = "none";
    el("packages").style.display = "grid";
    el("packages").innerHTML = "";

    el("panelTitle").textContent = "eFootball";
    el("panelDescription").textContent =
        "اختر اللاعب أو باقة العملات";

    addHeading("اللاعبون المميزون");
    renderItems(games["eFootball"].special);

    addHeading("باقات العملات");
    renderItems(games["eFootball"].normal);
}

function showPUBG(){

    currentScreen = "pubg";
    currentType = "normal";

    resetOrder();

    el("options").style.display = "none";
    el("packages").style.display = "grid";
    el("packages").innerHTML = "";

    el("panelTitle").textContent = "PUBG Mobile";
    el("panelDescription").textContent =
        "باقات الشدات والاشتراكات";

    addHeading("باقات الشدات");
    renderItems(games["PUBG Mobile"].normal);

    addHeading("الاشتراكات");
    renderItems(games["PUBG Mobile"].subscriptions);
}

function showPackages(type){

    currentType = type;
    currentScreen = "packages";

    resetOrder();

    el("options").style.display = "none";
    el("packages").style.display = "grid";
    el("packages").innerHTML = "";

    el("notice").style.display =
        type === "cumulative" ? "block" : "none";

    const titles = {
        normal:"شحن الجواهر",
        cumulative:"العروض التراكمية",
        booyah:"BOOYAH PASS"
    };

    el("panelTitle").textContent =
        currentGame === "Free Fire"
        ? titles[type]
        : currentGame;

    el("panelDescription").textContent =
        "اختر الباقة المناسبة لك";

    const items = games[currentGame][type] || [];

    if(!items.length){

        el("packages").innerHTML =
            '<div class="empty">لا توجد باقات متاحة حالياً</div>';

        return;
    }

    if(type === "booyah"){
        addHeading("باقة BOOYAH PASS");
    }else if(type === "cumulative"){
        addHeading("عروض المستويات");
    }else{
        addHeading("الباقات المتاحة");
    }

    renderItems(items);
}

function addHeading(title){

    const h = document.createElement("div");
    h.className = "subheading";
    h.textContent = title;

    el("packages").appendChild(h);
}

function renderItems(items){

    items.forEach(item=>{
        addPackage(item);
    });
}

function addPackage(item){

    const card = document.createElement("div");
    card.className = "package";

    const imageBox = document.createElement("div");
    imageBox.className = "package-image";

    if(item[2]){

        const img = document.createElement("img");
        img.src = item[2];
        img.alt = item[0];

        img.onerror = function(){
            this.style.display = "none";

            const fallback = document.createElement("div");
            fallback.className = "diamond";
            fallback.textContent = "◆";

            imageBox.appendChild(fallback);
        };

        imageBox.appendChild(img);

    }else{

        const diamond = document.createElement("div");
        diamond.className = "diamond";
        diamond.textContent =
            currentGame === "Free Fire" ? "◆" : "✦";

        imageBox.appendChild(diamond);
    }

    const name = document.createElement("div");
    name.className = "package-name";
    name.textContent = item[0];

    const price = document.createElement("div");
    price.className = "package-price";
    price.innerHTML =
        item[1] + ' <span class="currency">جنيه</span>';

    const btn = document.createElement("button");
    btn.className = "choose-btn";
    btn.textContent = "اختيار الباقة";

    btn.onclick = ()=>choosePackage(item);

    card.append(imageBox,name,price,btn);

    el("packages").appendChild(card);
}

function choosePackage(item){

    selected = item;

    el("selectedName").textContent = item[0];

    el("selectedPrice").textContent =
        item[1] + " جنيه";

    el("order").style.display = "block";

    el("order").scrollIntoView({
        behavior:"smooth",
        block:"center"
    });
}

function cancelOrder(){

    resetOrder();
}

function sendOrder(){

    const id = el("playerId").value.trim();
    const name = el("playerName").value.trim();

    if(!id){
        alert("من فضلك اكتب ID اللاعب");
        el("playerId").focus();
        return;
    }

    if(!selected){
        alert("اختر الباقة أولاً");
        return;
    }

    let typeName = "باقة عادية";

    if(currentType === "cumulative"){
        typeName = "عرض تراكمي";
    }

    if(currentType === "booyah"){
        typeName = "BOOYAH PASS";
    }

    if(currentGame === "PUBG Mobile" && selected[2]){
        typeName = "اشتراك ببجي";
    }

    if(currentGame === "eFootball" && selected[2]){
        typeName = "لاعب مميز";
    }

    const message =
        "طلب جديد من MARO STORE\n\n" +
        "اللعبة: " + currentGame + "\n" +
        "القسم: " + typeName + "\n" +
        "الباقة: " + selected[0] + "\n" +
        "السعر: " + selected[1] + " جنيه\n" +
        "ID اللاعب: " + id + "\n" +
        "اسم العميل: " + (name || "غير محدد");

    const url =
        "https://wa.me/" + whatsapp +
        "?text=" + encodeURIComponent(message);

    window.location.href = url;
}

function goBack(){

    if(currentScreen === "packages" &&
       currentGame === "Free Fire"){

        showFreeFireMenu();
        return;
    }

    if(currentScreen === "freefire-menu" ||
       currentScreen === "efootball" ||
       currentScreen === "pubg" ||
       currentScreen === "game"){

        el("panel").style.display = "none";
        el("homeSection").style.display = "block";

        currentScreen = "home";
        currentGame = "";

        resetOrder();
    }
}

renderGames();

</script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(
        PAGE,
        games_json=json.dumps(GAMES, ensure_ascii=False),
        whatsapp=WHATSAPP
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
)
