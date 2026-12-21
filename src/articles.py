TOPICS = [
    ("web-development", "Web Development", "Matutong gumawa ng website mula HTML, CSS at JavaScript hanggang sa pag-publish nito nang libre."),
    ("programming", "Programming", "Python, Git at mga pangunahing kaalaman sa pagko-code para sa mga baguhan."),
    ("windows", "Windows at Computer", "Mga tip para mapabilis, maayos at maprotektahan ang iyong Windows na computer."),
    ("seguridad", "Internet at Seguridad", "Paano protektahan ang iyong mga account, data at Wi-Fi mula sa hacker at scammer."),
]

# (slug, topic, title, description, body_html)
ARTICLES = []

def add(slug, topic, title, desc, body):
    ARTICLES.append((slug, topic, title, desc, body))

# ---------------- WEB DEVELOPMENT ----------------
add("html-para-sa-baguhan", "web-development",
"HTML para sa baguhan: Gawin ang una mong web page",
"Alamin ang mga pangunahing HTML tag at gumawa ng sarili mong web page gamit lang ang Notepad at browser.",
"""
<p>Ang <strong>HTML</strong> (HyperText Markup Language) ang pundasyon ng bawat website. Ito ang nagsasabi sa browser kung ano ang heading, talata, larawan at link. Hindi mo kailangan ng mamahaling software: sapat na ang text editor at browser.</p>
<h2>Ano ang kailangan mo</h2>
<ul><li>Text editor: Notepad (kasama na sa Windows) o ang libreng <strong>Visual Studio Code</strong></li><li>Browser: Chrome, Edge o Firefox</li></ul>
<h2>Hakbang 1: Gumawa ng file</h2>
<p>Gumawa ng bagong folder, halimbawa <code>unang-website</code>. Sa loob nito, gumawa ng file na <code>index.html</code>. Siguraduhing <code>.html</code> ang dulo at hindi <code>.txt</code>.</p>
<h2>Hakbang 2: Isulat ang basic na istruktura</h2>
<pre><code>&lt;!DOCTYPE html&gt;
&lt;html lang="fil"&gt;
&lt;head&gt;
  &lt;meta charset="utf-8"&gt;
  &lt;title&gt;Ang Una Kong Website&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
  &lt;h1&gt;Kumusta, mundo!&lt;/h1&gt;
  &lt;p&gt;Ito ang una kong web page.&lt;/p&gt;
&lt;/body&gt;
&lt;/html&gt;</code></pre>
<p>I-save, tapos i-double-click ang file. Bubukas ito sa browser at makikita mo ang heading at talata.</p>
<h2>Mga pangunahing tag na dapat mong alam</h2>
<ul>
<li><code>&lt;h1&gt;</code> hanggang <code>&lt;h6&gt;</code>: mga heading, mula pinakamalaki hanggang pinakamaliit</li>
<li><code>&lt;p&gt;</code>: talata</li>
<li><code>&lt;a href="https://example.com"&gt;Link&lt;/a&gt;</code>: link papunta sa ibang page</li>
<li><code>&lt;img src="larawan.jpg" alt="Paglalarawan"&gt;</code>: larawan. Laging lagyan ng <code>alt</code> para sa accessibility.</li>
<li><code>&lt;ul&gt;</code> at <code>&lt;li&gt;</code>: listahan na may bullet; <code>&lt;ol&gt;</code> para sa may numero</li>
<li><code>&lt;div&gt;</code>: lalagyan para sa pag-aayos ng layout</li>
</ul>
<h2>Hakbang 3: Magdagdag ng listahan at link</h2>
<pre><code>&lt;h2&gt;Mga paborito kong pagkain&lt;/h2&gt;
&lt;ul&gt;
  &lt;li&gt;Adobo&lt;/li&gt;
  &lt;li&gt;Sinigang&lt;/li&gt;
  &lt;li&gt;Pancit&lt;/li&gt;
&lt;/ul&gt;
&lt;p&gt;Matuto pa sa &lt;a href="https://developer.mozilla.org"&gt;MDN Web Docs&lt;/a&gt;.&lt;/p&gt;</code></pre>
<h2>Mga karaniwang pagkakamali</h2>
<ul><li><strong>Nakalimutang isara ang tag.</strong> Karamihan ng tag ay may pambukas at pansara, tulad ng <code>&lt;p&gt;</code> at <code>&lt;/p&gt;</code>.</li><li><strong>Maling path ng larawan.</strong> Kung nasa parehong folder ang larawan, pangalan lang ng file ang ilagay.</li><li><strong>Kakaibang letra (hal. ñ) na sira.</strong> Siguraduhing may <code>&lt;meta charset="utf-8"&gt;</code>.</li></ul>
<h2>Sunod na hakbang</h2>
<p>Kapag kabisado mo na ang HTML, pagandahin ang itsura gamit ang CSS. Basahin ang <a href="css-flexbox-at-grid.html">CSS Flexbox at Grid</a>.</p>
""")

