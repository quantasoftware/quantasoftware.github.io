"""Make pages/bn/index.html from pages/index.html.

Run after changing the English home page:  python3 _build/translate_home_bn.py
Each pair is (English fragment, Bangla fragment). The script stops if an English
fragment is no longer found, so a changed sentence can't silently stay English.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
EN = ' <span class="sr-only">(ইংরেজিতে)</span>'   # marks links that lead to an English page

T = [
    # hero
    ('<p class="eyebrow">The independent browser</p>', '<p class="eyebrow">স্বাধীন ব্রাউজার</p>'),
    ('Browse freely. Keep what&rsquo;s yours.', 'মুক্তভাবে ব্রাউজ করুন। যা আপনার, তা আপনারই থাকুক।'),
    ('Quanta is a free browser for Linux, with Android coming soon. Nothing about you leaves your device, and the tools you reach for every day, from PDFs to scanning to an assistant, are being built right in.',
     'Quanta হলো Linux-এর জন্য একটি ফ্রি ব্রাউজার, শিগগিরই আসছে Android-এ। আপনার সম্পর্কে কোনো তথ্য আপনার ডিভাইসের বাইরে যায় না, আর প্রতিদিনের কাজের টুলগুলো — PDF, স্ক্যান আর একজন সহকারী — তৈরি হচ্ছে Quanta-র ভেতরেই।'),
    ('Quanta for Android is coming soon. Until then, you can get Quanta on a Linux computer.', 'Quanta for Android শিগগিরই আসছে। ততদিন Linux কম্পিউটারে Quanta ব্যবহার করতে পারেন।'),
    ('There is no iPhone or iPad version. Quanta is coming to Android, and runs on Linux today.', 'iPhone বা iPad-এর কোনো সংস্করণ নেই। Quanta আসছে Android-এ, আর আজই চলে Linux-এ।'),
    ('Quanta runs on Linux today, with Android coming soon. There is no Windows or macOS version yet.', 'Quanta আজ চলে Linux-এ, শিগগিরই আসছে Android-এ। Windows বা macOS সংস্করণ এখনও নেই।'),
    ('{{DL}} Download for Linux', '{{DL}} Linux-এর জন্য ডাউনলোড করুন'),
    ('{{I_phone}} Android: coming soon', '{{I_phone}} Android: শিগগিরই আসছে'),
    ('Free and open source &middot; <a href="{{L_privacy}}">Privacy notice</a>', 'ফ্রি ও ওপেন সোর্স &middot; <a href="{{L_privacy}}">গোপনীয়তা নোটিশ' + EN + '</a>'),
    # hero illustration
    ('<span class="mw-group">Work</span>', '<span class="mw-group">কাজ</span>'),
    ('></span>New tab</span>', '></span>নতুন ট্যাব</span>'),
    ('></span>Docs</span>', '></span>ডকস</span>'),
    ('<span class="mw-group g2">Reading</span>', '<span class="mw-group g2">পড়া</span>'),
    ('></span>Resting tab</span>', '></span>বিশ্রামে থাকা ট্যাব</span>'),
    ('{{I_find}} Search or type an address', '{{I_find}} খুঁজুন বা ঠিকানা লিখুন'),
    ('<span>Camera</span><i class="sw">', '<span>ক্যামেরা</span><i class="sw">'),
    ('<span>Microphone</span><i class="sw on">', '<span>মাইক্রোফোন</span><i class="sw on">'),
    ('<span>Location</span><i class="sw">', '<span>লোকেশন</span><i class="sw">'),
    ('<span>Pop-ups</span><span>Blocked</span>', '<span>পপ-আপ</span><span>বন্ধ</span>'),
    ('Location turned off for example.com <b>Undo</b>', 'example.com-এর লোকেশন বন্ধ করা হলো <b>Undo</b>'),
    ('<i></i>1,240 blocked this week</div>', '<i></i>এ সপ্তাহে ১,২৪০টি আটকানো হয়েছে</div>'),
    # values
    ('<h2 id="values-title" class="sr-only">Why Quanta</h2>', '<h2 id="values-title" class="sr-only">কেন Quanta</h2>'),
    ('<p class="eyebrow">Privacy</p>\n            <h3>Nothing about you leaves</h3>\n            <p>No telemetry, no crash reports, no account. History, bookmarks and settings stay on your device.</p>',
     '<p class="eyebrow">গোপনীয়তা</p>\n            <h3>আপনার কোনো তথ্য বাইরে যায় না</h3>\n            <p>কোনো টেলিমেট্রি নেই, ক্র্যাশ রিপোর্ট নেই, অ্যাকাউন্ট লাগে না। ইতিহাস, বুকমার্ক আর সেটিংস থাকে আপনার ডিভাইসেই।</p>'),
    ('<p class="eyebrow">Protection</p>\n            <h3>Trackers stopped for you</h3>\n            <p>Quanta Shield blocks ads and trackers on Android, with no setup. The same Shield is coming to the desktop.</p>',
     '<p class="eyebrow">সুরক্ষা</p>\n            <h3>ট্র্যাকার আটকানো হয় আপনার হয়ে</h3>\n            <p>Android-এ Quanta Shield বিজ্ঞাপন আর ট্র্যাকার আটকায়, কিছু সেট আপ করতে হয় না। একই Shield ডেস্কটপেও আসছে।</p>'),
    ('<p class="eyebrow">Built in</p>\n            <h3>Fewer apps to install</h3>\n            <p>PDF tools, a document scanner and an assistant live inside Quanta, sharing one design and one set of settings.</p>',
     '<p class="eyebrow">ভেতরেই সব</p>\n            <h3>কম অ্যাপ ইনস্টল করতে হয়</h3>\n            <p>PDF টুল, ডকুমেন্ট স্ক্যানার আর একজন সহকারী থাকে Quanta-র ভেতরেই — একই নকশা, একই সেটিংস।</p>'),
    ('<p class="eyebrow">AI</p>\n            <h3>Only when you ask</h3>\n            <p>Exciton reads a page only when you ask it to, can answer on your own computer, and never acts by itself.</p>',
     '<p class="eyebrow">AI</p>\n            <h3>শুধু আপনি চাইলে</h3>\n            <p>Exciton কোনো পেজ পড়ে কেবল আপনি বললে, উত্তর দিতে পারে আপনার নিজের কম্পিউটার থেকেই, আর নিজে থেকে কখনো কিছু করে না।</p>'),
    # step demo
    ('<p class="eyebrow">Get started</p>\n          <h2 id="demo-title">Up and running in a minute.</h2>', '<p class="eyebrow">শুরু করুন</p>\n          <h2 id="demo-title">এক মিনিটেই চালু।</h2>'),
    ('aria-label="Install steps"', 'aria-label="ইনস্টলের ধাপ"'),
    ('<b>Download Quanta</b><span class="d">Take the .deb from the latest release.</span>', '<b>Quanta ডাউনলোড করুন</b><span class="d">সর্বশেষ রিলিজ থেকে .deb ফাইলটি নিন।</span>'),
    ('<b>Install it</b><span class="d">One apt command brings in everything it needs.</span>', '<b>ইনস্টল করুন</b><span class="d">একটি apt কমান্ডেই যা যা লাগে সব চলে আসে।</span>'),
    ("<b>Open Quanta</b><span class=\"d\">It's in your applications, ready to browse.</span>", '<b>Quanta খুলুন</b><span class="d">অ্যাপের তালিকায় পাবেন, ব্রাউজ করার জন্য তৈরি।</span>'),
    ('Full instructions {{ARROW}}', 'পুরো নির্দেশনা {{ARROW}}'),
    ('<span>{{VERSION}} &middot; .deb package</span>', '<span>{{VERSION_BN}} &middot; .deb প্যাকেজ</span>'),
    ('<span>Saved to Downloads</span><b>Done</b>', '<span>Downloads ফোল্ডারে রাখা হয়েছে</span><b>সম্পন্ন</b>'),
    ('data-copied="Copied" data-copy="cd ~/Downloads && sudo apt install ./quanta*.deb">Copy</button>', 'data-copied="কপি হয়েছে" data-copy="cd ~/Downloads && sudo apt install ./quanta*.deb">কপি</button>'),
    ('{{Y}} Everything Quanta needs comes with it', '{{Y}} Quanta-র যা লাগে, সব সঙ্গেই আসে'),
    ('<div><i></i>Files</div><div><i></i>Terminal</div>', '<div><i></i>ফাইল</div><div><i></i>টার্মিনাল</div>'),
    ('<div><i></i>Settings</div>', '<div><i></i>সেটিংস</div>'),
    ('<div><i></i>Text</div><div><i></i>Photos</div><div><i></i>Music</div><div><i></i>Calendar</div>', '<div><i></i>লেখা</div><div><i></i>ছবি</div><div><i></i>গান</div><div><i></i>ক্যালেন্ডার</div>'),
    # family
    ('<p class="eyebrow">The Quanta family</p>', '<p class="eyebrow">Quanta পরিবার</p>'),
    ('The web, your PDFs and your paper, in one place.', 'ওয়েব, আপনার PDF আর কাগজপত্র — এক জায়গায়।'),
    ('Quanta PDF, Quanta Scan and Exciton come built into Quanta first. Each will also be released as its own app later.', 'Quanta PDF, Quanta Scan আর Exciton প্রথমে আসছে Quanta-র ভেতরেই। পরে প্রতিটি আলাদা অ্যাপ হিসেবেও প্রকাশ পাবে।'),
    ('<h3>Quanta <span>Browser</span></h3>', '<h3>Quanta <span>ব্রাউজার</span></h3>'),
    ('A calm, quick browser that keeps your data on your device.', 'শান্ত, দ্রুত একটি ব্রাউজার, যা আপনার তথ্য রাখে আপনার ডিভাইসেই।'),
    ('Tabs that rest when idle and wake where you left them', 'অলস ট্যাব বিশ্রাম নেয়, ফিরলে জাগে ঠিক যেখানে ছিলেন'),
    ('Your rules for each site, with Undo', 'প্রতিটি সাইটের জন্য আপনার নিজের নিয়ম, Undo সহ'),
    ('A new tab page you arrange yourself', 'নতুন ট্যাবের পেজ, যা আপনি নিজেই সাজান'),
    ('{{Y}}Linux now, Android soon', '{{Y}}এখন Linux-এ, শিগগিরই Android-এ'),
    ('Get Quanta {{ARROW}}', 'Quanta নিন {{ARROW}}'),
    ('Read, mark up and sign PDFs without a second app.', 'PDF পড়ুন, দাগ দিন আর সই করুন — আলাদা অ্যাপ ছাড়াই।'),
    ('Highlight, comment, draw, fill and sign', 'হাইলাইট, মন্তব্য, আঁকা, ফর্ম পূরণ আর সই'),
    ('Organise, combine, split and extract pages', 'পাতা সাজানো, জোড়া লাগানো, ভাগ করা আর আলাদা করা'),
    ('Make files smaller or lock them with a password', 'ফাইল ছোট করা বা পাসওয়ার্ড দিয়ে লক করা'),
    ('{{CLOCK}}Comes with Quanta for Android', '{{CLOCK}}Quanta for Android-এর সঙ্গে আসছে'),
    ('More about Quanta PDF {{ARROW}}', 'Quanta PDF সম্পর্কে আরও {{ARROW}}'),
    ("Turn paper into clean PDFs with your phone's camera.", 'ফোনের ক্যামেরা দিয়ে কাগজকে বানান পরিষ্কার PDF।'),
    ('Finds the page edges and takes the photo for you', 'পাতার কিনারা খুঁজে নিজেই ছবি তোলে'),
    ('Documents, books, whiteboards and ID cards', 'ডকুমেন্ট, বই, হোয়াইটবোর্ড আর আইডি কার্ড'),
    ('Photos stay on the phone, nothing is uploaded', 'ছবি ফোনেই থাকে, কিছুই আপলোড হয় না'),
    ('{{CLOCK}}In development', '{{CLOCK}}তৈরি হচ্ছে'),
    ('More about Quanta Scan {{ARROW}}', 'Quanta Scan সম্পর্কে আরও {{ARROW}}'),
    ('<span class="u">What does this page say about prices?</span><span class="b">Plans start at the free tier, with two paid options.<br><span class="src">Source: this page</span>',
     '<span class="u">এই পেজে দাম নিয়ে কী বলা আছে?</span><span class="b">ফ্রি প্ল্যান দিয়ে শুরু, আর আছে দুটি পেইড প্ল্যান।<br><span class="src">উৎস: এই পেজ</span>'),
    ('<h3>Exciton <span>AI assistant</span></h3>', '<h3>Exciton <span>AI সহকারী</span></h3>'),
    ('Answers questions and explains pages, on your terms.', 'প্রশ্নের উত্তর দেয়, পেজ বুঝিয়ে দেয় — আপনার শর্তে।'),
    ('Private mode answers on your own computer', 'প্রাইভেট মোডে উত্তর আসে আপনার নিজের কম্পিউটার থেকে'),
    ('Reads a page only when you ask it to', 'পেজ পড়ে কেবল আপনি বললে'),
    ('Shows where every answer came from', 'প্রতিটি উত্তরের উৎস দেখায়'),
    ('More about Exciton {{ARROW}}', 'Exciton সম্পর্কে আরও {{ARROW}}'),
    # linux
    ('Feels at home on your desktop.', 'আপনার ডেস্কটপে একদম ঘরের মতো।'),
    ('Built for Ubuntu and GNOME, Quanta picks up your icons, fonts and accent colour, and keeps a busy day of tabs light.', 'Ubuntu আর GNOME-এর জন্য তৈরি — Quanta আপনার আইকন, ফন্ট আর অ্যাকসেন্ট রং মেনে চলে, আর সারাদিনের অনেক ট্যাবও রাখে হালকা।'),
    ('<b>Tabs that rest</b><span>Idle tabs sleep after a time you choose and wake with their scroll position and typed text intact.</span>', '<b>বিশ্রাম নেওয়া ট্যাব</b><span>অলস ট্যাব আপনার বেছে নেওয়া সময় পর ঘুমিয়ে যায়, আর জাগে স্ক্রলের জায়গা ও টাইপ করা লেখা অক্ষত রেখে।</span>'),
    ('<b>Your rules for every site</b><span>The shield button shows what a site can use. Change camera, microphone or location in one tap, and undo it just as fast.</span>', '<b>প্রতিটি সাইটের জন্য আপনার নিয়ম</b><span>শিল্ড বোতাম দেখায় একটি সাইট কী কী ব্যবহার করতে পারে। ক্যামেরা, মাইক্রোফোন বা লোকেশন এক ট্যাপে বদলান, আর ততটাই দ্রুত Undo করুন।</span>'),
    ('<b>Pop-ups only when you click</b><span>Windows a page opens by itself are held back, so only the ones you asked for appear.</span>', '<b>পপ-আপ শুধু আপনি ক্লিক করলে</b><span>কোনো পেজ নিজে থেকে যে উইন্ডো খোলে, তা আটকে রাখা হয় — খোলে শুধু আপনার চাওয়াগুলো।</span>'),
    ("<b>Matches your system</b><span>Your icon theme, fonts, text size and accent colour follow GNOME's settings as you change them.</span>", '<b>আপনার সিস্টেমের সঙ্গে মিল</b><span>GNOME-এর সেটিংস বদলালে আপনার আইকন থিম, ফন্ট, লেখার আকার আর অ্যাকসেন্ট রংও সঙ্গে সঙ্গে বদলায়।</span>'),
    ('More about Quanta for Linux {{ARROW}}', 'Quanta for Linux সম্পর্কে আরও {{ARROW}}'),
    ('></span>Resting</span>', '></span>বিশ্রামে</span>'),
    ('<h5>Site settings</h5>', '<h5>সাইট সেটিংস</h5>'),
    ('<span>Camera</span><span>Ask</span>', '<span>ক্যামেরা</span><span>জিজ্ঞেস করবে</span>'),
    ('<span>Microphone</span><span>Allowed</span>', '<span>মাইক্রোফোন</span><span>চালু</span>'),
    ('<span>Location</span><span>Blocked</span>', '<span>লোকেশন</span><span>বন্ধ</span>'),
    # android
    ('Private by default, made for one hand.', 'শুরু থেকেই প্রাইভেট, এক হাতে চালানোর মতো।'),
    ('The same Quanta on your phone, with Shield blocking ads and trackers from the first page you open.', 'আপনার ফোনেও সেই একই Quanta — প্রথম পেজ থেকেই Shield আটকায় বিজ্ঞাপন আর ট্র্যাকার।'),
    ('<b>Quanta Shield</b><span>Built on uBlock Origin. See what was blocked and switch it off for one site when you need to.</span>', '<b>Quanta Shield</b><span>uBlock Origin-এর ওপর তৈরি। কী আটকানো হলো দেখুন, আর দরকার হলে একটি সাইটের জন্য বন্ধ রাখুন।</span>'),
    ('<b>Private tabs that leave nothing</b><span>Their own look so you always know, and gone once the last one closes.</span>', '<b>কোনো চিহ্ন না রাখা প্রাইভেট ট্যাব</b><span>আলাদা রং, তাই সবসময় বুঝবেন — আর শেষটি বন্ধ হলেই সব মুছে যায়।</span>'),
    ('<b>Bars that get out of the way</b><span>Put the address bar at the top or the bottom. Both bars slide away while you read.</span>', '<b>পথ ছেড়ে দেওয়া বার</b><span>অ্যাড্রেস বার রাখুন ওপরে বা নিচে। পড়ার সময় দুটো বারই সরে যায়।</span>'),
    ('<b>Quanta PDF built in</b><span>Open, mark up, sign and organise PDFs right in the browser.</span>', '<b>ভেতরেই Quanta PDF</b><span>ব্রাউজারেই PDF খুলুন, দাগ দিন, সই করুন, পাতা সাজান।</span>'),
    ('More about Quanta for Android {{ARROW}}', 'Quanta for Android সম্পর্কে আরও {{ARROW}}'),
    ('{{CLOCK}}Coming soon</span> Not in any app store yet. It is in testing now.', '{{CLOCK}}শিগগিরই আসছে</span> এখনও কোনো অ্যাপ স্টোরে নেই। এখন পরীক্ষা চলছে।'),
    # compare
    ('<p class="eyebrow">Compare</p>', '<p class="eyebrow">তুলনা</p>'),
    ('How Quanta differs from the big browsers.', 'বড় ব্রাউজারগুলোর সঙ্গে Quanta-র পার্থক্য।'),
    ("Quanta wins on what it doesn't collect and on what's built in. It trails on platforms, and the table says so.", 'যা সংগ্রহ করে না আর যা ভেতরেই আছে — এখানে Quanta এগিয়ে। প্ল্যাটফর্মে পিছিয়ে, আর টেবিলেও সেটাই লেখা আছে।'),
    ('<span class="sr-only">Feature</span>', '<span class="sr-only">বৈশিষ্ট্য</span>'),
    ('Usage data sent by default</th><td class="own"><span class="yes">{{Y}}None</span></td><td>Yes, can be turned off</td><td>Optional usage statistics</td><td>Private analytics, can be turned off</td>',
     'ডিফল্টভাবে ব্যবহারের তথ্য পাঠায়</th><td class="own"><span class="yes">{{Y}}কিছুই না</span></td><td>হ্যাঁ, বন্ধ করা যায়</td><td>ঐচ্ছিক ব্যবহার পরিসংখ্যান</td><td>প্রাইভেট অ্যানালিটিক্স, বন্ধ করা যায়</td>'),
    ('Account needed</th><td class="own"><span class="yes">{{Y}}Never</span></td><td>For sync</td><td>For sync</td><td>No, sync by code</td>',
     'অ্যাকাউন্ট লাগে</th><td class="own"><span class="yes">{{Y}}কখনো না</span></td><td>সিঙ্কের জন্য</td><td>সিঙ্কের জন্য</td><td>না, কোড দিয়ে সিঙ্ক</td>'),
    ('PDF tools beyond viewing</th><td class="own"><span class="yes">{{Y}}Mark up, sign, organise, compress (Android)</span></td><td><span class="yes">{{Y}}Edit and sign</span></td><td>View, fill and draw</td><td>View, fill and draw</td>',
     'শুধু দেখার বাইরে PDF টুল</th><td class="own"><span class="yes">{{Y}}দাগ, সই, পাতা সাজানো, ছোট করা (Android)</span></td><td><span class="yes">{{Y}}সম্পাদনা ও সই</span></td><td>দেখা, ফর্ম পূরণ ও আঁকা</td><td>দেখা, ফর্ম পূরণ ও আঁকা</td>'),
    ('Document scanner</th><td class="own">In development</td><td><span class="no">{{N}}No</span></td><td><span class="no">{{N}}No</span></td><td><span class="no">{{N}}No</span></td>',
     'ডকুমেন্ট স্ক্যানার</th><td class="own">তৈরি হচ্ছে</td><td><span class="no">{{N}}না</span></td><td><span class="no">{{N}}না</span></td><td><span class="no">{{N}}না</span></td>'),
    ('Ad and tracker blocking</th><td class="own"><span class="yes">{{Y}}Android now, desktop next</span></td><td><span class="yes">{{Y}}Tracking protection</span></td><td><span class="no">{{N}}Abusive ads only</span></td>',
     'বিজ্ঞাপন ও ট্র্যাকার আটকানো</th><td class="own"><span class="yes">{{Y}}এখন Android-এ, এরপর ডেস্কটপে</span></td><td><span class="yes">{{Y}}ট্র্যাকিং সুরক্ষা</span></td><td><span class="no">{{N}}শুধু ক্ষতিকর বিজ্ঞাপন</span></td>'),
    ('AI assistant</th><td class="own">Optional, can run on your own computer</td><td>Optional, online</td><td>Built in, online</td><td>Built in, can use your own model</td>',
     'AI সহকারী</th><td class="own">ঐচ্ছিক, নিজের কম্পিউটারেও চলে</td><td>ঐচ্ছিক, অনলাইন</td><td>ভেতরেই, অনলাইন</td><td>ভেতরেই, নিজের মডেলও চলে</td>'),
    ('Runs on</th><td class="own">Linux, Android soon</td>', 'যেখানে চলে</th><td class="own">Linux, শিগগিরই Android</td>'),
    ('Licence</th><td class="own">GPL-3.0</td><td>MPL-2.0</td><td>Proprietary, built on open-source Chromium</td>', 'লাইসেন্স</th><td class="own">GPL-3.0</td><td>MPL-2.0</td><td>মালিকানাধীন, ওপেন সোর্স Chromium-এর ওপর তৈরি</td>'),
    ("Defaults as each browser's own documentation describes them. Spotted something out of date? <a class=\"link\" href=\"{{REPO}}/issues\">Tell us on GitHub</a>.", 'প্রতিটি ব্রাউজারের নিজস্ব ডকুমেন্টেশন অনুযায়ী ডিফল্ট সেটিং। কিছু পুরোনো মনে হলে <a class="link" href="{{REPO}}/issues">GitHub-এ জানান</a>।'),
    ('Swipe the table sideways to see every browser.', 'সব ব্রাউজার দেখতে টেবিলটি পাশে সরান।'),
    # FAQ heading and closing
    ('<p class="eyebrow">FAQ</p>\n          <h2 id="faq-title">Common questions.</h2>', '<p class="eyebrow">প্রশ্নোত্তর</p>\n          <h2 id="faq-title">সাধারণ প্রশ্ন।</h2>'),
    ('Your browser should work for you, not watch you.', 'আপনার ব্রাউজার কাজ করবে আপনার জন্য, আপনাকে নজরে রাখতে নয়।'),
    ('Free, open source and made in the open. Start on Linux today.', 'ফ্রি, ওপেন সোর্স, খোলাখুলিভাবে তৈরি। আজই Linux-এ শুরু করুন।'),
]

KEEP = set('Quanta Exciton Linux Android PDF Scan Shield GNOME Ubuntu Firefox Chrome Brave Chromium Windows '
           'macOS iOS iPhone iPad GitHub uBlock Origin Undo MPL GPL Shields Downloads deb sudo apt install '
           'quanta example com for'.split())

if __name__ == '__main__':
    bn = (HERE / 'pages' / 'index.html').read_text()
    for en, tr in T:
        assert en in bn, f'English text not found (changed?): {en[:90]!r}'
        bn = bn.replace(en, tr)
    (HERE / 'pages' / 'bn' / 'index.html').write_text(bn)
    visible = re.sub(r'<!--.*?-->|<svg.*?</svg>', ' ', bn, flags=re.S)
    visible = re.sub(r'<[^>]+>', ' ', visible)
    left = sorted({w for w in re.findall(r'[A-Za-z]{3,}', visible) if w not in KEEP and not re.fullmatch(r'[A-Z_]+', w)})
    print(f'bn/index.html written, {len(T)} phrases translated; English words left: {left or "none"}')