add("css-flexbox-at-grid", "web-development",
"CSS Flexbox at Grid: Madaling paraan ng pag-aayos ng layout",
"Matutunan kung kailan gagamitin ang Flexbox at kailan ang CSS Grid, may mga halimbawang pwedeng kopyahin.",
"""
<p>Dati, mahirap ayusin ang layout ng website. Ngayon, dalawang feature ng CSS ang halos sumasagot sa lahat: <strong>Flexbox</strong> at <strong>Grid</strong>.</p>
<h2>Kailan gagamitin ang alin</h2>
<ul><li><strong>Flexbox:</strong> para sa isang direksyon, isang hilera o isang kolum. Halimbawa: navigation bar, hanay ng mga button.</li><li><strong>Grid:</strong> para sa dalawang direksyon, hilera at kolum nang sabay. Halimbawa: gallery ng mga larawan, layout ng buong page.</li></ul>
<h2>Flexbox: navigation bar</h2>
<pre><code>&lt;nav class="menu"&gt;
  &lt;a href="#"&gt;Home&lt;/a&gt;
  &lt;a href="#"&gt;Tutorials&lt;/a&gt;
  &lt;a href="#"&gt;Contact&lt;/a&gt;
&lt;/nav&gt;

.menu {
  display: flex;
  justify-content: space-between; /* pagitan sa pahalang */
  align-items: center;            /* gitna sa patayo */
  gap: 16px;
}</code></pre>
<p>Mga mahalagang property:</p>
<ul><li><code>justify-content</code>: ayos sa pangunahing direksyon (<code>flex-start</code>, <code>center</code>, <code>space-between</code>)</li><li><code>align-items</code>: ayos sa kabilang direksyon</li><li><code>flex-direction: column</code>: gawing patayo ang ayos</li><li><code>flex-wrap: wrap</code>: lumipat sa susunod na linya kapag kulang ang lapad</li></ul>
<h2>Paano igitna ang kahit ano</h2>
<pre><code>.lalagyan {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
}</code></pre>
<h2>Grid: responsive na gallery</h2>
<pre><code>.gallery {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 12px;
}</code></pre>
<p>Ang linyang <code>repeat(auto-fill, minmax(200px, 1fr))</code> ang sikreto: awtomatikong dadami o mababawasan ang kolum depende sa lapad ng screen, kaya gumagana ito sa cellphone at desktop nang walang media query.</p>
<h2>Grid: layout ng buong page</h2>
<pre><code>.page {
  display: grid;
  grid-template-columns: 250px 1fr;
  grid-template-areas:
    "header header"
    "sidebar main"
    "footer footer";
  gap: 16px;
}
header  { grid-area: header; }
aside   { grid-area: sidebar; }
main    { grid-area: main; }
footer  { grid-area: footer; }

@media (max-width: 700px) {
  .page {
    grid-template-columns: 1fr;
    grid-template-areas: "header" "main" "sidebar" "footer";
  }
}</code></pre>
<h2>Tip</h2>
<p>Pwede mong pagsamahin ang dalawa: Grid para sa malaking layout ng page, Flexbox para sa maliliit na bahagi sa loob nito. Gamitin ang <strong>Inspect</strong> (pindutin ang F12) sa Chrome para makita ang mga grid at flex line habang nag-aayos.</p>
""")

add("javascript-basics", "web-development",
"JavaScript basics: Variables, function at events",
"Panimulang gabay sa JavaScript: paano mag-imbak ng data, gumawa ng function, at sumagot sa click ng user.",
"""
<p>Kung ang HTML ang istruktura at ang CSS ang disenyo, ang <strong>JavaScript</strong> ang nagbibigay-buhay sa website: mga button na may ginagawa, form na nagche-check ng input, at content na nagbabago nang hindi nire-reload ang page.</p>
<h2>Saan isusulat ang JavaScript</h2>
<pre><code>&lt;script src="app.js"&gt;&lt;/script&gt;</code></pre>
<p>Ilagay ito bago ang <code>&lt;/body&gt;</code>. Para makita ang output at error, buksan ang <strong>Console</strong> (F12, tapos tab na Console).</p>
<h2>Variables</h2>
<pre><code>const pangalan = "Juan";  // hindi na papalitan
let edad = 20;            // pwedeng palitan
edad = edad + 1;
console.log(pangalan + " ay " + edad + " taong gulang");</code></pre>
<p>Gamitin ang <code>const</code> bilang default, at <code>let</code> lang kapag kailangang baguhin ang value. Iwasan ang lumang <code>var</code>.</p>
<h2>Mga uri ng data</h2>
<ul><li>String: <code>"Kumusta"</code></li><li>Number: <code>42</code>, <code>3.14</code></li><li>Boolean: <code>true</code>, <code>false</code></li><li>Array: <code>["mansanas", "saging"]</code></li><li>Object: <code>{ pangalan: "Ana", edad: 21 }</code></li></ul>
<h2>Functions</h2>
<pre><code>function kabuuan(presyo, dami) {
  return presyo * dami;
}
console.log(kabuuan(25, 4)); // 100

// arrow function, mas maikling paraan
const may_vat = (halaga) =&gt; halaga * 1.12;</code></pre>
<h2>Kondisyon at loop</h2>
<pre><code>const marka = 85;
if (marka &gt;= 75) {
  console.log("Pasado");
} else {
  console.log("Bagsak");
}

const prutas = ["mangga", "saging", "pinya"];
for (const p of prutas) {
  console.log(p);
}</code></pre>
<h2>Events: sumagot sa click</h2>
<pre><code>&lt;button id="bilang"&gt;Pindutin ako&lt;/button&gt;
&lt;p id="output"&gt;0&lt;/p&gt;

const button = document.getElementById("bilang");
const output = document.getElementById("output");
let count = 0;

button.addEventListener("click", () =&gt; {
  count++;
  output.textContent = count;
});</code></pre>
<p>Iyan ang pinakasimpleng interactive na page: tuwing pipindutin ang button, tataas ang numero.</p>
<h2>Mga tip</h2>
<ul><li>Gamitin ang <code>===</code> sa paghahambing, hindi <code>==</code>.</li><li>Basahin ang pulang error sa Console: kadalasan sinasabi nito ang eksaktong linya ng mali.</li><li>Gumawa ng maliliit na project: calculator, to-do list, o quiz. Doon ka pinakamabilis matututo.</li></ul>
""")

add("libreng-website-github-pages", "web-development",
"Paano gumawa ng libreng website gamit ang GitHub Pages",
"Step-by-step na gabay sa paggawa at pag-publish ng libreng website gamit ang GitHub Pages.",
"""
<p>Isa sa pinakamadaling paraan para magkaroon ng sariling website nang walang bayad ay ang <strong>GitHub Pages</strong>. Ang site na binabasa mo ngayon ay naka-host dito.</p>
<h2>1. Gumawa ng GitHub account at repository</h2>
<p>Mag-sign up sa GitHub at gumawa ng bagong repository. Kung gusto mong nasa <code>username.github.io</code> mismo ang website, pangalanan ang repo nang eksaktong <code>username.github.io</code>. Kung project site lang, kahit anong pangalan ay pwede, at lalabas ito sa <code>username.github.io/pangalan-ng-repo/</code>. Para sa libreng account, dapat <strong>Public</strong> ang repo.</p>
<h2>2. Maglagay ng index.html</h2>
<p>Ang <code>index.html</code> ang unang file na binubuksan ng browser. Pwede mo itong i-upload gamit ang <strong>Add file &rarr; Upload files</strong> sa GitHub, o i-push gamit ang Git. Basahin ang <a href="../tutorials/git-at-github-para-sa-baguhan.html">Git at GitHub para sa baguhan</a>.</p>
<h2>3. I-on ang GitHub Pages</h2>
<p>Pumunta sa <strong>Settings &rarr; Pages</strong> ng repo. Sa "Build and deployment", piliin ang <strong>Deploy from a branch</strong>, ang <code>main</code> branch at ang <code>/ (root)</code> folder. I-save at maghintay ng isa o dalawang minuto.</p>
<h2>4. Buksan ang site</h2>
<p>Lalabas sa itaas ng Pages settings ang link ng site mo. Tuwing magpu-push ka ng pagbabago, awtomatikong maa-update ang site.</p>
<h2>Mga karaniwang problema</h2>
<ul><li><strong>404 "Site not found":</strong> Siguraduhing may <code>index.html</code> sa tamang folder at naka-on ang Pages.</li><li><strong>Walang CSS:</strong> Sa project site, gumamit ng relative path (hal. <code>style.css</code>), hindi path na nagsisimula sa <code>/</code>.</li><li><strong>Hindi agad nagbabago:</strong> I-refresh nang walang cache (Ctrl+Shift+R).</li><li><strong>Naaalis ang folder na may underscore:</strong> Magdagdag ng walang laman na file na <code>.nojekyll</code>.</li></ul>
<h2>Sariling domain</h2>
<p>Pwede kang bumili ng domain (hal. <code>.com</code>) at ikabit ito sa GitHub Pages sa parehong Settings page, sa "Custom domain". Libre pa rin ang hosting at may libreng HTTPS.</p>
""")

# ---------------- PROGRAMMING ----------------
add("mag-install-ng-python-sa-windows", "programming",
"Paano mag-install ng Python sa Windows at patakbuhin ang unang script",
"Gabay sa pag-install ng Python sa Windows 10 at 11, kasama ang pag-ayos ng 'python is not recognized' na error.",
"""
<p>Ang <strong>Python</strong> ay isa sa pinakamadaling programming language para sa baguhan, at ginagamit ito sa automation, data analysis, web at AI.</p>
<h2>Hakbang 1: I-download</h2>
<p>Pumunta sa opisyal na site na <strong>python.org</strong>, pindutin ang <strong>Downloads</strong>, at i-download ang pinakabagong bersyon para sa Windows. Iwasan ang pag-download sa ibang site.</p>
<h2>Hakbang 2: I-install (huwag laktawan ito)</h2>
<p>Sa unang screen ng installer, <strong>lagyan ng check ang "Add python.exe to PATH"</strong> bago pindutin ang Install Now. Ito ang pinakamadalas makalimutan, at ito ang dahilan ng error na "python is not recognized".</p>
<h2>Hakbang 3: I-check kung gumagana</h2>
<p>Buksan ang <strong>Command Prompt</strong> (pindutin ang Windows key, i-type ang <code>cmd</code>) at i-type:</p>
<pre><code>python --version</code></pre>
<p>Dapat may lumabas na tulad ng <code>Python 3.x.x</code>.</p>
<h2>Hakbang 4: Ang una mong script</h2>
<p>Gumawa ng file na <code>hello.py</code> na may laman:</p>
<pre><code>pangalan = input("Ano ang pangalan mo? ")
print(f"Kumusta, {pangalan}! Maligayang pagdating sa Python.")</code></pre>
<p>Sa Command Prompt, pumunta sa folder ng file at patakbuhin:</p>
<pre><code>cd Desktop
python hello.py</code></pre>
<h2>Pag-install ng library gamit ang pip</h2>
<p>Ang <code>pip</code> ang ginagamit para mag-install ng dagdag na library:</p>
<pre><code>python -m pip install requests</code></pre>
<h2>Kung "python is not recognized"</h2>
<ol><li>Patakbuhin ulit ang installer, piliin ang <strong>Modify</strong>, at siguraduhing naka-check ang "Add Python to environment variables".</li><li>O kaya gamitin ang <code>py</code> sa halip na <code>python</code> (hal. <code>py hello.py</code>).</li><li>Isara at buksan ulit ang Command Prompt pagkatapos ng pagbabago.</li></ol>
<h2>Magandang editor</h2>
<p>I-install ang <strong>Visual Studio Code</strong> at ang Python extension nito para may kulay ang code, may auto-complete, at may Run button.</p>
<p>Sunod: subukan ang <a href="python-auto-rename-ng-files.html">pag-automate ng pag-rename ng mga file gamit ang Python</a>.</p>
""")

add("python-auto-rename-ng-files", "programming",
"Python automation: Mag-rename ng daan-daang file sa isang iglap",
"Gumawa ng maikling Python script na awtomatikong nagre-rename ng maraming file, tulad ng mga larawan o dokumento.",
"""
<p>Nakakapagod mag-rename ng 200 na larawan isa-isa. Sa ilang linya ng Python, magagawa ito sa loob ng isang segundo. Ito ay magandang unang automation project.</p>
<h2>Ang sitwasyon</h2>
<p>May folder ka ng mga larawan na may pangalang tulad ng <code>IMG_20261201_083015.jpg</code>, at gusto mo silang gawing <code>outing-001.jpg</code>, <code>outing-002.jpg</code> at iba pa.</p>
<h2>Ang script</h2>
<pre><code>from pathlib import Path

folder = Path(r"C:\\Users\\IkawMismo\\Pictures\\outing")
prefix = "outing"

files = sorted(p for p in folder.iterdir()
               if p.suffix.lower() in {".jpg", ".jpeg", ".png"})

for i, file in enumerate(files, start=1):
    bagong_pangalan = f"{prefix}-{i:03d}{file.suffix.lower()}"
    target = file.with_name(bagong_pangalan)
    if target.exists():
        print("Laktaw, may ganito nang file:", target.name)
        continue
    print(file.name, "-&gt;", bagong_pangalan)
    file.rename(target)

print("Tapos na!", len(files), "file ang na-proseso.")</code></pre>
<h2>Paliwanag</h2>
<ul>
<li><code>Path(...)</code>: tinutukoy ang folder. Ang <code>r</code> bago ang string ay para hindi magulo ang backslash sa Windows path.</li>
<li><code>sorted(...)</code>: inaayos ang mga file ayon sa pangalan para tama ang pagkakasunod.</li>
<li><code>p.suffix.lower()</code>: kinukuha ang extension, para larawan lang ang galawin.</li>
<li><code>{i:03d}</code>: ginagawang tatlong digit ang numero (001, 002...), para tama ang ayos kapag sinort.</li>
<li>Ang <code>if target.exists()</code> ay pananggalang para hindi ma-overwrite ang file na may ganoon nang pangalan.</li>
</ul>
<h2>Subukan muna nang ligtas (dry run)</h2>
<p>Bago totohanin, i-comment out muna ang <code>file.rename(target)</code> sa pamamagitan ng paglalagay ng <code>#</code> sa unahan. Makikita mo ang magiging bagong pangalan nang walang nababago. Kapag tama na, alisin ang <code>#</code> at patakbuhin ulit. Mas mabuti pa, <strong>kopyahin muna ang folder</strong> bilang backup.</p>
<h2>Iba pang ideya</h2>
<ul><li>Lagyan ng petsa ang pangalan gamit ang <code>file.stat().st_mtime</code> at <code>datetime</code></li><li>Ilipat ang mga file sa folder ayon sa extension (lahat ng PDF sa isang folder, larawan sa iba)</li><li>Palitan ang espasyo ng gitling sa lahat ng pangalan</li></ul>
""")

add("git-at-github-para-sa-baguhan", "programming",
"Git at GitHub para sa baguhan: commit, push at pull",
"Unawain ang Git at GitHub at matutunan ang mga pinakamadalas na command sa tamang pagkakasunod.",
"""
<p>Ang <strong>Git</strong> ay programa na nagtatala ng bawat pagbabago sa code mo, parang "save point" sa laro. Ang <strong>GitHub</strong> naman ay website kung saan mo iniimbak online ang mga Git project para may backup at para makapag-collaborate.</p>
<h2>Pag-install</h2>
<p>I-download ang Git mula sa <strong>git-scm.com</strong> at i-install gamit ang mga default na setting. Pagkatapos, itakda ang pangalan at email mo (isang beses lang):</p>
<pre><code>git config --global user.name "Pangalan Mo"
git config --global user.email "email@halimbawa.com"</code></pre>
<h2>Ang pangunahing daloy</h2>
<pre><code>git init                 # gawing Git project ang folder
git add .                # ihanda ang lahat ng binago
git commit -m "Unang bersyon"   # i-save bilang snapshot
git status               # tingnan kung ano ang nabago
git log --oneline        # tingnan ang kasaysayan</code></pre>
<h2>Ikonekta sa GitHub</h2>
<ol><li>Gumawa ng bagong repository sa GitHub (walang README para malinis).</li><li>Kopyahin ang URL ng repo at patakbuhin:</li></ol>
<pre><code>git remote add origin https://github.com/username/pangalan-ng-repo.git
git branch -M main
git push -u origin main</code></pre>
<p>Sa susunod, <code>git push</code> na lang ang kailangan.</p>
<h2>Kunin ang pinakabago</h2>
<pre><code>git pull       # kunin ang mga pagbabago mula sa GitHub
git clone URL  # kopyahin ang buong project sa bagong computer</code></pre>
<h2>Magandang commit message</h2>
<p>Isulat kung <em>ano</em> ang ginawa, maikli at malinaw: "Ayusin ang layout ng menu sa mobile" ay mas mabuti kaysa "update".</p>
<h2>Mga dapat iwasan</h2>
<ul><li><strong>Huwag i-commit ang password o API key.</strong> Gumawa ng file na <code>.gitignore</code> at ilagay doon ang mga file na hindi dapat i-upload, tulad ng <code>.env</code>.</li><li>Huwag gamitin ang <code>git push --force</code> kung hindi mo alam ang epekto. Pwedeng mabura ang gawa ng iba.</li><li>Mag-commit nang madalas at maliliit, hindi isang malaking commit sa dulo ng linggo.</li></ul>
""")

add("payroll-computation-sa-javascript", "programming",
"Paano gumawa ng simpleng payroll calculator sa JavaScript",
"Matutunan ang lohika ng payroll: gross pay, overtime, kaltas at net pay, at ang tamang paraan ng pagkalkula ng pera sa code.",
"""
<p>Ang payroll calculator ay magandang practice project dahil may totoong lohika ito: pagkalkula, kondisyon at pagpapakita ng resulta.</p>
<h2>1. Gross pay</h2>
<pre><code>function grossPay(dailyRate, araw, otOras) {
  const hourly = dailyRate / 8;
  const overtime = otOras * hourly * 1.25; // regular na OT premium
  return dailyRate * araw + overtime;
}</code></pre>
<h2>2. Mga kaltas</h2>
<p>Ilagay ang mga rate sa isang hiwalay na object para madaling palitan kapag nagbago ang patakaran ng gobyerno:</p>
<pre><code>const RATES = {
  sss: 0.05,         // halimbawa lang, i-check ang pinakabagong table
  philhealth: 0.025,
  pagibig: 100,      // fixed na halaga, halimbawa
};

function kaltas(gross) {
  return {
    sss: gross * RATES.sss,
    philhealth: gross * RATES.philhealth,
    pagibig: RATES.pagibig,
  };
}</code></pre>
<h2>3. Net pay</h2>
<pre><code>function netPay(gross, deductions) {
  const total = Object.values(deductions).reduce((a, b) =&gt; a + b, 0);
  return gross - total;
}</code></pre>
<h2>Iwasan ang floating-point error</h2>
<p>Sa JavaScript, <code>0.1 + 0.2</code> ay <code>0.30000000000000004</code>. Sa pera, mapanganib ito. Dalawang solusyon:</p>
<ul><li>Kalkulahin sa <strong>sentimo</strong> (integer), saka hatiin sa 100 kapag ipapakita na.</li><li>I-round sa dulo: <code>Math.round(halaga * 100) / 100</code>.</li></ul>
<h2>Ipakita nang maayos</h2>
<pre><code>const peso = new Intl.NumberFormat("en-PH", { style: "currency", currency: "PHP" });
console.log(peso.format(15234.5)); // ₱15,234.50</code></pre>
<h2>Mga natutunan</h2>
<ul><li>Ihiwalay ang pagkalkula sa UI para madaling i-test.</li><li>Ipakita ang buong breakdown sa payslip, hindi lang ang huling halaga.</li><li>Pang-aral lamang ang mga rate sa itaas. Para sa totoong payroll, sundin ang pinakabagong table ng SSS, PhilHealth, Pag-IBIG at BIR.</li></ul>
""")

# ---------------- WINDOWS ----------------
add("pabilisin-ang-mabagal-na-windows", "windows",
"10 paraan para pabilisin ang mabagal na Windows 10 at 11",
"Mga simpleng hakbang para bumilis ang mabagal na laptop o desktop na may Windows, nang walang binabayarang software.",
"""
<p>Bago bumili ng bagong computer, subukan muna ang mga hakbang na ito. Kadalasan, malaki ang ibibilis nang walang ginagastos.</p>
<h2>1. I-restart nang regular</h2>
<p>Ang "Shut down" sa Windows ay minsan hindi tunay na nagpapatay dahil sa Fast Startup. Ang <strong>Restart</strong> ang talagang naglilinis ng memory.</p>
<h2>2. Bawasan ang startup apps</h2>
<p>Pindutin ang <strong>Ctrl + Shift + Esc</strong> para buksan ang Task Manager, pumunta sa <strong>Startup apps</strong>, at i-disable ang mga hindi kailangang tumakbo pagbukas ng computer.</p>
<h2>3. Tingnan kung ano ang kumakain ng resources</h2>
<p>Sa tab na <strong>Processes</strong> ng Task Manager, i-click ang CPU, Memory o Disk para makita ang pinakamabigat na programa.</p>
<h2>4. Linisin ang storage</h2>
<p>Pumunta sa <strong>Settings &rarr; System &rarr; Storage</strong> at gamitin ang <strong>Cleanup recommendations</strong> o i-on ang <strong>Storage Sense</strong>. Mag-iwan ng hindi bababa sa 15 hanggang 20% na libreng espasyo sa C: drive.</p>
<h2>5. I-uninstall ang hindi ginagamit</h2>
<p><strong>Settings &rarr; Apps &rarr; Installed apps</strong>. Tanggalin ang mga trial software at app na hindi mo na ginagamit.</p>
<h2>6. I-update ang Windows at drivers</h2>
<p>Sa <strong>Settings &rarr; Windows Update</strong>, i-install ang mga update, kasama ang optional driver updates.</p>
<h2>7. Mag-scan ng malware</h2>
<p>Gamitin ang libreng <strong>Windows Security</strong> at magpatakbo ng <strong>Full scan</strong>. Iwasan ang pag-install ng maraming antivirus nang sabay dahil nagpapabagal ito.</p>
<h2>8. Ayusin ang power mode</h2>
<p>Sa <strong>Settings &rarr; System &rarr; Power</strong>, piliin ang <strong>Best performance</strong> kapag naka-charge ang laptop.</p>
<h2>9. Bawasan ang animation</h2>
<p>I-type ang "Adjust the appearance and performance of Windows" sa search, at piliin ang <strong>Adjust for best performance</strong>. Makakatulong ito sa mahinang computer.</p>
<h2>10. Isaalang-alang ang upgrade</h2>
<p>Kung HDD pa ang gamit mo, ang paglipat sa <strong>SSD</strong> ang pinakamalaking pagbabago sa bilis, kadalasang ilang beses na mas mabilis mag-boot at magbukas ng app. Ang pagdagdag ng RAM (hal. 8 GB papuntang 16 GB) ay nakakatulong din kung madalas mapuno ang memory.</p>
""")

add("bootable-usb-windows-11", "windows",
"Paano gumawa ng bootable USB para sa Windows 11",
"Gabay sa paggawa ng installation USB ng Windows 11 gamit ang opisyal na Media Creation Tool ng Microsoft.",
"""
<p>Kapag kailangan mong mag-reformat o mag-install ng Windows sa bagong computer, kakailanganin mo ng <strong>bootable USB</strong>. Ang pinakaligtas na paraan ay gamit ang opisyal na tool ng Microsoft.</p>
<h2>Mga kailangan</h2>
<ul><li>USB flash drive na <strong>hindi bababa sa 8 GB</strong>. Mabubura ang lahat ng laman nito, kaya i-backup muna.</li><li>Computer na may internet</li><li>Mga 30 minuto hanggang isang oras, depende sa bilis ng internet</li></ul>
<h2>Hakbang 1: I-download ang Media Creation Tool</h2>
<p>Pumunta sa opisyal na page ng Microsoft na "Download Windows 11" sa <strong>microsoft.com</strong>. Sa seksyong <strong>Create Windows 11 Installation Media</strong>, pindutin ang <strong>Download Now</strong>. Huwag mag-download ng Windows mula sa ibang site, dahil pwedeng may kasamang malware.</p>
<h2>Hakbang 2: Patakbuhin ang tool</h2>
<ol><li>Buksan ang na-download na file at tanggapin ang license terms.</li><li>Piliin ang wika at edition (karaniwang tama na ang default).</li><li>Piliin ang <strong>USB flash drive</strong>.</li><li>Piliin ang USB mo sa listahan at pindutin ang Next.</li><li>Hintaying matapos ang pag-download at paggawa.</li></ol>
<h2>Hakbang 3: Mag-boot mula sa USB</h2>
<ol><li>Isaksak ang USB sa computer na iinstallan.</li><li>I-restart at pindutin agad ang <strong>boot menu key</strong>. Karaniwan itong F12, F11, F9, F8 o Esc, depende sa brand (hal. madalas F12 sa Dell at Lenovo, F9 sa HP, F8 sa ASUS desktop).</li><li>Piliin ang USB drive at sundin ang Windows Setup.</li></ol>
<h2>Mga paalala</h2>
<ul><li><strong>I-backup ang mga file</strong> bago mag-reformat. Basahin ang <a href="libreng-backup-ng-files.html">paano mag-backup nang libre</a>.</li><li>Kailangan ng Windows 11 ang <strong>TPM 2.0</strong> at <strong>Secure Boot</strong>. Kung lumang computer, gamitin ang <strong>PC Health Check</strong> app para makita kung pasado.</li><li>Kung may lisensya na ang computer dati, karaniwang awtomatikong mag-a-activate ulit ang Windows pagkakonekta sa internet.</li></ul>
""")

add("windows-keyboard-shortcuts", "windows",
"25 Windows keyboard shortcuts na magpapabilis sa trabaho mo",
"Listahan ng pinaka-kapaki-pakinabang na keyboard shortcut sa Windows 10 at 11 para sa mas mabilis na paggamit ng computer.",
"""
<p>Ang paggamit ng keyboard shortcut ay nakakatipid ng ilang segundo bawat gamit, na nagiging ilang oras sa isang buwan. Ito ang mga pinaka-kapaki-pakinabang.</p>
<h2>Pang-araw-araw</h2>
<ul>
<li><strong>Ctrl + C / Ctrl + V / Ctrl + X</strong>: copy, paste, cut</li>
<li><strong>Ctrl + Z / Ctrl + Y</strong>: undo, redo</li>
<li><strong>Ctrl + A</strong>: piliin lahat</li>
<li><strong>Ctrl + F</strong>: maghanap sa page o dokumento</li>
<li><strong>Ctrl + S</strong>: i-save</li>
<li><strong>Windows + V</strong>: clipboard history (i-on muna sa unang gamit)</li>
</ul>
<h2>Windows at mga app</h2>
<ul>
<li><strong>Alt + Tab</strong>: lumipat sa ibang bukas na app</li>
<li><strong>Windows + D</strong>: ipakita ang desktop</li>
<li><strong>Windows + E</strong>: buksan ang File Explorer</li>
<li><strong>Windows + L</strong>: i-lock ang computer (gawin ito tuwing aalis ka sa harap nito)</li>
<li><strong>Windows + I</strong>: buksan ang Settings</li>
<li><strong>Windows + Arrow keys</strong>: idikit ang window sa kaliwa, kanan, o i-maximize</li>
<li><strong>Windows + Z</strong>: Snap layouts sa Windows 11</li>
<li><strong>Ctrl + Shift + Esc</strong>: buksan agad ang Task Manager</li>
</ul>
<h2>Screenshot at screen</h2>
<ul>
<li><strong>Windows + Shift + S</strong>: mag-screenshot ng piniling bahagi</li>
<li><strong>PrtScn</strong>: screenshot ng buong screen</li>
<li><strong>Windows + G</strong>: Game Bar, para mag-record ng screen</li>
<li><strong>Windows + . (tuldok)</strong>: emoji panel</li>
</ul>
<h2>Sa browser</h2>
<ul>
<li><strong>Ctrl + T</strong>: bagong tab</li>
<li><strong>Ctrl + W</strong>: isara ang tab</li>
<li><strong>Ctrl + Shift + T</strong>: ibalik ang huling isinarang tab</li>
<li><strong>Ctrl + L</strong>: pumunta sa address bar</li>
<li><strong>Ctrl + Shift + N</strong>: incognito window sa Chrome</li>
<li><strong>Ctrl + + / Ctrl + -</strong>: palakihin o paliitin ang page</li>
</ul>
<h2>Paano kabisaduhin</h2>
<p>Huwag sabay-sabayin. Pumili ng tatlong shortcut ngayong linggo at gamitin sila nang sadya. Sa susunod na linggo, magdagdag ng tatlo pa.</p>
""")

add("libreng-backup-ng-files", "windows",
"Paano i-backup ang mga file mo nang libre (3-2-1 rule)",
"Mga libreng paraan para hindi mawala ang mahahalagang file: external drive, cloud storage at ang 3-2-1 backup rule.",
"""
<p>Nasisira ang hard drive, nananakaw ang laptop, at may ransomware. Ang tanging proteksyon ay ang <strong>backup</strong>. Ang tanong ay hindi <em>kung</em> mawawalan ka ng data, kundi <em>kailan</em>.</p>
<h2>Ang 3-2-1 rule</h2>
<ul><li><strong>3</strong> na kopya ng mahalagang data (ang orihinal at dalawang backup)</li><li><strong>2</strong> na magkaibang uri ng storage (hal. external drive at cloud)</li><li><strong>1</strong> na kopya sa ibang lugar (cloud o ibang bahay)</li></ul>
<h2>Paraan 1: External drive gamit ang File History</h2>
<ol><li>Isaksak ang external hard drive o malaking USB.</li><li>Buksan ang <strong>Control Panel &rarr; File History</strong>.</li><li>Piliin ang drive at pindutin ang <strong>Turn on</strong>.</li></ol>
<p>Awtomatikong ibina-backup nito ang Documents, Pictures, Desktop at iba pa, at nag-iimbak ng mga lumang bersyon ng file.</p>
<h2>Paraan 2: Libreng cloud storage</h2>
<ul><li><strong>Google Drive:</strong> 15 GB na libre, kahati ng Gmail at Google Photos</li><li><strong>OneDrive:</strong> 5 GB na libre, nakabuilt-in na sa Windows</li><li>Gumamit ng desktop app nila para awtomatikong mag-sync ang isang folder</li></ul>
<p>Paalala: ang <strong>sync</strong> ay hindi purong backup. Kapag nabura mo ang file sa computer, mabubura rin ito sa cloud. Mabuti na lang at may <strong>Recycle bin</strong> o <strong>Trash</strong> ang mga cloud service na pwedeng pagkunan sa loob ng ilang araw.</p>
<h2>Paraan 3: Mga larawan sa cellphone</h2>
<p>I-on ang backup sa <strong>Google Photos</strong> (Android) o <strong>iCloud Photos</strong> (iPhone). Paminsan-minsan, i-download din ang mga larawan sa computer o external drive.</p>
<h2>Ano ang dapat i-backup</h2>
<ul><li>Mga dokumento sa trabaho at eskwela</li><li>Mga larawan at video ng pamilya</li><li>Mga project at source code (gamitin ang <a href="../tutorials/git-at-github-para-sa-baguhan.html">Git at GitHub</a>)</li><li>Listahan ng mga password, nasa password manager (basahin ang <a href="malakas-na-password-at-password-manager.html">gabay sa password</a>)</li></ul>
<h2>Subukan ang backup</h2>
<p>Ang backup na hindi pa nasusubukang i-restore ay hindi mo pa sigurado. Minsan isang buwan, subukang buksan ang ilang file mula sa backup mo.</p>
""")

# ---------------- SEGURIDAD ----------------
add("malakas-na-password-at-password-manager", "seguridad",
"Paano gumawa ng malakas na password at gumamit ng password manager",
"Alamin kung ano ang malakas na password, bakit delikado ang paulit-ulit na password, at paano gumamit ng password manager.",
"""
<p>Ang pinakamadalas na dahilan ng na-hack na account ay ang <strong>mahina o paulit-ulit na password</strong>. Kapag na-leak ang password mo sa isang site, susubukan ito ng mga hacker sa Gmail, Facebook at GCash mo.</p>
<h2>Ano ang malakas na password</h2>
<ul><li><strong>Mahaba:</strong> hindi bababa sa 12 hanggang 16 na character. Mas mahalaga ang haba kaysa sa kakaibang simbolo.</li><li><strong>Hindi nahuhulaan:</strong> walang pangalan, birthday, o salitang tulad ng "password123"</li><li><strong>Kakaiba sa bawat account:</strong> ito ang pinakamahalaga</li></ul>
<h2>Ang passphrase technique</h2>
<p>Pagsamahin ang apat o higit pang random na salita: <code>kalabaw-Bintana-ulan-Pito-sapatos</code>. Mahaba, madaling tandaan, at mahirap hulaan ng computer.</p>
<h2>Bakit kailangan ng password manager</h2>
<p>Imposibleng tandaan ang 30 magkakaibang malakas na password. Ang <strong>password manager</strong> ang nag-iimbak at gumagawa ng mga ito para sa iyo. Isang master password lang ang kailangan mong tandaan.</p>
<p>Mga libreng opsyon:</p>
<ul><li><strong>Google Password Manager:</strong> built-in sa Chrome at Android</li><li><strong>Bitwarden:</strong> libre, open source, at gumagana sa lahat ng device</li><li><strong>Apple Passwords / iCloud Keychain:</strong> para sa iPhone at Mac</li></ul>
<h2>Paano magsimula</h2>
<ol><li>Pumili ng password manager at gumawa ng malakas na master password (passphrase).</li><li>Unahin ang pinakamahalagang account: <strong>email</strong>, bangko at e-wallet, at social media.</li><li>Palitan ang password ng bawat isa gamit ang generator ng password manager.</li><li>I-on ang two-factor authentication. Basahin ang <a href="two-step-verification.html">gabay sa 2-Step Verification</a>.</li></ol>
<h2>Na-leak na ba ang password mo?</h2>
<p>Pumunta sa <strong>haveibeenpwned.com</strong> at ilagay ang email mo para makita kung kasama ito sa mga kilalang data breach. May ganitong check din ang Google Password Manager (Password Checkup).</p>
""")

add("two-step-verification", "seguridad",
"Paano i-on ang 2-Step Verification sa Google at Facebook",
"Step-by-step na gabay sa pag-on ng two-factor authentication sa Google account at Facebook para hindi ma-hack.",
"""
<p>Ang <strong>2-Step Verification</strong> (tinatawag ding two-factor authentication o 2FA) ay dagdag na lock sa account mo. Kahit makuha ng hacker ang password mo, hindi pa rin siya makakapasok nang walang ikalawang hakbang, tulad ng code sa cellphone mo.</p>
<h2>Mga uri ng ikalawang hakbang (mula pinakaligtas)</h2>
<ol><li><strong>Passkey o security key:</strong> pinakaligtas at hindi mapi-phish</li><li><strong>Authenticator app</strong> (Google Authenticator, Microsoft Authenticator): code na nagbabago kada 30 segundo</li><li><strong>Prompt sa phone:</strong> "Ikaw ba ito?" na pipindutin mo</li><li><strong>SMS code:</strong> mas mabuti kaysa wala, pero pinakamahina dahil sa SIM swap at phishing</li></ol>
<h2>Sa Google account (Gmail, YouTube, Drive)</h2>
<ol><li>Pumunta sa <strong>myaccount.google.com</strong>.</li><li>Piliin ang <strong>Security</strong>.</li><li>Sa "How you sign in to Google", piliin ang <strong>2-Step Verification</strong> at sundin ang mga hakbang.</li><li>Magdagdag ng authenticator app o passkey bilang paraan.</li><li>I-save ang <strong>backup codes</strong> sa ligtas na lugar, para may magamit kung mawala ang phone mo.</li></ol>
<h2>Sa Facebook</h2>
<ol><li>Buksan ang <strong>Settings &amp; privacy &rarr; Settings</strong>.</li><li>Pumunta sa <strong>Accounts Center &rarr; Password and security</strong>.</li><li>Piliin ang <strong>Two-factor authentication</strong> at ang account mo.</li><li>Piliin ang <strong>Authentication app</strong> (inirerekomenda) o SMS.</li></ol>
<p>Maaaring bahagyang iba ang pagkakasulat ng menu depende sa bersyon ng app, pero nasa "Password and security" ito palagi.</p>
<h2>Ang pinakamahalagang paalala</h2>
<p><strong>Huwag ibigay kahit kanino ang verification code o OTP.</strong> Walang lehitimong empleyado ng bangko, GCash, Facebook o Google ang hihingi nito. Kapag may humingi, scam iyon. Basahin ang <a href="phishing-at-scam.html">paano makilala ang phishing at scam</a>.</p>
""")

add("phishing-at-scam", "seguridad",
"Paano makilala ang phishing at scam na text, email at link",
"Mga palatandaan ng phishing at online scam na karaniwan sa Pilipinas, at ano ang gagawin kapag naloko.",
"""
<p>Ang <strong>phishing</strong> ay panloloko kung saan nagpapanggap ang scammer bilang bangko, e-wallet, courier o kakilala para makuha ang password, OTP o pera mo.</p>
<h2>Mga karaniwang anyo</h2>
<ul><li><strong>"Na-lock ang account mo, i-verify dito"</strong> na may link</li><li><strong>"May padala ka pero kulang ang shipping fee"</strong></li><li><strong>"Nanalo ka sa raffle"</strong> na hindi mo sinalihan</li><li><strong>Job offer</strong> na malaki ang bayad sa simpleng trabaho tulad ng pag-like ng video</li><li><strong>Kakilalang na-hack</strong> ang account na biglang nanghihiram ng pera</li></ul>
<h2>Mga palatandaan ng scam</h2>
<ol><li><strong>Minamadali ka:</strong> "Sa loob ng 24 oras lang", "Huling abiso"</li><li><strong>Kakaibang link:</strong> tingnan ang domain. Ang <code>gcash-verify-account.com</code> o <code>bdo.secure-login.xyz</code> ay hindi opisyal.</li><li><strong>Humihingi ng OTP, PIN o password:</strong> walang lehitimong kumpanya ang gumagawa nito</li><li><strong>Maling grammar o kakaibang sender</strong></li><li><strong>Masyadong maganda para maging totoo</strong></li></ol>
<h2>Paano mag-check ng link nang ligtas</h2>
<ul><li>Huwag i-click ang link sa text o email. Buksan mo mismo ang opisyal na app o i-type ang opisyal na website.</li><li>Sa computer, itapat ang mouse sa link (huwag i-click) para makita ang totoong address.</li><li>Kapag may duda, tumawag sa opisyal na hotline na nakalagay sa likod ng card o sa opisyal na website.</li></ul>
<h2>Kapag naloko ka</h2>
<ol><li><strong>Palitan agad ang password</strong> ng apektadong account, at ng iba pang account na may parehong password.</li><li><strong>Tawagan ang bangko o e-wallet</strong> sa opisyal na hotline para ma-block ang account o transaksyon.</li><li><strong>Mag-report:</strong> sa Pilipinas, pwedeng lumapit sa <strong>PNP Anti-Cybercrime Group</strong>, <strong>NBI Cybercrime Division</strong>, o sa <strong>CICC</strong> sa hotline na 1326.</li><li><strong>Babalaan ang pamilya at kaibigan</strong> kung na-hack ang social media account mo.</li></ol>
<h2>Pinakamabisang depensa</h2>
<p>I-on ang <a href="two-step-verification.html">2-Step Verification</a>, gumamit ng <a href="malakas-na-password-at-password-manager.html">password manager</a>, at tandaan: <strong>ang OTP ay para sa iyo lang.</strong></p>
""")

add("pabilisin-ang-wifi-sa-bahay", "seguridad",
"Paano pabilisin at i-secure ang Wi-Fi sa bahay",
"Mga praktikal na tip para bumilis ang Wi-Fi at maprotektahan ito laban sa mga nakikigamit nang walang paalam.",
"""
<p>Mabagal ba ang Wi-Fi kahit malaki ang binabayaran mong plan? Kadalasan, hindi ang internet provider ang problema kundi ang setup sa loob ng bahay.</p>
<h2>Bahagi 1: Pabilisin</h2>
<h3>1. Ilagay ang router sa tamang lugar</h3>
<p>Ilagay ito sa <strong>gitna ng bahay</strong>, <strong>nakaangat</strong> (hal. sa ibabaw ng cabinet), at <strong>malayo sa makapal na pader, salamin, aquarium at microwave</strong>. Huwag itago sa loob ng cabinet o sa sulok.</p>
<h3>2. Gamitin ang 5 GHz kapag malapit</h3>
<p>Karamihan ng modernong router ay may dalawang network: <strong>2.4 GHz</strong> (mas malayo ang abot pero mas mabagal at siksikan) at <strong>5 GHz</strong> (mas mabilis pero mas maikli ang abot). Kumonekta sa 5 GHz kapag nasa parehong kwarto o malapit sa router.</p>
<h3>3. I-restart ang router</h3>
<p>Patayin nang mga 30 segundo, saka buksan ulit. Nakakatulong ito kapag bumagal o nag-hang ang router.</p>
<h3>4. Palitan ang Wi-Fi channel</h3>
<p>Kung maraming kapitbahay na may Wi-Fi, baka siksikan ang channel. Sa admin page ng router, subukang gawing <strong>Auto</strong> o lumipat sa ibang channel (sa 2.4 GHz, karaniwang 1, 6 o 11).</p>
<h3>5. I-check kung ilan ang nakakonekta</h3>
<p>Sa admin page ng router, tingnan ang listahan ng mga device. Kung marami ang hindi mo kilala, may nakikigamit.</p>
<h3>6. Gumamit ng LAN cable para sa mahalagang device</h3>
<p>Para sa desktop, smart TV o gaming console na malapit sa router, mas mabilis at mas stable ang <strong>Ethernet cable</strong> kaysa Wi-Fi.</p>
<h3>7. Mesh o extender para sa malaking bahay</h3>
<p>Kung may "dead spot" sa malayong kwarto o sa itaas na palapag, isaalang-alang ang <strong>mesh Wi-Fi system</strong> o Wi-Fi extender.</p>
<h2>Bahagi 2: I-secure</h2>
<ol><li><strong>Palitan ang admin password ng router.</strong> Karamihan ay may default tulad ng "admin" na alam ng lahat. Nakalagay sa sticker sa ilalim ng router kung paano pumasok sa admin page.</li><li><strong>Gumamit ng WPA2 o WPA3</strong> sa Wi-Fi security settings. Iwasan ang WEP o "Open".</li><li><strong>Gumawa ng mahabang Wi-Fi password</strong>, hindi bababa sa 12 character.</li><li><strong>I-off ang WPS</strong> kung hindi ginagamit, dahil madaling i-hack ang feature na ito.</li><li><strong>Gumawa ng Guest network</strong> para sa bisita, para hiwalay sila sa mga device mo.</li><li><strong>I-update ang firmware</strong> ng router kapag may available na update.</li></ol>
<h2>Subukan ang bilis</h2>
<p>Gumamit ng speed test site, halimbawa <strong>fast.com</strong> o <strong>speedtest.net</strong>. Subukan nang malapit sa router gamit ang cable, tapos sa Wi-Fi, para malaman kung ang Wi-Fi setup o ang internet plan mismo ang problema.</p>
""")
